"""Tug schedules in which every leg is solved from the station itself (A-064; rq-0-52, rq-0-89).

    python tug_station_legs.py --run [--workers=7] [--moon]     # hours; needs escapes-3d-station.npz (run_cislunar_flyby_3d.py --station)
    python tug_station_legs.py                                  # reads the solved legs, writes results.json

A schedule asks for legs one by one; each is solved from the station's place on that day, and struck out if it fails. Solved legs are kept in
publications/data/tug-station-legs/legs/<target>-p<place>.csv, so a run can be broken off and taken up again."""
from __future__ import annotations
import csv, gzip, json, os, sys, time

for v in ('OMP_NUM_THREADS', 'OPENBLAS_NUM_THREADS', 'VECLIB_MAXIMUM_THREADS'):
    os.environ.setdefault(v, '1')
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, '..', 'data', 'tug-station-legs')
DENSE = os.path.join(HERE, '..', 'data', 'tug-windows', 'dense-legs')
TARGETS = ['99942', '2025 VD24', '350523', '401954']
STARTS, YEARS = (2033.0, 2031.0), 20.0
TRIES, BIN = 5, 30.0                                          # legs tried per 30 days of dates before moving on; a schedule can only get slower by it
CAP, STAY, YEAR, J2000, MOON_WAIT = 5.0, 60.0, 365.25, 2451545.0, 14.8
FIELDS = ('leg', 'depart_day', 'tof_days', 'burn_ms', 'allowance_days', 'dv', 'vinf', 'lon', 'lat', 'delivered', 'dv_eff', 'node_day', 'seconds', 'timed_out')


def table(name):
    """Rows of the dense search under the cap: dicts with numbers."""
    with gzip.open(os.path.join(DENSE, name.replace(' ', '_') + '.csv.gz'), 'rt') as f:
        rows = [{k: (v if k in ('target', 'leg') else float(v)) for k, v in r.items()} for r in csv.DictReader(f)]
    return [r for r in rows if r['dv_kms'] <= CAP]


def hard(r):
    """Lower: better chance from the station. Speed that must be delivered beyond what the thrusters may add under the cap, and a penalty for a short way to the
    Moon: of 14,528 legs solved in rq-0-52 those with slack and time (150 m/s with 150 days, 300 with 105) fly in 40-47%, all together in 24%."""
    return r['vinf_kms'] - (CAP - r['dv_kms']) + {(150, 165): 0.0, (300, 120): 0.0, (300, 75): 0.5, (150, 105): 0.8}.get((int(r['burn_ms']), round(r['allowance_days'])), 2.0)


def key(leg, depart, tof, burn, allowance):
    return leg, round(float(depart), 1), round(float(tof)), int(float(burn)), round(float(allowance))


class Solver:
    """Solves a table leg from the station at this place; remembers what it has done."""

    def __init__(self, name, place):
        self.name, self.place = name, place
        self.path = os.path.join(OUT, 'legs', f"{name.replace(' ', '_')}-p{place}.csv")
        self.done, self.new, self.live = {}, 0, False
        if os.path.exists(self.path):
            for r in csv.DictReader(open(self.path)):
                self.done[key(r['leg'], r['depart_day'], r['tof_days'], r['burn_ms'], r['allowance_days'])] = r

    def _start(self):
        sys.argv = [sys.argv[0], '--model=halo']
        import trajectory_opt
        import tug_windows as T
        import run_trajectory_flyby_model as F
        import run_node_legs_direct as D
        from run_tug_legs import elements_of, masses
        from nea_accessibility import TUG_IN, TUG_OUT
        trajectory_opt._mismatch = T.quick_mismatch
        self.opt, self.F, self.D = trajectory_opt, F, D
        self.el = elements_of([self.name])[self.name]
        self.accel = {'out': TUG_OUT.accel * TUG_OUT.mass_kg / 175e3, 'in': TUG_IN.accel * TUG_IN.mass_kg / 330e3}
        self.live = True

    def direction(self, r):
        """The leg solved again, for the direction of its excess speed (the table did not keep it)."""
        out, t, tof = r['leg'] == 'out', J2000 + r['depart_day'], r['tof_days']
        r1, vs1, r2, vs2, v1, v2 = self.opt.seed_velocities(self.el, t, tof, out, True, int(r['revs']))
        rc = self.F.reach((int(r['burn_ms']), int(round(r['allowance_days'] - MOON_WAIT))), t if out else t + tof, r1 if out else r2, not out)
        res = self.opt.low_thrust_leg(r1, vs1, r2, vs2, tof, self.accel[r['leg']], 0.85, seed=(v1, v2), free_end='start' if out else 'end', reach=rc)
        lon, lat = rc.angles(np.asarray(res.vinf_vec), r1 if out else r2, not out)
        return res.dv_kms + r['burn_ms'] / 1e3, res.vinf_kms, float(lon), float(lat)

    def __call__(self, r):
        k = key(r['leg'], r['depart_day'], r['tof_days'], r['burn_ms'], r['allowance_days'])
        if k not in self.done:
            if not self.live:
                self._start()
            dv, vinf, lon, lat = self.direction(r)
            s = self.D.solve_leg((self.place, dict(leg=r['leg'], burn_ms=int(r['burn_ms']), budget=r['allowance_days'] - MOON_WAIT, depart=J2000 + r['depart_day'], tof=r['tof_days'],
                                                   dv=dv, vinf=vinf, lon=lon, lat=lat)))
            row = dict(leg=r['leg'], depart_day=r['depart_day'], tof_days=r['tof_days'], burn_ms=int(r['burn_ms']), allowance_days=r['allowance_days'], dv=round(dv, 4), vinf=round(vinf, 4),
                       lon=round(lon, 2), lat=round(lat, 2), delivered=round(s['delivered'], 4), dv_eff=round(float(s['dv_eff']), 4), node_day=round(float(s['node_T']), 3), seconds=s['seconds'], timed_out=s['timed_out'])
            os.makedirs(os.path.dirname(self.path), exist_ok=True)
            fresh = not os.path.exists(self.path)
            with open(self.path, 'a', newline='') as f:
                w = csv.DictWriter(f, FIELDS)
                if fresh:
                    w.writeheader()
                w.writerow(row)
            self.done[k] = row
            self.new += 1
        return self.done[k]


