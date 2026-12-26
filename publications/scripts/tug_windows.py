"""Cargo tugs in regular service: dense search for windows, and exact schedules over 30 years (A-046, rq-0-52, rq-0-89).

Three parts:
  legs       every departure date over 36 years on a fine grid, seeded from impulsive transfers and solved as low-thrust legs with
             the solver, the tug, the lunar flyby table and the time allowances of rq-0-52 (run_trajectory_flyby_model.py, halo node);
  schedules  a tug's state is its place and the day. Waiting is allowed, so being earlier is never worse. For one target the earliest
             return is therefore the best schedule; `best_plan` (dynamic programming over all leg dates) is exact for any set of targets;
  fleet      loads leave the asteroid no sooner than the plant makes them; the smallest fleet is found by trying.

Days are counted from 2000.0 (JD 2451545). Screening model: two-body legs, patched flyby, power as at 1 AU.
"""

from __future__ import annotations

import csv
import gzip
from dataclasses import dataclass

import numpy as np

YEAR = 365.25
J2000 = 2451545.0
FIRST, LAST = 2030.0, 2066.0  # leg departures
STAY, TURN = 60.0, 0.0  # days at the asteroid and at the node: the terms of phase0_chain_model.py
MOON_DV = 0.135  # km/s per leg, median of rq-0-52's check with the Moon's gravity
COLUMNS = ('target', 'leg', 'depart_day', 'tof_days', 'revs', 'burn_ms', 'allowance_days', 'dv_kms', 'thrust_fraction', 'vinf_kms')


def synodic(a_au):
    """Years after which target and Earth are in the same relative place."""
    p = np.asarray(a_au, float) ** 1.5
    return 1.0 / np.abs(1.0 - 1.0 / p)


# --------------------------------------------------------------------------- windows

def pick_cells(dv, tofs, accel, caps=(5.0, 5.75), slack=0.4, duty=0.85, burn=0.3):
    """Cells (departure, flight time) worth solving, from a table of impulsive velocity changes: on every date the local minima over
    flight time, and for each cap the shortest flight the tug has thrust for."""
    fits = dv * 1e3 <= accel * duty * tofs[None, :] * 86400.0
    good = (dv <= max(caps) - burn + slack) & fits
    pad = np.pad(np.where(fits, dv, np.inf), ((0, 0), (1, 1)), constant_values=np.inf)
    keep = good & (pad[:, 1:-1] <= pad[:, :-2]) & (pad[:, 1:-1] < pad[:, 2:])
    for cap in caps:
        ok = fits & (dv <= cap - burn)
        rows = np.nonzero(ok.any(1))[0]
        keep[rows, ok[rows].argmax(1)] = True
    return np.argwhere(keep)


def impulsive_legs(el1, step=10.0, tof_step=20.0, burn=0.3, allowance=74.8, accel=None):
    """All legs of one target by the impulsive table alone: a quick screen. Same layout as solved legs."""
    from nea_accessibility import TUG_IN, TUG_OUT
    from trajectory_opt import impulsive_tables
    t = J2000 + np.arange((FIRST - 2000) * YEAR, (LAST - 2000) * YEAR, step)
    tofs = np.arange(80.0, 1001.0, tof_step)
    one = {k: np.asarray([v]) for k, v in el1.items()}
    res = {}
    for leg, veh in (('out', TUG_OUT), ('in', TUG_IN)):
        dv = impulsive_tables(one, t, tofs, leg == 'out', credits=(1.5,))[1.5][0][0]
        cells = pick_cells(dv, tofs, veh.accel, slack=0.0)
        v = dv[cells[:, 0], cells[:, 1]]
        tf = v * 1e3 / (veh.accel * 0.85 * tofs[cells[:, 1]] * 86400)
        res[leg] = np.column_stack([t[cells[:, 0]] - J2000, tofs[cells[:, 1]], np.full(len(v), allowance), v + burn, tf])
    return res


