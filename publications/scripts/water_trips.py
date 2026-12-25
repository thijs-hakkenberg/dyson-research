"""Round trips of a cargo tug to water-bearing asteroids (A-042, rq-0-52, rq-2-32).

Uses the solved low-thrust legs of rq-0-52 (publications/data/nea-trajectories/legs-flyby-3d-halo.csv: SEL1 node on a
halo orbit, lunar flyby). A tug is scheduled leg by leg on those dates, so the time it waits for a window is counted.

Not re-optimised here: a leg solved for the study tug (1.5 MW, 330 t at the asteroid) stays flyable for a heavier or weaker
tug while thrust fraction x (study acceleration / new acceleration) <= 0.95, the rule of phase0_chain_model.py.
That rule is too kind for loads far above the study tug's 225 t (results.json, thrust_rule_check); for 300 and 600 t the legs
are solved again (run_water_legs.py --load) and the rule is not used.
"""

from __future__ import annotations

import csv
import os
from dataclasses import dataclass

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(HERE, '..', 'data', 'nea-trajectories')
LEGS = os.path.join(DATA, 'legs-flyby-3d-halo.csv')
G0, DAY, YEAR = 9.80665, 86400.0, 365.25

# Which of the 150 targets with solved legs can carry water. They were picked for metal, not for water.
# "hydrated": seen in a returned sample or in the 3-micron band. "dark": C or B type, or T with no albedo, hydration not measured.
# "dark, no type": no spectrum, albedo below 0.1. The other targets without spectrum are "unclassified".
GROUPS = {
    '101955': ('hydrated', 'Bennu, B, returned sample'),
    '162173': ('hydrated', 'Ryugu, Cb, returned sample'),
    '175706': ('hydrated', '1996 FG3, C, 3-micron band (Rivkin et al. 2013, abstract)'),
    '65679': ('dark', '1989 UQ, B, albedo 0.033; hydration not measured'),
    '68278': ('dark, no type', '2001 FC7, albedo 0.087'),
    '778852': ('dark, no type', 'albedo 0.043'),
    '499582': ('dark, no type', 'albedo 0.044'),
}
NOT_WATER = {'S', 'Q', 'L', 'X', 'T'}  # first letters of types kept out; X and T are ambiguous and are named in the SUMMARY


@dataclass(frozen=True)
class Tug:
    power_mw: float = 1.5
    isp_s: float = 2500.0
    efficiency: float = 0.6
    dry_t: float = 50.0
    payload_t: float = 225.0

    @property
    def thrust_n(self) -> float:
        return 2 * self.efficiency * self.power_mw * 1e6 / (G0 * self.isp_s)


STUDY_THRUST = 2 * 0.6 * 1.5e6 / (G0 * 2500)
STUDY_MASS = {'out': 175.0, 'in': 330.0}  # t leaving the node and leaving the asteroid


def propellant(dv_kms, end_mass_t, isp_s):
    """Propellant (t) to give end_mass_t a velocity change."""
    return end_mass_t * (np.exp(np.asarray(dv_kms) * 1e3 / (G0 * isp_s)) - 1.0)


def leg_masses(tug: Tug, out_dv, in_dv, cargo_out_t=0.0):
    """(outbound start mass, inbound start mass, propellant outbound, propellant inbound), t.
    All propellant comes from the node, so the outbound leg carries the return propellant."""
    p_in = propellant(in_dv, tug.dry_t + tug.payload_t, tug.isp_s)
    p_out = propellant(out_dv, tug.dry_t + p_in + cargo_out_t, tug.isp_s)
    return tug.dry_t + p_in + cargo_out_t + p_out, tug.dry_t + tug.payload_t + p_in, p_out, p_in


def load_legs(path=LEGS):
    """{target: {'out'|'in': array(depart_day, tof, allowance, dv, thrust fraction)}}; days since 2000.0."""
    legs = {}
    for r in csv.DictReader(open(path)):
        d = legs.setdefault(r['target'], {'out': [], 'in': []})
        d[r['leg']].append(((float(r['depart_year']) - 2000) * YEAR, float(r['tof_days']), float(r['allowance_days']),
                            float(r['low_thrust_kms']), float(r['thrust_fraction'])))
    return {t: {k: np.array(v).reshape(-1, 5) for k, v in d.items()} for t, d in legs.items()}


def flyable(legs, tug: Tug, cap, moon_dv=0.135, margin=0.95):
    """Legs within the velocity cap once the Moon's gravity is charged, and within the tug's thrust when loaded."""
    out, inn = legs['out'], legs['in']
    out, inn = out[out[:, 3] + moon_dv <= cap].copy(), inn[inn[:, 3] + moon_dv <= cap].copy()
    for a in (out, inn):
        a[:, 3] += moon_dv
    typical_in = np.median(inn[:, 3]) if len(inn) else cap
    if len(out):
        m = leg_masses(tug, out[:, 3], typical_in)[0]
        out = out[out[:, 4] * (STUDY_THRUST / STUDY_MASS['out']) / (tug.thrust_n / m) <= margin]
    if len(inn):
        m = leg_masses(tug, cap, inn[:, 3])[1]
        inn = inn[inn[:, 4] * (STUDY_THRUST / STUDY_MASS['in']) / (tug.thrust_n / m) <= margin]
    return {'out': out, 'in': inn}


