"""A-050 at the doubling times that real industry showed (rq-2-38 review, research/rq-2-38-doubling-time). Writes data/one-percent/pace.json, about half a minute."""
import json
import time
from multiprocessing import Pool
from pathlib import Path

import numpy as np

import one_percent_model as M
from run_one_percent import q, row

OUT = Path(__file__).parent.parent / "data" / "one-percent" / "pace.json"
N, DT, HORIZON = 600, 1.0, 4000
PACES = {  # years per doubling, from the review
    "1.1, wartime aircraft floor space": 1.1, "2.2, solar module output 1990-2010": 2.2, "5, limit in the brief": 5.0, "7.3, US machine tools 1940-45": 7.3,
    "10.7, middle of whole stocks": 10.7, "16.6, world machinery": 16.6, "range of whole stocks, 4.3-10.7-26.4": None,
}
GOALS = {"2.25 PW": (5.5e7 * M.UNIT / M.swarm_area(1.0), 0.62), "1e-05": (1e-5, 0.25), "0.0001": (1e-4, 0.25)}


def job(a):
    name, T, goal, src, n, seed = a
    if T is None:
        T = 10.67 * np.exp(np.random.default_rng(7).standard_normal(n) * np.log(26.43 / 4.31) / 2.563)
    share, areal = GOALS[goal]
    return name, goal, src, row(M.years_to(share, src, M.paced(M.draw(n, seed=seed), T), areal=areal, dt=DT, horizon=HORIZON))


def main():
    t, out = time.time(), {"table": {}}
    todo = [(n, T, g, s, N, 50) for n, T in PACES.items() for g in GOALS for s in ("Mercury", "Moon")]
    with Pool(2) as pool:
        for name, goal, src, r in pool.imap(job, todo):
            out["table"].setdefault(name, {}).setdefault(goal, {})[src] = r
        out["stable_7.3_0.01pct_Mercury"] = [r["years"] for *_, r in pool.map(job, [("7.3", 7.3, "0.0001", "Mercury", n, s) for n, s in ((N, 50), (2 * N, 51))])]
    p = M.draw(N)
    out["machinery_needed_kg_per_kg_a_year"] = {n: q(M.paced(p, T)["machine"]) for n, T in PACES.items() if T}
    out["run"] = dict(draws=N, step_yr=DT, horizon_yr=HORIZON, seconds=round(time.time() - t, 1))
    OUT.write_text(json.dumps(out, indent=1))


if __name__ == "__main__":
    main()