def quick_mismatch(X, r0, v0, rf, vf, tof, nseg, free_end):
    """trajectory_opt._mismatch with the two half coasts between impulses taken as one. Coasts are exact, so the result is the same."""
    from trajectory_opt import V_SCALE, propagate
    B, half, h = len(X), nseg // 2, tof / nseg
    dv = X[:, :3 * nseg].reshape(B, nseg, 3)
    end = []
    for r, v, sign, order in ((r0, v0, 1.0, range(half)), (rf, vf, -1.0, range(nseg - 1, half - 1, -1))):
        r, v = np.broadcast_to(r, (B, 3)), np.broadcast_to(v, (B, 3))
        if free_end == ('start' if sign > 0 else 'end'):
            v = v + X[:, 3 * nseg:]
        dt = 0.5 * h
        for k in order:
            r, v = propagate(r, v, np.full(B, sign * dt))
            v = v + sign * dv[:, k]
            dt = h
        end.append(propagate(r, v, np.full(B, sign * 0.5 * h)))
    (r, v), (rb, vb) = end
    out = np.concatenate([r - rb, (v - vb) / V_SCALE], axis=1)
    return np.where(np.isfinite(out), out, 10.0)


def solve_legs(el1, name, step=10.0, tof_step=20.0, offset=0.0, mass_t=(175.0, 330.0), modes=((300, 105), (150, 150), (300, 60)),
               first=FIRST, last=LAST, legs=('out', 'in')):
    """Low-thrust legs of one target on a grid of dates, by the solver of rq-0-52 against the pooled halo reach table.
    Three ways past the Moon (node burn in m/s, days to escape): they hold 95% of the archived legs under 5 km/s. Anything that escapes within 60
    days also does within 105, so (300, 60) is tried only where (300, 105) works. `run_tug_legs.py --check` tries all five."""
    import run_trajectory_flyby_model as F
    from nea_accessibility import TUG_IN, TUG_OUT
    import trajectory_opt
    from trajectory_opt import impulsive_tables, low_thrust_leg, seed_velocities
    trajectory_opt._mismatch = quick_mismatch
    t = J2000 + np.arange((first - 2000) * YEAR, (last - 2000) * YEAR, step) + offset
    tofs = np.arange(80.0, 1001.0, tof_step)
    one = {k: np.asarray([v]) for k, v in el1.items()}
    rows, tried = [], 0
    for leg, veh, mass in (('out', TUG_OUT, mass_t[0]), ('in', TUG_IN, mass_t[1])):
        if leg not in legs:
            continue
        out = leg == 'out'
        accel = veh.accel * veh.mass_kg / (mass * 1e3)
        tab, which = impulsive_tables(one, t, tofs, out, credits=(1.5,))[1.5]
        for d, k in pick_cells(tab[0], tofs, accel):
            r1, vs1, r2, vs2, v1, v2 = seed_velocities(el1, t[d], tofs[k], out, True, int(which[0][d, k]))
            if not np.all(np.isfinite(v1)):
                continue
            worked = set()
            for mode in modes:
                if mode == (300, 60) and (300, 105) in modes and (300, 105) not in worked:
                    continue
                te = t[d] if out else t[d] + tofs[k]
                rc = F.reach(mode, te, r1 if out else r2, not out)
                res = low_thrust_leg(r1, vs1, r2, vs2, tofs[k], accel, 0.85, seed=(v1, v2), free_end='start' if out else 'end', reach=rc)
                tried += 1
                if res.ok:
                    worked.add(mode)
                if res.ok and res.dv_kms + mode[0] / 1e3 <= 7.0:
                    rows.append((name, leg, t[d] - J2000, tofs[k], int(which[0][d, k]), mode[0], mode[1] + F.MOON_WAIT_DAYS,
                                 res.dv_kms + mode[0] / 1e3, res.thrust_fraction, res.vinf_kms))
    return rows, tried


def write_legs(path, rows):
    with (gzip.open if path.endswith('.gz') else open)(path, 'wt', newline='') as f:
        w = csv.writer(f)
        w.writerow(COLUMNS)
        for r in rows:
            w.writerow([r[0], r[1], round(r[2], 2), round(r[3], 1), r[4], r[5], round(r[6], 1), round(r[7], 3), round(r[8], 3), round(r[9], 3)])


