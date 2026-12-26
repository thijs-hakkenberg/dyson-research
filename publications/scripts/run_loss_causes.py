"""A-049: losses that ignore distance, and the orbit; writes publications/data/loss-causes/results.json (about 80 s, one core)"""
import json
import time
from pathlib import Path
import numpy as np
import film_ageing_model as F
import loss_causes_model as L
import swarm_orbit_model as O

OUT = Path(__file__).parent.parent / "data" / "loss-causes" / "results.json"
q = lambda v: [float("%.3g" % a) for a in np.percentile(v, [10, 50, 90])]
share = lambda c: float(np.round(np.mean(c), 4))


def fates(p, v, x, r, **kw):
    f = L.lives(p, v, x, r, **kw)
    out = {k: q(f[k]) for k in ("ignores", "early", "random", "sun", "heat", "dust", "wear", "life", "film_years", "rate")}
    out["ignores_mean"] = float(np.round(f["ignores"].mean(), 3))
    out["chance_above_80pct"], out["chance_above_50pct"] = share(f["ignores"] > 0.8), share(f["ignores"] > 0.5)
    return out


def bet(p, v, x, r=L.FAR, base=L.REF, **kw):
    c, b, near, far = L.orbit(p, v, x, r, base, what=True, **kw)
    return dict(usd_per_mwh=q(c), cheaper=share(c < 1), cheaper_by_5pct=share(c < 0.95), dearer_by_2pct=share(c > 1.02), built_a_year=q(b), life_ratio=q(far["life"] / near["life"]),
                ignores_near=q(near["ignores"]), ignores_far=q(far["ignores"]), above_80pct_near=share(near["ignores"] > 0.8), above_80pct_far=share(far["ignores"] > 0.8))


def flip(p, v, x, by, top=400.0, **kw):
    """Grow one input until the median cost of 0.81 equals that of 0.70. by: random or film."""
    def run(m):
        return L.orbit(p, v, dict(x, random=x["random"] * m), what=True, **kw) if by == "random" else L.orbit(p, v, x, what=True, film=m, **kw)
    lo, hi = 1.0, top
    if np.median(run(hi)[0]) < 1:
        return None
    for _ in range(10):
        m = (lo * hi) ** 0.5
        lo, hi = (m, hi) if np.median(run(m)[0]) < 1 else (lo, m)
    c, _, a, b = run(lo)
    return dict(times=float("%.3g" % lo), random_a_year=q(x["random"] * (lo if by == "random" else 1)), film_years_at_070=q(a["film_years"]), ignores_070=q(a["ignores"]), ignores_081=q(b["ignores"]),
                not_worn_070=q(1 - a["wear"]), life_070=q(a["life"]), life_081=q(b["life"]))