class Lazy:
    """Legs of one target that are solved only when a schedule wants them. solve(row) -> row with dv_eff and node_day."""

    def __init__(self, rows, solve, moon=0.0, tries=TRIES):
        self.rows, self.solve, self.moon = {k: [r for r in rows if r['leg'] == k] for k in ('out', 'in')}, solve, moon
        a = lambda k, f: np.array([f(r) for r in self.rows[k]])
        self.leave = {'out': a('out', lambda r: r['depart_day'] - r['allowance_days']), 'in': a('in', lambda r: r['depart_day'])}
        self.arrive = {'out': a('out', lambda r: r['depart_day'] + r['tof_days']), 'in': a('in', lambda r: r['depart_day'] + r['tof_days'] + r['allowance_days'])}
        self.state = {k: np.where(a(k, lambda r: r['dv_kms']) + moon <= CAP, 0, -1) for k in ('out', 'in')}      # 0 not solved, 1 flies, -1 does not
        self.dv = {k: a(k, lambda r: r['dv_kms']) for k in ('out', 'in')}
        self.hard, self.tries = {k: a(k, hard) for k in ('out', 'in')}, tries
        self.bin = {'out': np.floor(self.leave['out'] / BIN), 'in': np.floor(self.arrive['in'] / BIN)}
        self.failed = {'out': {}, 'in': {}}

    def look(self, k, i):
        s, r = self.solve(self.rows[k][i]), self.rows[k][i]
        dv = float(s['dv_eff'])
        ok = np.isfinite(dv) and dv + self.moon <= CAP and r['thrust_fraction'] * dv / r['dv_kms'] <= 1.0
        self.state[k][i] = 1 if ok else -1
        if ok:
            (self.leave if k == 'out' else self.arrive)[k][i] = float(s['node_day'])
        else:
            b = self.bin[k][i]
            self.failed[k][b] = self.failed[k].get(b, 0) + 1
            if self.failed[k][b] >= self.tries:
                self.state[k][(self.bin[k] == b) & (self.state[k] == 0)] = -1

    def next(self, day, end):
        """The trip that is home first for a tug ready on `day`; every leg of it is solved."""
        while True:
            use = (self.state['out'] >= 0) & (self.leave['out'] >= day)
            if not use.any():
                return None
            at = np.where(use, self.arrive['out'], np.inf)
            home = np.where((self.state['in'] >= 0) & (self.leave['in'] >= at.min() + STAY) & (self.arrive['in'] <= end), self.arrive['in'], np.inf)
            i = int(np.argmin(home))
            if not np.isfinite(home[i]):
                return None
            if self.state['in'][i] == 0:                                     # of the legs home in the same 30 days the likeliest one first
                same = np.nonzero(np.isfinite(home) & (self.state['in'] == 0) & (self.bin['in'] == self.bin['in'][i]))[0]
                i = int(same[np.argmin(self.hard['in'][same])])
            if self.state['in'][i] == 0:
                self.look('in', i)
                continue
            fits = use & (self.arrive['out'] + STAY <= self.leave['in'][i])
            good = np.nonzero(fits & (self.state['out'] == 1))[0]
            if len(good):
                o = int(good[np.argmax(self.leave['out'][good])])
                return o, i
            maybe = np.nonzero(fits)[0]
            self.look('out', int(maybe[np.argmin(self.hard['out'][maybe])]))

    def run(self, start, years=YEARS):
        day, end, trips = (start - 2000) * YEAR, (start + years - 2000) * YEAR, []
        while (t := self.next(day, end)):
            o, i = t
            trips.append((self.leave['out'][o], self.arrive['out'][o], self.leave['in'][i], self.arrive['in'][i], float(self.dv['out'][o]), float(self.dv['in'][i])))
            day = self.arrive['in'][i]
        return trips