def read_legs(*paths):
    """{target: {'out'|'in': array(depart day, flight, allowance, velocity change, thrust fraction)}}"""
    legs = {}
    for p in paths:
        for r in csv.DictReader((gzip.open if p.endswith('.gz') else open)(p, 'rt')):
            d = legs.setdefault(r['target'], {'out': [], 'in': []})
            d[r['leg']].append(tuple(float(r[k]) for k in ('depart_day', 'tof_days', 'allowance_days', 'dv_kms', 'thrust_fraction')))
    return {t: {k: np.array(v).reshape(-1, 5) for k, v in d.items()} for t, d in legs.items()}


# --------------------------------------------------------------------------- schedules

def usable(legs, cap=5.0, moon_dv=0.0, margin=1.0):
    """Node-to-asteroid and asteroid-to-node times of the legs within the cap: arrays (leaves, arrives, velocity change), by leaving day.
    margin: largest thrust fraction allowed (legs are solved at the tug's own mass, so 1 by default)."""
    res = {}
    for leg, a in legs.items():
        a = a[(a[:, 3] + moon_dv <= cap) & (a[:, 4] <= margin)]
        off = a[:, 2] if leg == 'out' else 0.0
        end = 0.0 if leg == 'out' else a[:, 2]
        b = np.column_stack([a[:, 0] - off, a[:, 0] + a[:, 1] + end, a[:, 3] + moon_dv])
        res[leg] = b[np.argsort(b[:, 0], kind='stable')]
    return res


def _soonest(a):
    """For legs sorted by leaving day: index of the earliest arrival among legs from k on."""
    idx = np.empty(len(a) + 1, int)
    idx[-1] = -1
    for k in range(len(a) - 1, -1, -1):
        j = idx[k + 1]
        idx[k] = k if j < 0 or a[k, 1] <= a[j, 1] else j
    return idx


@dataclass
class Trip:
    target: str
    leave: float
    arrive: float
    depart: float
    back: float
    out_dv: float
    in_dv: float


