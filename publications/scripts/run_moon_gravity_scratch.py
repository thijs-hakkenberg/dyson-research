"""
rq-0-52: how much of the Moon's +135 m/s per leg is repair, and how much is the Moon?

    python run_moon_gravity_scratch.py [--orbit=halo-120] [--place=0] [--cap=5.0] [--cycle=5.0] [--legs=5] [--workers=5]

run_moon_gravity_check.py repaired the patched-swingby legs in the full model: departure and
perilune dates held where the patched solution put them, each SLSQP stage boxed round its
start and stopped at an evaluation cap. Its extra Δv is an upper bound. Here a few of its legs,
chosen across the spread of that extra (10th, 50th, 75th and 90th percentile and the
largest), are solved two more ways:

  converged: the same problem (dates fixed, the same box per stage), but with SLSQP given
             ten times the evaluations and time, so it stops by converging, not by the cap;
  free:      from the converged solution, the departure date and the perilune date free
             (±20 days, as the patched solver allows the burn date) and no box round the
             path (moon_gravity.FreeLeg).

The gap from the check to `converged` is what stopping early cost; from `converged` to `free`
is what holding the patched dates cost. What is left after `free` is nearer the Moon's own
cost. It is still a local optimum from the patched start, with the patched node count.

Writes publications/data/nea-trajectories/node-moon-gravity-scratch-<orbit>-p<place>-c<cap>-y<cycle>.json
"""

from __future__ import annotations

import csv
import json
import os
import sys
import time
from multiprocessing import Pool

import numpy as np


def arg(name, default):
    for a in sys.argv[1:]:
        if a.startswith(f'--{name}='):
            return a.split('=', 1)[1]
    return default


ORBIT = arg('orbit', 'halo-120')
PLACE = int(arg('place', '0'))
CAP = float(arg('cap', '5.0'))
CYCLE = float(arg('cycle', '5.0'))
LEGS = int(arg('legs', '5'))
WORKERS = int(arg('workers', '5'))
STAGE_SECONDS = float(arg('stage-seconds', '9000'))  # wall-clock limit of one SLSQP stage
STAGES = int(arg('stages', '5'))
TARGETS = arg('targets', '')  # comma-separated: the legs of these that the check did not solve, instead of the quantiles
QUANTILES = (0.10, 0.50, 0.75, 0.90, 1.00)
WINDOW, SEEDS, SECONDS = 10.0, 3, 900.0
TAG = f'-c{CAP:g}-y{CYCLE:g}'
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'data', 'nea-trajectories')
CHECK = os.path.join(OUT, f'node-moon-gravity-{ORBIT}-p{PLACE}{TAG}-legs.csv')
LEGS_IN = os.path.join(OUT, f'node-legs-direct-{ORBIT}-p{PLACE}{TAG}-legs.csv')
SUMMARY = os.path.join(OUT, f'node-moon-gravity-scratch-{ORBIT}-p{PLACE}{TAG}{"-unsolved" if TARGETS else ""}.json')


def key(r):
    return (r['target'], r['leg'], int(r['burn_ms']), round(float(r['budget']), 3), round(float(r['depart']), 3), round(float(r['tof']), 3))


def unsolved():
    """Legs of TARGETS that the check left unsolved."""
    by = {key(r): r for r in csv.DictReader(open(LEGS_IN))}
    return [('unsolved', r, by[key(r)]) for r in csv.DictReader(open(CHECK)) if r['ok'] != 'True' and r['target'] in TARGETS.split(',')]


def chosen():
    """Legs the check solved, at the quantiles of their extra Δv (a different leg each)."""
    ok = sorted((r for r in csv.DictReader(open(CHECK)) if r['ok'] == 'True'), key=lambda r: float(r['extra_ms']))
    picks, taken = [], set()
    for q in QUANTILES[:LEGS]:
        i = min(int(round(q * (len(ok) - 1))), len(ok) - 1)
        while i in taken and i > 0:
            i -= 1
        taken.add(i)
        picks.append((q, ok[i]))
    by = {key(r): r for r in csv.DictReader(open(LEGS_IN))}
    return [(q, r, by[key(r)]) for q, r in picks]