def per_delivery(trips):
    return (trips[-1][3] - trips[0][3]) / YEAR / (len(trips) - 1) if len(trips) > 1 else float('nan')


def job(a):
    name, place, moon, starts = a
    t0, s = time.time(), Solver(name, place)
    z = Lazy(table(name), s, moon)
    r = {str(st): z.run(st) for st in starts}
    print(f"{name} p{place} moon {moon}: {[round(per_delivery(t), 2) for t in r.values()]} years per delivery, {s.new} new legs, {time.time() - t0:.0f} s", flush=True)
    return a, r


def run(workers, moon):
    from multiprocessing import Pool
    jobs = [(n, p, moon, STARTS[:1]) for p in (0, 4, 2, 6, 1, 5, 3, 7) for n in TARGETS]           # the second start costs as much and mostly joins the first: done for some places only
    with Pool(workers, maxtasksperchild=8) as pool:
        for _ in pool.imap_unordered(job, jobs, chunksize=1):
            pass


class Missing(Exception):
    pass


def replay(name, place, start, moon=0.0):
    """The schedule again from legs already solved; None if it asks for one that is not there."""
    s = Solver(name, place)

    def cached(r):
        k = key(r['leg'], r['depart_day'], r['tof_days'], r['burn_ms'], r['allowance_days'])
        if k not in s.done:
            raise Missing
        return s.done[k]
    z = Lazy(table(name), cached, moon)
    try:
        for st in STARTS[:STARTS.index(start) + 1]:                                      # same order as in the run: what fails first shuts a window for the next
            trips = z.run(st)
        return trips
    except Missing:
        return None


A046 = {'99942': 4.3, '2025 VD24': 4.8, '350523': 4.9, '401954': 5.5}                       # years per delivery, one station, legs struck out at random


def summary(moon=0.0):
    pct = lambda x: [round(float(v), 2) for v in np.percentile(x, [10, 50, 90])] if len(x) else None
    res = {}
    for n in TARGETS:
        runs = {(p, st): replay(n, p, st, moon) for p in range(8) for st in STARTS}
        done = {k: t for k, t in runs.items() if t is not None}
        y = {k: per_delivery(t) for k, t in done.items()}
        ok = np.array([v for v in y.values() if np.isfinite(v)])
        rounds = [(t[3] - t[0]) / YEAR for v in done.values() for t in v]
        legs = [r for p in range(8) for r in Solver(n, p).done.values()]
        res[n] = dict(schedules=len(done), years_per_delivery=pct(ok), a046=A046[n], per_place={p: [round(y[p, st], 2) if (p, st) in y else None for st in STARTS] for p in range(8)},
                      over_five=round(float((ok > 5).mean()), 2) if len(ok) else None, over_six=round(float((ok > 6).mean()), 2) if len(ok) else None,
                      first_delivery_years=pct([t[0][3] / YEAR + 2000 - st for (p, st), t in done.items() if t]), deliveries=pct([len(t) for t in done.values()]),
                      round_trip_years=pct(rounds), places_with_a_round_trip_in_five_years=len({p for (p, st), v in done.items() if any((t[3] - t[0]) / YEAR <= 5 for t in v)}),
                      fleet=[round(1150 / 225 * v + 2) for v in pct(ok)] if len(ok) else None, legs_solved=len(legs), legs_that_fly=round(float(np.mean([float(r['dv_eff']) <= CAP for r in legs])), 2) if legs else None,
                      timed_out=sum(r['timed_out'] == 'True' for r in legs))
    return res


if __name__ == '__main__':
    if '--run' in sys.argv:
        w = next((int(a.split('=')[1]) for a in sys.argv if a.startswith('--workers=')), 7)
        run(w, 0.135 if '--moon' in sys.argv else 0.0)
    else:
        r = {'legs as solved': summary()}
        m = summary(0.135)
        r['with 135 m/s for the pull of the Moon'] = {k: v for k, v in m.items() if v['schedules']}
        json.dump(r, open(os.path.join(OUT, 'results.json'), 'w'), indent=1)
        for lab, x in r.items():
            print(lab)
            for n, v in x.items():
                print(n, json.dumps(v))