class Network:
    """The legs of one or more targets, ready for scheduling. sets: {target: usable(...)}"""

    def __init__(self, sets, stay=STAY, turn=TURN):
        self.stay, self.turn = stay, turn
        self.sets = {t: s for t, s in sets.items() if len(s['out']) and len(s['in'])}
        self.soon = {t: {k: _soonest(s[k]) for k in s} for t, s in self.sets.items()}

    def home(self, t, day):
        """Index of the return leg that reaches the node first, for a tug that can leave target t from `day`; -1 if none."""
        i = np.searchsorted(self.sets[t]['in'][:, 0], day - 1e-9)
        return self.soon[t]['in'][i]

    def earliest(self, day, targets=None):
        """The trip that is back at the node first, for a tug ready on `day`. Among equal returns it leaves as late as it can."""
        best = None
        for t in targets or self.sets:
            o, r = self.sets[t]['out'], self.sets[t]['in']
            i = self.soon[t]['out'][np.searchsorted(o[:, 0], day - 1e-9)]
            if i < 0:
                continue
            j = self.home(t, o[i, 1] + self.stay)
            if j >= 0 and (best is None or r[j, 1] < best[2][1]):
                best = (t, o, r[j])
        if best is None:
            return None
        t, o, r = best
        ok = np.nonzero((o[:, 0] >= day - 1e-9) & (o[:, 1] + self.stay <= r[0] + 1e-9))[0]
        k = ok[-1]
        return Trip(t, o[k, 0], o[k, 1], r[0], r[1], o[k, 2], r[2])

    def next_departure(self, day, targets=None):
        """The simple rule: take the next leg that leaves for any target (the quickest of that day), then the next leg home."""
        best = None
        for t in targets or self.sets:
            o = self.sets[t]['out']
            i = np.searchsorted(o[:, 0], day - 1e-9)
            if i < len(o) and (best is None or (o[i, 0], o[i, 1]) < (best[1][0], best[1][1])):
                best = (t, o[i])
        if best is None:
            return None
        t, o = best
        r = self.sets[t]['in']
        j = np.searchsorted(r[:, 0], o[1] + self.stay - 1e-9)
        return Trip(t, o[0], o[1], r[j, 0], r[j, 1], o[2], r[j, 2]) if j < len(r) else None

    def run(self, day, end, rule='earliest', turns=None):
        """Trips of one tug from `day`, all back by `end`. turns: visit these targets in this order, over and over."""
        trips = []
        while True:
            t = [turns[len(trips) % len(turns)]] if turns else None
            r = (self.earliest if rule == 'earliest' else self.next_departure)(day, t)
            if r is None or r.back > end:
                return trips
            trips.append(r)
            day = r.back + self.turn

    def best_plan(self, day, end, dv_weight=0.0, last_day=False):
        """Exact: the plan with most deliveries back by `end`, by dynamic programming over all leg dates, latest first.
        dv_weight: deliveries given up per km/s (a small one only breaks ties: least propellant). last_day: ties go to the plan that ends first.
        Returns (deliveries, trips)."""
        ev = []  # (leaving day, kind, target, index)
        for t, s in self.sets.items():
            ev += [(d, 0, t, k) for k, d in enumerate(s['out'][:, 0])] + [(d, 1, t, k) for k, d in enumerate(s['in'][:, 0])]
        ev.sort(key=lambda e: e[0], reverse=True)
        node, site = [(np.inf, 0.0, None)], {t: [(np.inf, -np.inf, None)] for t in self.sets}  # (from day, value, leg), days falling
        days_node, days_site = [-np.inf], {t: [-np.inf] for t in self.sets}  # negated days, rising, for bisection
        from bisect import bisect_right

        def at(days, table, day):
            return table[bisect_right(days, -day + 1e-9) - 1]

        for d, kind, t, k in ev:
            leg = self.sets[t]['in' if kind else 'out'][k]
            if kind:  # leaves the asteroid: worth one delivery and what follows at the node
                if leg[1] > end:
                    continue
                v = 1.0 + at(days_node, node, leg[1] + self.turn)[1] - dv_weight * leg[2] - (1e-9 * leg[1] if last_day else 0.0)
                tab, days = site[t], days_site[t]
            else:
                v = at(days_site[t], site[t], leg[1] + self.stay)[1] - dv_weight * leg[2]
                tab, days = node, days_node
            if v > tab[-1][1] + 1e-12:
                tab.append((d, v, (t, k)))
                days.append(-d)
        # read the plan back
        trips, now = [], day
        while True:
            _, v, o = at(days_node, node, now)
            if o is None:
                break
            t, k = o
            lo = self.sets[t]['out'][k]
            _, _, (t, j) = at(days_site[t], site[t], lo[1] + self.stay)
            li = self.sets[t]['in'][j]
            trips.append(Trip(t, lo[0], lo[1], li[0], li[1], lo[2], li[2]))
            now = li[1] + self.turn
        return len(trips), trips


def service(trips):
    """(years from the first delivery to the last, per delivery after the first), nan with fewer than two."""
    return (trips[-1].back - trips[0].back) / YEAR / (len(trips) - 1) if len(trips) > 1 else np.nan


def single_cycle(net, target=None, first=(2030.0, 2040.0)):
    """Shortest one round trip (years) that leaves the node in the given years: the measure of rq-0-52 and the chain model."""
    best = np.inf
    for t in [target] if target else net.sets:
        o, r = net.sets[t]['out'], net.sets[t]['in']
        for k in np.nonzero((o[:, 0] >= (first[0] - 2000) * YEAR) & (o[:, 0] < (first[1] - 2000) * YEAR))[0]:
            j = net.home(t, o[k, 1] + net.stay)
            if j >= 0:
                best = min(best, r[j, 1] - o[k, 0])
    return best / YEAR


# --------------------------------------------------------------------------- fleet

