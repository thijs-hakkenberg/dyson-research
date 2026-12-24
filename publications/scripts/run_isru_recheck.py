"""Runs the Paper 01 recheck (A-029) and writes publications/data/paper01-recheck/results.json. About three minutes."""
import json, sys, time
from pathlib import Path
import numpy as np
from scipy.stats import spearmanr
import isru_recheck as R
from isru_mc import sample_mc_params
from isru_model import BASELINE, find_crossover

H = 40_000
SWEEP = 2_000       # draws for the capital sweep and the larger plants; the other cases use all draws
SC, TR = dict(), dict(first=R.TRUSS)
BOTH_SC = dict(isru_first=R.BLEND)
# name: (cost settings, comparison settings)
CASES = {
    "paper": (SC, {}),
    "paper, capital payments as in the equation": (SC, dict(clamp=False)),
    "equal dates": (SC, dict(common=True)),
    "truss price on Earth, own dates": (TR, {}),
    "equal dates and truss price": (TR, dict(common=True)),
    "equal dates, both routes spacecraft-class": (BOTH_SC, dict(common=True)),
    "own dates, no learning plateau": (dict(plateau=False), {}),
    "equal dates, no learning plateau": (dict(plateau=False), dict(common=True)),
    "equal dates, truss price, Earth learning 0.90": (dict(first=R.TRUSS, lr_e=0.90), dict(common=True)),
    "paper, r=0": (SC, dict(r=0.0)), "paper, r=3%": (SC, dict(r=0.03)), "paper, r=8%": (SC, dict(r=0.08)),
    "equal dates, r=3%": (SC, dict(r=0.03, common=True)), "equal dates, r=8%": (SC, dict(r=0.08, common=True)),
    "truss price, r=0": (TR, dict(r=0.0)),
    "equal dates and truss price, r=3%": (TR, dict(r=0.03, common=True)),
}
for f in (0.1, 0.2, 0.3, 0.5, 0.77, 1.54, 2.31):
    CASES[f"equal dates, capital x{f}"] = (SC, dict(common=True, k=f))
    CASES[f"equal dates and truss price, capital x{f}"] = (TR, dict(common=True, k=f))
pct = lambda x, d=2: [round(float(v), d) for v in np.percentile(x, [10, 50, 90])] if len(x) else None


def summarise(x, ratio, h):
    ok = x < h
    return {"crossover_pct": round(100 * float(ok.mean()), 1), "crossover_by_20000_pct": round(100 * float((x <= 20000).mean()), 1),
            "crossover_unit_if_any": pct(x[ok], 0), "median_all_draws": round(float(np.median(x))) if np.median(x) < h else f">{h}",
            "isru_over_earth_at_20000": pct(ratio)}


def main(n=10_000, seed=42):
    t0 = time.time()
    arrays = sample_mc_params(np.random.default_rng(seed), n)
    ns = np.arange(1, H + 1.0)
    x = {k: np.empty(n) for k in CASES}
    ratio = {k: np.empty(n) for k in CASES}
    for i in range(n):
        q = {k: float(v[i]) for k, v in arrays.items()}
        memo = {}
        for name, (cs, vs) in CASES.items():
            if 'capital x' in name and i >= SWEEP:
                continue
            key = repr(cs)
            if key not in memo:
                memo[key] = R.unit_costs(q, ns, **cs)
            e, l = R.compare(q, ns, memo[key], **vs)
            x[name][i] = R.first_crossing(e, l, ns)
            ratio[name][i] = l[19999] / e[19999]
    out = {"n": n, "seed": seed, "cases": {k: summarise(*(a[k][:SWEEP if "capital x" in k else n] for a in (x, ratio)), H) for k in CASES}}
    half = n // 2
    out["halves"] = {k: [round(100 * float((x[k][s] < H).mean()), 1) for s in (slice(0, half), slice(half, n))]
                     for k in ("paper", "equal dates", "equal dates and truss price")}
    out["rank_correlation_of_ratio"] = {}
    for name in ("equal dates", "equal dates and truss price"):
        c = {k: round(float(spearmanr(v, ratio[name])[0]), 2) for k, v in arrays.items()}
        out["rank_correlation_of_ratio"][name] = dict(sorted(c.items(), key=lambda z: -abs(z[1]))[:7])
    # Larger plant and longer horizon, on a coarse unit grid: 10x and 100x the yearly output, capital up with output^s
    edges = np.unique(np.round(np.geomspace(1, 4e6, 6000)))
    mid, dn = np.sqrt(edges[1:] * edges[:-1]), np.diff(edges)
    m = min(n, SWEEP)
    out["plant_size"] = {}
    for label, cs in (("spacecraft-class price", SC), ("truss price", TR)):
        for rate in (1, 10, 100):
            for s in (0.6, 1.0):
                v = np.empty(m); top = 80 * 500 * rate      # 80 years of output, as in the paper's horizon
                for i in range(m):
                    q = {k: float(a[i]) for k, a in arrays.items()}
                    v[i] = R.first_crossing(*R.compare(q, mid, R.unit_costs(q, mid, **cs), common=True, rate=rate, k=rate ** s, dn=dn), mid)
                out["plant_size"][f"{label}, output x{rate}, capital ~ output^{s}"] = round(100 * float((v <= top).mean()), 1)
    b = {**BASELINE}
    out["deterministic"] = {
        "undiscounted": find_crossover(b, H), "npv lump": find_crossover(b, H, discount=True),
        "npv phased": find_crossover(b, H, discount=True, phased_k_years=5),
        "npv phased, equal dates": find_crossover(b, H, discount=True, phased_k_years=5, common_schedule=True),
        "npv phased, equal dates, truss 22.5M": find_crossover({**b, "C_mfg1": 22.5e6, "C_labor1": 21.5e6}, H, discount=True, phased_k_years=5, common_schedule=True),
        "npv phased, own dates, truss 22.5M": find_crossover({**b, "C_mfg1": 22.5e6, "C_labor1": 21.5e6}, H, discount=True, phased_k_years=5)}
    out["seconds"] = round(time.time() - t0, 1)
    return out


if __name__ == "__main__":
    f = Path(__file__).parent.parent / "data" / "paper01-recheck" / "results.json"
    f.parent.mkdir(parents=True, exist_ok=True)
    out = main(int(sys.argv[1]) if len(sys.argv) > 1 else 10_000)
    if out["n"] == 10_000:
        f.write_text(json.dumps(out, indent=1) + "\n")
    print(json.dumps(out, indent=None if out["n"] == 10_000 else 1))
