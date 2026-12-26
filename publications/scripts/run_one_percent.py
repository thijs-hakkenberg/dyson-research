"""Runs the study on growth from Phase 2 to a share of the Sun (A-050); writes publications/data/one-percent/results.json. Two processes, about a minute."""
import json
import sys
import time
from multiprocessing import Pool
from pathlib import Path

import numpy as np
from scipy.stats import spearmanr

import one_percent_model as M

OUT = Path(__file__).parent.parent / "data" / "one-percent" / "results.json"
N, DT, HORIZON = 1500, 1.0, 2000
SHARES = (1e-6, 1e-5, 1e-4, 1e-3, 1e-2, 1e-1)
FAIR = dict(share=1e-3, areal=0.25)
GOOD_LAUNCH = dict(eff=0.98, receive=0.95)
GOOD_HEAT = dict(rad_share=1.0, rad_K=1000)
LONG = dict(life=50, recycle=0.99)
ATTACKS = {
    "base": {}, "launch 98% and receiver 95% efficient": GOOD_LAUNCH, "radiators on the whole body at 1000 K": GOOD_HEAT,
    "collectors last 50 years, 99% recycled": LONG, "all three": {**GOOD_LAUNCH, **GOOD_HEAT, **LONG},
    "machinery 3 kg per kg a year": dict(machine=3.0), "machinery 0.3 kg per kg a year": dict(machine=0.3), "film made 5 times faster": dict(film_m2=1.65),
    "five years from rock to machine": dict(delay=5.0), "no heat carried off by the rock": dict(carry=0.0), "digging costs 1 MJ/kg": dict(mine=1.0),
}


def q(x):
    v = np.percentile(x, [10, 50, 90], method="nearest")
    return [None if not np.isfinite(i) else float(f"{i:.3g}") for i in v]


def row(r):
    y = r["years"]
    return dict(years=q(y), never=round(float(np.isinf(y).mean()), 3), reached_share_of_goal=q(r["reached"]),
                limit=dict(zip(("copying", "heat", "rock"), (np.bincount(r["limit"], minlength=3) / len(y)).round(3).tolist())),
                factories_t=q(r["factories"] / 1e3), rock_kg=q(r["rock"]))


def job(a):
    kind, name, src, share, areal, fixed, kw = a
    return kind, name, src, row(M.years_to(share, src, M.draw(N, **fixed), areal=areal, dt=DT, horizon=HORIZON, **kw))


def jobs():
    for d, a in M.DESIGNS.items():
        for sh in SHARES:
            for s in M.SOURCES:
                yield "table", f"{d} | {sh:g}", s, sh, a, {}, {}
    for goal, areal in ((1e-4, 0.62), (1e-3, 0.25), (1e-2, 0.25)):
        for n, f in ATTACKS.items():
            for s in M.SOURCES:
                yield "attacks", f"{goal:g}, {areal} kg/m2 | {n}", s, goal, areal, f, {}
        for s in M.SOURCES:
            for n, kw in (("thrown straight to 0.81 AU", dict(direct=True)), ("no heat limit", dict(heat=False)), ("100 times more factories at the start", dict(seeds=100.0)), ("swarm at 0.5 AU", dict(r_swarm=0.5))):
                yield "attacks", f"{goal:g}, {areal} kg/m2 | {n}", s, goal, areal, {}, kw
    for s in M.SOURCES:                                                # what the stellar engine lacks (CI-24): 550 times Phase 2
        yield "table", "deficit of 2.25 PW", s, 5.5e7 * M.UNIT / M.swarm_area(1.0), 0.62, {}, {}


def main():
    t = time.time()
    out = {"table": {}, "attacks": {}}
    with Pool(2) as pool:
        for kind, name, src, r in pool.imap(job, list(jobs()), chunksize=4):
            out[kind].setdefault(name, {})[src] = r
    p = M.draw(N)
    out["doubling_time_yr"] = {s: q(np.log(2) / np.maximum(M.growth_rate(p, s), 1e-12)) for s in M.SOURCES}
    out["most_product_kg_a_year"] = {s: q(M.max_rate(p, s)) for s in M.SOURCES}
    out["heat_MJ_per_kg_product"] = {s: {"slow spiral": q(M.heat_per_kg(p, s)[0] / 1e6), "thrown": q(M.heat_per_kg(p, s, direct=True)[0] / 1e6)} for s in M.SOURCES}
    out["what_decides"] = {}
    for s in M.SOURCES:
        r = M.years_to(1e-3, s, p, areal=0.25, dt=DT, horizon=HORIZON)
        score = np.where(np.isfinite(r["years"]), -r["years"], -HORIZON * (2 - r["reached"]))
        c = {k: round(float(spearmanr(p[k], score)[0]), 2) for k in (*M.INPUT, *M.RATES)}
        out["what_decides"][s] = dict(sorted(c.items(), key=lambda kv: -abs(kv[1]))[:6])
    out["most_held_share_of_sun"] = {}
    for d, a in M.DESIGNS.items():
        for n, f in (("base", {}), ("all three improvements", ATTACKS["all three"])):
            x = {s: M.most_held(s, M.draw(N, **f), a) for s in M.SOURCES}
            e = {s: dict(share=q(v["share"]), limited_by_heat=float(np.mean(v["by_heat"])), fleet_over_swarm=q(v["fleet"])) for s, v in x.items()}
            e["together"] = q(np.sum([v["share"] for v in x.values()], 0))
            out["most_held_share_of_sun"][f"{d} | {n}"] = e
    p2 = M.draw(2 * N, seed=51)
    out["stable_never_0.01pct"] = {s: [out["table"]["without laser sheet | 0.0001"][s]["never"],
                                       round(float(np.isinf(M.years_to(1e-4, s, p2, areal=0.25, dt=DT / 2, horizon=HORIZON)["years"]).mean()), 3)] for s in M.SOURCES}
    out["scarce_needed_over_whole_body"] = M.scarce()
    out["hits"] = {f"{s:g}": dict(years_between_hits_unsteered=M.hit_years(s), days_to_remove_a_dead_unit=M.dead_time_allowed(s)) for s in SHARES}
    out["earth_dimming_at_1pct"] = {f"tilt {i}": M.earth_dimming(0.01, i) for i in (2, 10, 30, 60, 90)}
    out["share_of_time_edge_on"] = M.edge_on_time()
    out["flat_ring_half_angle_deg_for_1pct"] = float(np.degrees(np.arcsin(0.01)))
    out["share_from_earth_at_1Gt_a_year_for_100_yr"] = M.closure_needed()
    out["energy_payback"] = M.energy_check()
    m = M.SOURCES["Mercury"]
    w = m["mass"] * 9.03e6 * 9 / (31.2 * M.YR)                         # Armstrong & Sandberg: a tenth of the energy lifts, nine tenths are chemistry and loss
    out["mercury_in_31_years"] = dict(heat_W=w, surface_K_if_heat_stays=float(M.surface_K(w, m["area"])))
    out["run"] = dict(draws=N, step_yr=DT, horizon_yr=HORIZON, seconds=round(time.time() - t, 1))
    OUT.write_text(json.dumps(out, indent=1))
    if "-v" in sys.argv:
        print(json.dumps(out, indent=1))


if __name__ == "__main__":
    main()
