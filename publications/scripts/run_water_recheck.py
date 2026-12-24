"""Runs the Paper 05 recheck (A-033) and writes publications/data/paper05-recheck/results.json."""
import json, sys, time
from pathlib import Path
import numpy as np
from scipy.stats import spearmanr
import water_recheck as W
from water_extraction_mc import probability_asteroid_cheaper, run_all_sources, sensitivity_analysis

P = dict(inputs="printed", transit="printed")
CASES = {
    "archived code": {},
    "printed transit equation only": dict(transit="printed"),
    "printed vehicle inputs only": dict(inputs="printed"),
    "printed production equation only (no extraction cap)": dict(production="printed"),
    "printed payload equation only (the misprint)": dict(payload="printed"),
    "printed vehicle inputs + transit equation": P,
    "as printed, payload equation corrected": dict(P, production="printed"),
    "as printed, literally": dict(P, production="printed", payload="printed"),
    "archived, trips must fit in 30 years": dict(trips="in_program"),
    "archived, fleet paid once": dict(fleet="per_trip"),
    "archived, transit equation, trips fit in 30 years": dict(transit="printed", trips="in_program"),
    "as printed, payload corrected, trips fit in 30 years": dict(P, production="printed", trips="in_program"),
    "as printed, payload corrected, trips fit, fleet paid once": dict(P, production="printed", trips="in_program", fleet="per_trip"),
    "printed inputs + transit, trips fit in 30 years": dict(P, trips="in_program"),
}
pct = lambda x: [round(float(v), 3 if abs(np.median(x)) < 10 else 0) for v in np.percentile(x, [10, 50, 90])]


def row(a, l):
    return {"asteroid_cheaper_pct": round(100 * float((a < l).mean()), 1), "asteroid_usd_kg": pct(a), "lunar_usd_kg": pct(l),
            "asteroid_over_lunar": pct(a / l)}


if __name__ == "__main__":
    t0 = time.time()
    n = 100_000
    uA, uL = W.draws(n)
    out = {"reproduce": {}, "cases": {}, "baseline_usd_kg": {}, "thrust": {}, "rank_correlation": {}}
    out["reproduce"]["asteroid_cheaper_pct"] = round(100 * probability_asteroid_cheaper(), 1)
    old = run_all_sources()
    out["reproduce"]["medians"] = {k: [round(v.p10_per_kg), round(v.median_per_kg), round(v.p90_per_kg)] for k, v in old.items()}
    out["reproduce"]["spearman_asteroid"] = {s.param_name: round(s.rho, 2) for s in sensitivity_analysis(old["C-type NEA"])}
    for name, s in CASES.items():
        a, l = W.compare(uA, uL, **s)
        out["cases"][name] = {"setting": s, **row(a, l)}
        s = {**W.ARCHIVED, **s}
        out["baseline_usd_kg"][name] = [round(float(np.squeeze(W.cost_per_kg(W.baseline(k, s["inputs"]), **s)))) for k in ("nea", "lunar")]
    b, c = W.compare(*W.draws(n, 7), **P)
    out["second_seed"] = row(b, c)
    for name, s in {"printed inputs + transit": P, "as printed, payload corrected": dict(P, production="printed"),
                    "as printed, payload corrected, trips fit": dict(P, production="printed", trips="in_program")}.items():
        out["thrust"][name] = {f"{2*k:g} N": {"tau_yr": round(float(W.trip_years(W.BASE["nea"], k)), 2),
                               "asteroid_cheaper_pct": round(100 * float(np.mean(np.less(*W.compare(uA, uL, **s, thrust=k)))), 1)}
                               for k in (0.5, 1, 2, 5, 10)}
        a, l = W.compare(uA, uL, **s)
        r = {f"{src}.{k}": round(float(spearmanr(u[:, i], a / l)[0]), 2) for src, u in (("nea", uA), ("lunar", uL))
             for i, k in enumerate(W.CODE_RANGE[src])}
        out["rank_correlation"][name] = dict(sorted(r.items(), key=lambda x: -abs(x[1]))[:8])
    out["scale_usd_kg"] = {}
    for tonnes in (500, 5000, 50000):   # yearly; capital and fleet do not grow with scale, so this flatters local water
        v = []
        for k in ("nea", "lunar"):
            v.append(round(float(np.squeeze(W.cost_per_kg({**W.baseline(k, "printed"), "target_annual_kg": tonnes * 1e3}, transit="none", production="printed")))))
        out["scale_usd_kg"][f"{tonnes} t/yr"] = v
    out["seconds"] = round(time.time() - t0, 1)
    f = Path(__file__).parent.parent / "data" / "paper05-recheck" / "results.json"
    f.parent.mkdir(parents=True, exist_ok=True)
    f.write_text(json.dumps(out, indent=1) + "\n")
    print(f.read_text() if "-v" in sys.argv else f)