def study(n=20_000, seed=0):
    p, v, x = L.everything(n, seed)
    nil, one = 0 * x["random"], 0 * x["random"] + 1
    out = {"fate": {f"{r:g} AU": fates(p, v, x, r) for r in (0.65, 0.70, 0.81, 1.0)}}
    out["orbit"] = {"0.81 against 0.70": bet(p, v, x), "0.81 against 0.65": bet(p, v, x, base=0.65), "0.65 against 0.70": bet(p, v, x, r=0.65),
                    "0.85 against 0.81": bet(p, v, x, r=0.85, base=0.81), "0.90 against 0.81": bet(p, v, x, r=0.90, base=0.81)}
    c = []
    for r in O.RADII:
        f = L.lives(p, v, x, r)
        c.append(O.compare(p, r, life=L.years_equal(f["output"]) / p["film_life"])["usd_per_mwh"])
    out["how_often_best"] = {f"{r:g}": share(np.argmin(c, 0) == i) for i, r in enumerate(O.RADII)}
    level = dict(x, sun_part=nil, heat_part=nil, dust_area=nil)          # every random loss ignores distance
    out["flip"] = {"random losses, causes as sourced": flip(p, v, x, "random"), "random losses, all ignore distance": flip(p, v, level, "random"),
                   "random losses, all ignore distance, film 30% steady (A-017)": flip(p, v, level, "random", steady=v["steady"]),
                   "film life, causes as sourced": flip(p, v, x, "film"), "film life, all random losses ignore distance": flip(p, v, level, "film"),
                   "film life, all ignore distance, film 30% steady (A-017)": flip(p, v, level, "film", steady=v["steady"])}
    # draw by draw, all random losses ignoring distance: how large is the share when 0.70 becomes cheaper?
    m = np.geomspace(0.03, 300, 16)
    grid = [L.orbit(p, v, dict(level, random=x["random"] * k), what=True) for k in m]
    cost, near = np.array([g[0] for g in grid]), np.array([1 - g[2]["wear"] for g in grid])
    i, ever, me = (cost > 1).argmax(0), (cost > 1).any(0), np.arange(n)
    j = np.maximum(i, 1)
    w = (1 - cost[j - 1, me]) / (cost[j, me] - cost[j - 1, me])
    at = near[j - 1, me] + w * (near[j, me] - near[j - 1, me])
    out["flip_draw_by_draw"] = dict(never=share(~ever), already_at_the_lowest_rate=share(ever & (i == 0)), share_070_at_flip=q(at[ever & (i > 0)]))
    out["by_share_at_070_all_ignore"] = {}
    s, a = near.ravel(), cost.ravel()
    for lo in np.arange(0, 1, 0.1):
        w = (s >= lo) & (s < lo + 0.1)
        if w.sum() > 500:
            out["by_share_at_070_all_ignore"][f"{lo:.0%}-{lo + 0.1:.0%}"] = dict(usd_per_mwh=q(a[w]), cheaper=share(a[w] < 1))
    out["retired_by_plan"] = {f"after {y} years": bet(p, v, x, retire=float(y)) for y in (5, 10, 15, 20, 25, 30, 40)}
    lo, hi = 5.0, 30.0
    for _ in range(9):
        m = (lo + hi) / 2
        lo, hi = (m, hi) if np.median(L.orbit(p, v, x, retire=m)[0]) > 1 else (lo, m)
    out["retired_by_plan_tie_years"] = round(lo, 1)
    out["retired_after_10_years_081_against_065"] = bet(p, v, x, base=0.65, retire=10.0)
    ten = dict(level, random=np.minimum(10 * x["random"], 5))
    out["losses_ten_times_all_ignore_081_against_065"] = bet(p, v, ten, base=0.65)
    fix = lambda **k: dict(x, **{a: one * b for a, b in k.items()})
    out["by_rate_and_film"] = {f"{w:g} years at 0.70": {f"{a:.1%} a year": (lambda t: dict(ignores_070=q(t[2]["ignores"])[1], ignores_081=q(t[3]["ignores"])[1], life_070=q(t[2]["life"])[1], life_081=q(t[3]["life"])[1], usd_per_mwh=q(t[0]), cheaper=share(t[0] < 1)))(
        L.orbit(dict(p, film_life=one * w), v, dict(level, random=one * a), what=True)) for a in (0.001, 0.01, 0.03, 0.1)} for w in (5, 10, 20, 40, 80)}
    weak = dict(v, p=0.5 * one, ea_light=nil, proton=0.7 * one, split=[0.5 * one, nil, 0.5 * one])
    more = lambda y, k: dict(y, random=np.minimum(y["random"] * k, 5))
    out["attacks"] = {
        "every random loss ignores distance": bet(p, v, level),
        "random losses 3 times as many": bet(p, v, more(x, 3)), "random losses 10 times as many": bet(p, v, more(x, 10)),
        "the same, and all ignore distance": bet(p, v, more(level, 10)),
        "9 of 10 random losses repaired": bet(p, v, more(x, 0.1)),
        "early losses 15%": bet(p, v, fix(early=0.15)), "early losses 50%": bet(p, v, fix(early=0.5)),
        "film lasts 4 times the consensus": bet(p, v, x, film=4), "film lasts a tenth of the consensus": bet(p, v, x, film=0.1),
        "film 4 times, random losses 3 times": bet(p, v, more(x, 3), film=4),
        "film hardly cares about distance (A-017 weakest values, 10% steady)": bet(p, weak, x),
        "the same, and random losses 3 times, all ignoring distance": bet(p, weak, more(level, 3)),
        "film as in A-017 (30% steady) and random losses on top": bet(p, v, x, steady=v["steady"]),
        "emitter and bus outlive the film": bet(p, v, x, cost=dict(keep_emitter=True)),
        "film ends with little or much spread (shape 8 / 2)": [bet(p, v, fix(wear_shape=8)), bet(p, v, fix(wear_shape=2))],
        "electronics feel all of the film temperature": bet(p, v, fix(follow=1.0)),
        "dust kills through 1,000 m2": bet(p, v, fix(dust_area=1000.0))}
    out["falling_failure_rate_from_records"] = {k: dict(bet(p, v, dict(level), record=w), lost_in_20_years=round(float(L.weibull_loss(*w, 20)), 3)) for k, w in L.WEIBULL.items()}
    f7, f8, cost = L.lives(p, v, x, 0.70), L.lives(p, v, x, 0.81), L.orbit(p, v, x)[0]
    names = dict(x, film_life=p["film_life"], split_heat=v["split"][1], split_light=v["split"][0], ea_light=v["ea_light"], ea_dark=v["ea_dark"], propellant_usd_kg=p["propellant_usd_kg"], emitter_kg=p["emitter_kg"], film_usd=p["film_usd"])
    rk = lambda a: np.argsort(np.argsort(a))
    top = lambda y: dict(sorted({k: round(float(np.corrcoef(rk(a), rk(y))[0, 1]), 2) for k, a in names.items()}.items(), key=lambda t: -abs(t[1]))[:8])
    out["drivers"] = dict(share_070=top(f7["ignores"]), share_081=top(f8["ignores"]), cost_ratio=top(cost))
    unit = (p["film_kg"] * O.AREA + p["bus_kg"] + p["emitter_kg"] * np.pi / 4 * O.E.EMITTER**2) / 1e3
    out["traffic"] = {f"{r:g} AU": {f"{N:.0e} units": dict(replaced_a_year=q(N / f["life"]), tonnes_a_year=q(N / f["life"] * unit), dead_units_a_year=q(N * f["random"] / f["life"]), early_a_year=q(N * f["early"] / f["life"]), each_second=q(N / f["life"] / O.YEAR))
                                    for N in (1e5, 1e12)} for r, f in ((0.70, f7), (0.81, f8), (1.0, L.lives(p, v, x, 1.0)))}
    old = {r: F.life_ratio(v, O.film(p, 0.70)[1], O.film(p, r)[1], r) * p["film_life"] for r in (0.70, 0.81)}      # A-017: one life with 30% steady
    out["units_built_a_year_against_A017"] = {"0.70 AU": q(old[0.70] / f7["life"]), "0.81 AU": q(old[0.81] / f8["life"])}
    out["unit_tonnes"] = q(unit)
    out["share_of_film_life_reached"] = {f"{r} AU": q(f["life"] / f["film_years"]) for r, f in ((0.70, f7), (0.81, f8))}
    out["dust_hits_that_end_a_unit_a_year"] = {f"{r:g} AU": q(L.rates(x, r, 300.0, 300.0)["dust"] * one) for r in (0.7, 0.81, 1.0)}
    return out