def haul(net, targets, start, years, rate_t, load_t, tugs):
    """Loads home by the end of a run with a given number of tugs. The plants at these targets start on day `start` and share the output;
    a load is ready every load_t / share years. Loads are served in the order they are ready, each by the tug that brings it home first; of tugs
    that do equally well, the one that came home last. Tugs may leave the node before the plant starts.
    Returns (days of return, years each load waited and flew)."""
    end = start + years * YEAR
    every = load_t / (rate_t / len(targets)) * YEAR
    loads = sorted((start + every * k, t) for t in targets for k in range(1, int(years * YEAR / every) + 1))
    free = np.full(tugs, -np.inf)
    back, lag = [], []
    late = set()
    for ready, t in loads:
        if t in late:
            continue
        o, r = net.sets[t]['out'], net.sets[t]['in']
        i = net.soon[t]['out'][np.searchsorted(o[:, 0], free - 1e-9)]
        there = np.where(i >= 0, o[i, 1], np.inf) + net.stay
        j = net.soon[t]['in'][np.searchsorted(r[:, 0], np.maximum(there, ready) - 1e-9)]
        home = np.where(j >= 0, r[j, 1], np.inf)
        best = home.min()
        if best > end:
            late.add(t)  # later loads from here are home no sooner
            continue
        k = np.nonzero(home <= best + 1e-9)[0]
        k = k[np.argmax(free[k])]
        free[k] = best + net.turn
        back.append(best)
        lag.append((best - ready) / YEAR)
    return np.sort(back), np.array(lag)


def fleet_for_plants(net, targets, start, years, rate_t, load_t, share=0.95, most=120):
    """The smallest fleet that brings home `share` of what a fleet without limit would, by the end of the run.
    Returns dict(fleet, loads, lag: mean years from ready to home, first: years from start to the first delivery)."""
    count = lambda n: len(haul(net, targets, start, years, rate_t, load_t, n)[0])
    top = count(most)
    if not top:
        return {'fleet': 0, 'loads': 0, 'lag': np.nan, 'first': np.nan}
    lo, hi = 0, most
    while hi - lo > 1:
        mid = (lo + hi) // 2
        lo, hi = (lo, mid) if count(mid) >= share * top else (mid, hi)
    back, lag = haul(net, targets, start, years, rate_t, load_t, hi)
    return {'fleet': hi, 'loads': len(back), 'lag': float(lag.mean()), 'first': (back[0] - start) / YEAR}


# --------------------------------------------------------------------------- one station: legs thinned as the direct solve found

def direct_outcomes(paths):
    """What the direct solve of the node leg (node_leg_direct.py) did to the table legs, one row each: (velocity change to add, days to add
    to the allowance), inf where the station's place allows no departure. {'out'|'in': array}"""
    res = {'out': [], 'in': []}
    for p in paths:
        for r in csv.DictReader(open(p)):
            if float(r['delivered']) <= 0 or r['node_T'] in ('', 'nan'):
                res[r['leg']].append((np.inf, 0.0))
                continue
            node, dep = float(r['node_T']), float(r['depart']) - J2000
            took = dep - node if r['leg'] == 'out' else node - dep - float(r['tof'])
            res[r['leg']].append((float(r['dv_eff']) - float(r['dv']), took - float(r['allowance'])))
    return {k: np.array(v) for k, v in res.items()}


def thin(legs, outcomes, rng, block=10.0):
    """Legs of one target with the outcome of the direct solve drawn at random, one draw for all legs that meet the Earth's
    neighbourhood within the same `block` of days (the station, the Moon and its node line are the same for them)."""
    res = {}
    for leg, a in legs.items():
        day = a[:, 0] if leg == 'out' else a[:, 0] + a[:, 1]
        b = np.floor(day / block).astype(int)
        b -= b.min() if len(b) else 0
        draw = outcomes[leg][rng.integers(0, len(outcomes[leg]), b.max() + 1 if len(b) else 0)]
        a = a.copy()
        a[:, 2] += draw[b, 1]
        extra = draw[b, 0]
        a[:, 4] *= np.where(np.isfinite(extra), 1 + extra / a[:, 3], 1.0)
        a[:, 3] += extra
        res[leg] = a[np.isfinite(extra)]
    return res