def next_trip(f, ready, stay, turnaround):
    """Earliest finish of one round for a tug ready at the node on day `ready`.
    Returns dict or None. finish includes the turnaround, so finish - ready is the time one delivery takes."""
    out, inn = f['out'], f['in']
    leave = out[:, 0] - out[:, 2]  # node departure
    o = out[leave >= ready]
    if not len(o) or not len(inn):
        return None
    ri = inn[:, 0]
    arrive_node = inn[:, 0] + inn[:, 1] + inn[:, 2]
    best = None
    arrive_ast = o[:, 0] + o[:, 1]
    ok = ri[None, :] >= (arrive_ast + stay)[:, None]
    if not ok.any():
        return None
    fin = np.where(ok, arrive_node[None, :], np.inf)
    end = fin.min()
    # of the rounds that end first, leave the node as late as possible, then take the lowest velocity change
    cand = np.argwhere(fin <= end + 1.0)
    leave_o = o[:, 0] - o[:, 2]
    best = max(cand, key=lambda c: (leave_o[c[0]], -(o[c[0], 3] + inn[c[1], 3])))
    a, b = o[best[0]], inn[best[1]]
    return {'finish': end + turnaround, 'round': (end - (a[0] - a[2])) / YEAR, 'wait': (a[0] - a[2] - ready) / YEAR,
            'at_asteroid': (b[0] - a[0] - a[1]) / YEAR, 'interval': (end + turnaround - ready) / YEAR, 'out_dv': a[3], 'in_dv': b[3],
            'product_leg': (end - b[0]) / YEAR}


def schedule(f, start, stay, turnaround, last=2047.0):
    """All rounds of one tug that is ready at `start` (year)."""
    t, trips = (start - 2000) * YEAR, []
    while True:
        r = next_trip(f, t, stay, turnaround)
        if r is None:
            return trips
        trips.append(r)
        t = r['finish']


def trip_sample(legs, targets, tug, cap, starts, stay, turnaround, moon_dv=0.135):
    """First rounds over all start dates of each target: rows of
    (target index, interval, round, wait, at_asteroid, out_dv, in_dv, product_leg), and the share of starts with no round."""
    rows, missing, tried = [], 0, 0
    for k, t in enumerate(targets):
        f = flyable(legs[t], tug, cap, moon_dv)
        for s in starts:
            tried += 1
            r = next_trip(f, (s - 2000) * YEAR, stay, turnaround)
            if r is None:
                missing += 1
                continue
            rows.append((k, r['interval'], r['round'], r['wait'], r['at_asteroid'], r['out_dv'], r['in_dv'], r['product_leg']))
    return np.array(rows).reshape(-1, 8), missing / max(tried, 1)


# --------------------------------------------------------------------------- a tug in regular service

WATER_LEGS = os.path.join(HERE, '..', 'data', 'water-trips', 'legs-water.csv')


def repeat_years(a_au, longest=14, slack=0.06):
    """Whole years after which the asteroid is back at the same place too (Earth always is), so that windows repeat.
    The closest match up to `longest` years; None if none is within `slack` of a revolution."""
    p = a_au ** 1.5
    miss = {k: abs(k / p - round(k / p)) for k in range(3, longest + 1)}
    good = [k for k, m in miss.items() if m < slack]
    return min(good, key=lambda k: miss[k]) if good else None


def tile(legs, k_years, copies):
    """Legs of the first k_years, repeated. The Moon's place on the day is not repeated; the allowance in each leg covers that wait."""
    span, out = k_years * YEAR, {}
    t0 = 30 * YEAR
    for d, a in legs.items():
        base = a[(a[:, 0] >= t0) & (a[:, 0] < t0 + span)]
        out[d] = np.concatenate([base + np.array([j * span, 0, 0, 0, 0]) for j in range(copies)]) if len(base) else base
    return out


def steady(f, k_years, stay, turnaround, starts=12, trips=8):
    """Average time per delivery and velocity changes of a tug that keeps flying to one target.
    Tugs start spread over the repeat period; the first round, with its wait for a first window, is left out."""
    rows = []
    for s in np.linspace(0, k_years, starts, endpoint=False):
        t = (30 + s) * YEAR
        done = []
        for _ in range(trips + 1):
            r = next_trip(f, t, stay, turnaround)
            if r is None:
                break
            t = r['finish']
            done.append(r)
        if len(done) < 3:
            continue
        done = done[1:]
        rows.append([np.mean([d[k] for d in done]) for k in ('interval', 'round', 'wait', 'out_dv', 'in_dv', 'product_leg', 'at_asteroid')])
    return np.array(rows).reshape(-1, 7)