def asks():
    out = {}
    for r, k in ((0.70, 1.0), (0.81, 2.0)):
        for w in (5, 10, 20, 40):
            y = w * k
            out[f"film {w} years at 0.70, seen at {r} AU ({y:g} years)"] = {f"film ends {s:.0%}": dict(a_year=round(a := L.allowed_rate(y, s), 5), FIT=round(a * L.FIT)) for s in (0.5, 0.8, 0.9)}
    out["boxes"] = {f"unit {t:.1%} a year, {c} copies, {b:.0%} common, {y} years": (lambda a: dict(a_year=round(a, 4), FIT=round(a * L.FIT)))(L.spare_rate(t, y, copies=c, common=b))
                    for t in (0.003, 0.01) for y in (20, 40) for c in (1, 2, 3) for b in (0.0, 0.1)}
    out["strings_that_may_fail_a_year_to_lose_10pct_in"] = {f"{y} years": round(-np.log(0.9) / y, 4) for y in (20, 40)}
    return out


def tests_needed():
    """Unit-years without a loss that show a rate below a limit with 90% confidence, and with one or three losses."""
    from math import exp, factorial
    def need(k, limit):
        lo, hi = 0.0, 50.0
        for _ in range(60):
            m = (lo + hi) / 2
            lo, hi = (m, hi) if sum(exp(-m) * m**j / factorial(j) for j in range(k + 1)) > 0.1 else (lo, m)
        return round(lo / limit)
    return {f"below {a:.0%} a year": {f"{k} losses": need(k, a) for k in (0, 1, 3)} for a in (0.01, 0.03, 0.10)}


if __name__ == "__main__":
    t0 = time.time()
    res = dict(records=L.record_rates(), records_weibull_loss={k: {f"{y} years": round(float(L.weibull_loss(*w, y)), 3) for y in (1, 5, 15, 20)} for k, w in L.WEIBULL.items()})
    res.update(study())
    res["stability"] = {}
    for name, n, seed in (("40,000 draws", 40_000, 0), ("other seed", 20_000, 7)):
        p, v, x = L.everything(n, seed)
        res["stability"][name] = dict(bet(p, v, x), at_081=fates(p, v, x, 0.81)["ignores"])
    p, v, x = L.everything()
    fine, coarse = L.lives(p, v, x, 0.81), None
    res["stability"]["twice the time steps, change in life"] = float(np.abs(L.fate(x["early"], fine["rate"], fine["film_years"], x["wear_shape"], steps=800)["life"] / fine["life"] - 1).max())
    res["asks"], res["unit_years_to_test"] = asks(), tests_needed()
    res["inputs"] = {k: dict(low=a[0], mode=a[1], high=a[2], source=a[3]) for k, a in L.INPUT.items()}
    res["seconds"] = round(time.time() - t0)
    OUT.write_text(json.dumps(res, indent=1))
    print(res["seconds"], "s")