def summary(ch):
    return {k: (round(float(v), 2) if isinstance(v, (float, np.floating)) else v) for k, v in vars(ch).items()}


def run(job):
    sys.argv = [sys.argv[0], f'--orbit={ORBIT}']
    import node_leg_direct as d
    import moon_gravity as mg
    import run_node_legs_direct as R
    ctx = R.setup()
    q, checked, r = job
    t0 = time.time()
    out = r['leg'] == 'out'
    T_earth = (float(r['depart']) if out else float(r['depart']) + float(r['tof'])) - d.J2000
    clocks = d.Clocks(PLACE / 8, ctx['orbit'].period_days)
    clocks = clocks if out else clocks.mirrored()
    lon, lat, burn, budget = float(r['lon']), float(r['lat']), float(r['burn_ms']), float(r['budget'])
    esc = T_earth if out else -T_earth
    v, sol, _, _ = d.reachable(ctx['orbit'], ctx['clouds'][int(burn)], clocks, lon, lat, float(r['vinf']), burn, esc, WINDOW, budget, n_seeds=SEEDS, seconds=SECONDS)
    res = {'quantile': q, 'target': r['target'], 'leg': r['leg'], 'burn_ms': int(burn), 'budget': budget, 'depart': float(r['depart']),
           'check': {k: checked[k] for k in ('extra_ms', 'corrections_ms', 'corrections', 'burn_ms_full', 'iterations', 'seconds')}}
    if sol is None:
        return dict(res, error='the patched leg was not found again')
    args = (ctx['orbit'], clocks, sol.x, sol.flown.encounter_days, burn, v * d.direction(lon, lat), esc, WINDOW, budget)
    leg = mg.FullLeg(*args)
    leg.max_evals, leg.max_seconds = 10 * mg.MAX_EVALS, STAGE_SECONDS
    _, conv, z = leg.solve(maxiter=1000, restarts=STAGES)
    res['converged'] = summary(conv)
    free = mg.FreeLeg(*args)
    free.max_evals, free.max_seconds = 10 * mg.MAX_EVALS, STAGE_SECONDS
    z0 = np.r_[z, 0.0, 0.0] if conv.ok else np.zeros(free.n)
    t1 = time.time()
    best, its, rr = z0, 0, None
    for _ in range(STAGES):
        rr, feasible = free._stage(best, 1000, free.max_evals, free.max_seconds)
        its += rr.nit
        best = rr.x
        if feasible and rr.success:
            break
    fch = free.report(best, bool(rr.success), its)
    fch.seconds = time.time() - t1
    res['free'] = summary(fch)
    res['free_started_from'] = 'converged' if conv.ok else 'patched'
    res['seconds'] = round(time.time() - t0)
    print(json.dumps(res), flush=True)
    return res


def main():
    jobs = unsolved() if TARGETS else chosen()
    print(f'{len(jobs)} legs:', [(q, r['target'], r['leg'], r['extra_ms']) for q, r, _ in jobs], flush=True)
    with Pool(min(WORKERS, len(jobs))) as pool:
        results = list(pool.imap(run, jobs, chunksize=1))
    rows = [x for x in results if 'free' in x]
    pick = lambda part, k: [x[part][k] for x in rows if x[part]['ok']] if part != 'check' else [float(x['check'][k]) for x in rows if x['check'][k] not in ('', 'nan')]
    out = {'orbit': ORBIT, 'place': PLACE, 'leg_cap_kms': CAP, 'cycle_cap_yr': CYCLE,
           'method': 'check: patched dates, box 3000 km / 100 m/s per stage, 300 evaluations or 900 s per stage, 3 stages; '
                     f'converged: the same with 3000 evaluations or {STAGE_SECONDS:g} s per stage, {STAGES} stages; '
                     'free: from converged, departure and perilune dates free within ±20 days, no box, the same caps',
           'extra_ms': {part: pick(part, 'extra_ms') for part in ('check', 'converged', 'free')},
           'legs': results}
    json.dump(out, open(SUMMARY, 'w'), indent=1)
    print(json.dumps(out['extra_ms'], indent=1))


if __name__ == '__main__':
    main()
