"""Runs the study on a collector without laser sheet (A-051) and the triggers at the launch prices per date (A-052). Under a minute.
Writes publications/data/plain-collector/results.json."""
import json
from pathlib import Path

import numpy as np

import material_demand_model as M
import plain_collector_model as P

OUT = Path(__file__).parent.parent / "data" / "plain-collector" / "results.json"
q = lambda x: [float(f"{v:.3g}") if np.isfinite(v) else None for v in np.percentile(x, [10, 50, 90], method="nearest")]
PRICE = {2026: (1400, 1600, 3250), 2030: (400, 750, 1600), 2035: (100, 200, 700), 2040: (24, 150, 300)}      # $/kg to low orbit, SOURCES.md of onboard-load


def main():
    r, r2 = P.compare(), P.compare(seed=77)
    out = {n: {k: q(v) for k, v in r[n].items()} for n in ("with sheet", "plain", "common")}
    share = lambda r, k: q(1 - r["plain"][k] / r["with sheet"][k])
    keys = ("t", "machine_years", "import_t", "first_1000_usd")
    out["share_of_the_sheet"] = {k: share(r, k) for k in keys}
    out["share_of_the_sheet_other_seed"] = {k: share(r2, k) for k in keys}
    out["film_kg_m2"], out["common_film_kg_m2"] = q(r["film_kg_m2"]), q(r["common_kg_m2"])
    out["common_over_film_medians"] = float(np.median(r["common_kg_m2"]) / np.median(r["film_kg_m2"]))
    out["common_over_1.5_times_film"] = float((r["common_kg_m2"] > 1.5 * r["film_kg_m2"]).mean())
    trig = {}
    for L in sorted({v for p in PRICE.values() for v in p} | {1000}):
        z = M.draw(10_000, 1, launch=float(L))
        b = M.break_even(z, lambda t: M.lunar_stock(z, t), M.earth_stock(z))      # the rule behind the plan's 50,000 t at $400: steady pace, no ramp
        trig[L] = dict(t_a_year=q(b), never_below_1Mt=float((b > 1e6).mean()), with_ten_years_of_ramp=q(M.ramped_break_even(z))[1])
    out["lunar_trigger_by_launch_price"] = trig
    out["price_by_date"] = PRICE
    OUT.write_text(json.dumps(out, indent=1))
    print(json.dumps(out, indent=None))


if __name__ == "__main__":
    main()
