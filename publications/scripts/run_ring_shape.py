"""Runs the study on the shape of the swarm (A-045); writes publications/data/ring-shape/results.json. About half a minute, two processes."""
import json
import time
from multiprocessing import Pool
from pathlib import Path

import ring_shape_model as M

OUT = Path(__file__).parent.parent / "data" / "ring-shape" / "results.json"


def job(a):
    A, kw = a
    return dict(A=A, **kw, **M.flown(A, **kw))


def main():
    t = time.time()
    out = dict(one_line_at_25_km=M.RING_KM / 25, phase_2_distance_in_one_line_km=M.RING_KM / 1e5)
    out["squeeze"] = {f"{A:g}": dict(zip(("closest", "area"), M.squeeze(A))) for A in (1e-3, 0.01, 0.02, 0.05, 0.1, 0.2, 0.3, 0.5)}
    out["pairs"] = {f"{A:g}": M.closest_pair(A) for A in (0.01, 0.05, 0.1, 0.2, 0.3)}
    out["rope"] = {f"{s:g}, covering {d:g}": M.rope_for(s, d) for s in (1e-6, 1e-5, 1e-4, 1e-3, 1e-2, 0.05) for d in (0.5, 1.0, 2.0)}
    runs = [(A, {}) for A in (1e-4, 1e-3, 0.01, 0.02, 0.03, 0.04, 0.05)] + [(0.01, dict(years=100.0)), (0.03, dict(years=100.0)), (0.01, dict(dt=0.25)), (0.01, dict(gap=1e-6)), (0.01, dict(seed=9))]
    with Pool(2) as pool:
        out["flown_25_years"] = pool.map(job, runs, chunksize=1)
    out["dead_unit"] = {f"{s:g}": M.dead_unit(s) for s in (1e-5, 1e-4, 1e-3, 1e-2)}
    out["free_crossing_hits_per_unit_a_year"] = {f"{n:g}": M.crossing_hits(n) for n in (1e5, 1e7, 1e9, 1e11, 3.7e13, 3.7e14, 3.7e16)}
    out["seconds"] = round(time.time() - t, 1)
    OUT.write_text(json.dumps(out, indent=1))
    print(json.dumps(out, indent=1))


if __name__ == "__main__":
    main()
