"""Runs the study on industry that only copies itself (A-053); writes publications/data/own-growth/results.json. A few seconds."""
import json
from pathlib import Path

import numpy as np
from scipy.stats import spearmanr

import own_growth_model as M

OUT = Path(__file__).parent.parent / "data" / "own-growth" / "results.json"
q = lambda x: [None if not np.isfinite(v) else round(float(v), 3) for v in np.percentile(x, [10, 50, 90], method="nearest")]
CASES = {
    "1 machine makers only, buying all parts, people free": dict(scope="direct", robots=False),
    "2 whole chain, people free": dict(robots=False),
    "3 whole chain, robots for people": dict(),
    "4 whole chain, robots, buildings": dict(buildings=True),
}


def main():
    out = {"cases": {}}
    for n, kw in CASES.items():
        d = M.draws(**kw)
        out["cases"][n] = dict(K_years=q(d["K"]), output_per_machine_a_year=q(1 / d["K"]), doubling_years=q(d["T"]), above_5_years=float((d["T"] > 5).mean()))
    d = M.draws()
    out["what_decides_case_3"] = {k: round(float(spearmanr(d[k], d["T"])[0]), 2) for k in ("life", "delay", "robot")}
    out["by_year_case_3"] = {y: round(float(M.doubling(M.years_of_stock(y, 15, 1.0)[0], 1 / 15, 1.0)), 2) for y in range(1997, 2024, 2)}
    out["by_year_K_case_2"] = {y: round(float(M.years_of_stock(y, 15)[0]), 3) for y in range(1997, 2024, 2)}
    names = M.tables()["names"]
    codes = M.tables()["industries"]
    for key, kw in (("share_of_K_case_2", {}), ("share_of_K_case_3", dict(robot=1.0))):
        K, part = M.years_of_stock(**kw)
        out[key] = {names[codes[i]]: round(float(part[i] / K), 3) for i in np.argsort(-part)[:12]}
    full, _ = M.chain(2017)
    y = M.tables()["years"]["2017"]
    out["wages_per_dollar"] = float((full * np.array(y["wages"]) / np.array(y["output"])).sum())
    out["output_per_dollar"] = float(full.sum())
    one = lambda K, life=15.0, L=1.0: dict(K=round(float(K), 3), doubling_years=round(float(M.doubling(K, 1 / life, L)), 2))
    base = M.years_of_stock(robot=1.0)[0]
    out["attacks_case_3"] = {
        "base": one(base), "net stock": one(M.years_of_stock(robot=1.0, net=True)[0]), "machines run round the clock, 2 times the output": one(base / 2),
        "robots 5 dollars per dollar of wages": one(M.years_of_stock(robot=5.0)[0]), "robots 10": one(M.years_of_stock(robot=10.0)[0]), "three years of delay": one(base, L=3.0), "no delay": one(base, L=0.0),
        "a third of output for growth": one(3 * base), "everything needs twice the machines": one(2 * base), "four times": one(4 * base),
        "robots and buildings, twice the machines, two years of delay": one(2 * M.years_of_stock(robot=1.0, buildings=True)[0], L=2.0),
    }
    out["machines_factor_for_5_years"] = round(float(1 / (base * (np.log(2) / 5 + 1 / 15) * np.exp(np.log(2) / 5))), 2)
    out["case_4_two_goods_check"] = dict(one_good=one(M.years_of_stock(robot=1.0, buildings=True)[0]), two_goods_doubling=round(float(M.two_kinds()), 2))
    s = lambda y: sum(v["equipment"].get(str(y), 0) for v in M.tables()["invest"].values())
    out["real_economy_2017"] = dict(new_machines_over_gross_stock=s(2017) / float(np.nansum([sum(v["equipment"].get(str(2017 - n), 0) for n in range(15)) for v in M.tables()["invest"].values()])))
    out["check_seed"] = {n: q(M.draws(seed=99, n=1200, **kw)["T"]) for n, kw in CASES.items()}
    OUT.write_text(json.dumps(out, indent=1))
    print(json.dumps(out, indent=1))


if __name__ == "__main__":
    main()
