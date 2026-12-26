"""Dense legs for the tug schedules of A-046, one file per target; a target that is already there is skipped.

    python run_tug_legs.py                        # the ten targets of the plan and five more; 2 to 10 minutes each, one process
    python run_tug_legs.py --check                # finer dates and flight times, all ways past the Moon, for two or three targets
    python run_tug_legs.py --load=150 | --load=300  # three targets solved again for a lighter or a heavier load
    python run_tug_legs.py --orbit                # the first two of these on the orbit that JPL Horizons gives for 2048
    --only=99942,350523                           # some targets
    --fresh                                       # solve again what is there

Dates 2030 to 2066 every 10 days, flight times 80 to 1,000 days every 20. The study tug leaves the node at 175 t and the asteroid at 330 t.
Writes publications/data/tug-windows/dense-legs/<target>[-variant].csv.gz.
"""

from __future__ import annotations

import os
import sys
import time

import numpy as np

arg = lambda k: next((a.split('=')[1] for a in sys.argv if a.startswith(f'--{k}=')), None)
CHECK, ORBIT, LOAD, ONLY, FRESH = '--check' in sys.argv, '--orbit' in sys.argv, arg('load'), arg('only'), '--fresh' in sys.argv
sys.argv = [sys.argv[0], '--model=halo']  # read by run_trajectory_flyby_model at import

import tug_windows as T  # noqa: E402
from nea_accessibility import elements, load_catalogue, prefilter  # noqa: E402
from run_nea_accessibility import catalogue_path  # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, '..', 'data', 'tug-windows', 'dense-legs')
PLAN_TEN = ['99942', '350523', '441304', '382875', '307564', '10302', '762379', '2015 XA352', '89136', '363305']  # rule in run_tug_windows.py
EXTRA = ['341843', '2006 YF', '2025 VD24', '2016 UP41', '401954']  # best of the rest in the quick screen, closing from four or more places
CHECKS = ['382875', '762379', '350523']  # synodic period 3.1, 4.6 and 6.5 years
G0 = 9.80665


def masses(load_t, dry_t=54.0, cargo_t=10.0, dv=4.6, isp=2500.0):
    """Tonnes leaving the node and the asteroid, as phase0_chain_model.optimised_cycles computes them."""
    k = np.exp(dv * 1e3 / (G0 * isp))
    m_in = (dry_t + load_t) * (k - 1)
    return (dry_t + cargo_t + m_in) * k, dry_t + load_t + m_in


# Apophis passes the Earth on 13 April 2029 and leaves on another orbit. The catalogue elements (a = 0.922 AU) are those from before.
# JPL Horizons, osculating elements at JD 2466154.5 (2040), retrieved 2026-12-26: ../data/tug-windows/horizons-elements.json
AFTER_2029 = {'99942': {'a': 1.1031, 'e': 0.1891, 'i': 2.2219, 'om': 203.477, 'w': 71.58, 'ma': 38.4511, 'epoch': 2466154.5}}


def elements_of(names, catalogue=False):
    cand = prefilter(load_catalogue(catalogue_path()), h_max=23.0)
    el, ix = elements(cand), {r['pdes']: k for k, r in enumerate(cand)}
    res = {n: {k: float(v[ix[n]]) for k, v in el.items()} for n in names}
    return res if catalogue else {n: AFTER_2029.get(n, e) for n, e in res.items()}


def main():
    os.makedirs(OUT, exist_ok=True)
    names = ONLY.split(',') if ONLY else CHECKS if CHECK or LOAD or ORBIT else PLAN_TEN + EXTRA
    jobs = [(n, '', {}) for n in names]
    if CHECK:
        jobs = [(n, 'shift5', {'offset': 5.0}) for n in names]
        jobs += [(n, 'tof10', {'tof_step': 10.0, 'step': 20.0}) for n in names[:2]]
        jobs += [(n, 'modes', {'step': 20.0, 'modes': ((300, 105), (150, 150), (300, 60), (150, 60), (150, 90))}) for n in names[:2]]
    if LOAD:  # every other date of the first 18 years is enough to compare leg with leg
        jobs = [(n, f'load{LOAD}', {'mass_t': masses(float(LOAD)), 'step': 20.0, 'last': 2048.0}) for n in names]
    el = elements_of(names)
    if ORBIT:  # the planets pull: how much does the schedule change on the orbit of the middle of the period?
        import json
        rows = json.load(open(os.path.join(OUT, '..', 'horizons-elements.json')))['elements']
        el = {n: {k: v for k, v in rows[n][2].items() if k != 'miss_au'} for n in names}
        jobs = [(n, 'orbit2048', {'step': 20.0}) for n in names[:2]]
    for n, tag, kw in jobs:
        path = os.path.join(OUT, n.replace(' ', '_') + (f'-{tag}' if tag else '') + '.csv.gz')
        if os.path.exists(path) and not FRESH:
            continue
        t0 = time.time()
        rows, tried = T.solve_legs(el[n], n, **kw)
        T.write_legs(path, rows)
        print(f'{n} {tag}: {len(rows)} legs of {tried} solves, {time.time() - t0:.0f} s', flush=True)


if __name__ == '__main__':
    main()
