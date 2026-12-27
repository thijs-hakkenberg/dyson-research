"""A-073: outbound legs of four asteroids for tugs that leave with more cargo.

    python run_loaded_tug.py legs       # solves them, 6 processes; a file that is there is skipped
"""
import os
import sys
from multiprocessing import Pool

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, '..', 'data', 'loaded-tug')
TARGETS = ['99942', '2025 VD24', '350523', '401954']
START_T = {'as before': 175.0, '100 out, 225 home': 256.0, '225 out, empty home': 350.0, '225 both ways': 407.0}


def path(name, mass):
    return os.path.join(OUT, f"{name.replace(' ', '_')}-{mass:.0f}t.csv.gz")


def one(job):
    name, mass = job
    if os.path.exists(path(name, mass)):
        return
    import time
    t0 = time.time()
    import run_tug_legs as R
    import tug_windows as T
    rows, tried = T.solve_legs(R.elements_of([name])[name], name, step=20.0, last=2050.0, mass_t=(mass, 330.0), legs=('out',))
    T.write_legs(path(name, mass), rows)
    print(f'{name} {mass:.0f} t: {len(rows)} legs of {tried}, {time.time() - t0:.0f} s', flush=True)


if __name__ == '__main__' and 'legs' in sys.argv:
    with Pool(6) as p:
        p.map(one, [(n, m) for m in START_T.values() for n in TARGETS], chunksize=1)
