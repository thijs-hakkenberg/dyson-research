"""Solves the tug legs of the water-bearing targets over a longer span (A-042).

    python run_water_legs.py [--load=300 | --load=600]

The rq-0-52 leg file has departures from 2030 to 2040 only, too short to see a tug come back to the same window.
This runs the same solver (run_trajectory_flyby_model.target_legs, halo node, inclined Moon) for the targets in water_trips.GROUPS with
outbound departures 2030-2044 and returns 2030-2051, and keeps up to 120 seeds per leg instead of 40.
The study tug (330 t leaving the asteroid) is a 50 t tug with 225 t of water. --load solves both legs again for a 60 t tug of the
same power with 300 or 600 t of water, for the targets used in the cost model.
Writes publications/data/water-trips/{legs-water.csv, legs-load-300.csv, legs-load-600.csv}.
"""

from __future__ import annotations

import csv
import dataclasses
import os
import sys
import time
from multiprocessing import Pool

import numpy as np

sys.argv.append('--model=halo')  # read by run_trajectory_flyby_model at import
import run_trajectory_flyby_model as F  # noqa: E402
from nea_accessibility import TUG_IN, TUG_OUT, elements, load_catalogue, prefilter, jd  # noqa: E402
from run_nea_accessibility import catalogue_path  # noqa: E402
from run_trajectory_study import YEAR, pick_seeds  # noqa: E402
from water_trips import GROUPS, HERE  # noqa: E402

OUT = os.path.join(HERE, '..', 'data', 'water-trips')
F.grids = lambda step: (np.arange(jd(2030.0), jd(2044.0), step), np.arange(jd(2030.0), jd(2051.0), step))
F.pick_seeds = lambda dv, which, grid, cap: pick_seeds(dv, which, grid, cap, limit=120)
LOAD = next((int(a.split('=')[1]) for a in sys.argv if a.startswith('--load=')), None)
MASS = {300: (175.0, 435.0), 600: (241.0, 799.0)}  # t leaving the node and leaving the asteroid, at 4.6 km/s per leg and 2,500 s
if LOAD:
    F.TUG_OUT = dataclasses.replace(TUG_OUT, mass_kg=MASS[LOAD][0] * 1e3)
    F.TUG_IN = dataclasses.replace(TUG_IN, mass_kg=MASS[LOAD][1] * 1e3)


def main():
    t0 = time.time()
    cand = prefilter(load_catalogue(catalogue_path()), h_max=23.0)
    el, index = elements(cand), {r['pdes']: k for k, r in enumerate(cand)}
    names = ['101955', '162173', '175706', '65679'] if LOAD else list(GROUPS)
    jobs = [({k: v[index[n]] for k, v in el.items()}, n) for n in names]
    with Pool(2) as pool:
        by = dict(pool.imap_unordered(F.target_legs, jobs, chunksize=1))
    name = f'legs-load-{LOAD}.csv' if LOAD else 'legs-water.csv'
    with open(os.path.join(OUT, name), 'w', newline='') as f:
        w = csv.writer(f)
        w.writerow(['target', 'burn_ms', 'budget_days', 'leg', 'depart_year', 'tof_days', 'revs', 'low_thrust_kms', 'thrust_fraction', 'allowance_days'])
        for n in names:
            for l in by[n]:
                w.writerow([n, l['burn_ms'], l['budget_days'], l['leg'], round(YEAR(l['depart']), 3), l['tof'], l['revs'], round(l['dv'], 3),
                            round(l['thrust_fraction'], 3), round(l['allowance'], 1)])
    print(name, {n: len(by[n]) for n in names}, f'{time.time() - t0:.0f} s')


if __name__ == '__main__':
    main()
