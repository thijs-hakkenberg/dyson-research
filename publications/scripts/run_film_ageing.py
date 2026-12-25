"""A-017: film wear against distance; writes publications/data/film-ageing/results.json (about 1 minute, one core)"""
import json
import time
from pathlib import Path
import numpy as np
import film_ageing_model as F
import swarm_buildup_model as B
import swarm_orbit_model as O

OUT = Path(__file__).parent.parent / "data" / "film-ageing" / "results.json"
q = lambda v: [float("%.3g" % x) for x in np.percentile(v, [10, 50, 90])]


def say(p, ratio, r=F.FAR, **kw):
    c, b = F.cost(p, r, ratio, **kw)
    return dict(life=q(np.broadcast_to(ratio, c.shape)), usd_per_mwh=q(c), cheaper=float((c < 1).mean()), cheaper_by_5pct=float((c < 0.95).mean()), built_a_year=q(b))


def crossing(f, lo, hi):
    up = f(lo) > 0
    if (f(hi) > 0) == up:
        return None
    for _ in range(18):
        m = (lo + hi) / 2
        lo, hi = (m, hi) if (f(m) > 0) == up else (lo, m)
    return round((lo + hi) / 2, 3)


def study(n=20_000, seed=1):
    out, p, v = {}, O.draw(n, seed), F.evidence(n, seed + 16)
    T = {r: O.film(p, r)[1] for r in O.RADII + (1.0,)}
    out["film_K"] = {f"{r:g}": q(T[r]) for r in F.RADII}
    out["environment"] = {f"{y} years, {r:g} AU": dict({k: float("%.3g" % x) for k, x in F.dose(r, y).items()},
        protons_above_1MeV_per_cm2=[float("%.3g" % (F.fluence(y, z)[0] / r**2)) for z in (0, 1.2816)], protons_above_10MeV_per_cm2=[float("%.3g" % (F.fluence(y, z)[3] / r**2)) for z in (0, 1.2816)],
        protons_above_50keV_per_cm2_extrapolated=float("%.3g" % (F.fluence(y)[0] / r**2 * 0.05**-0.9)),
        proton_dose_Mrad={f"{d} um deep": [float("%.3g" % F.protons(r, y, d, z, thick_um=30)) for z in (0, 1.2816)] for d in (0.1, 1, 5, 15)},
        dose_5um_if_power_is=[float("%.3g" % F.protons(r, y, 5, power=a, thick_um=30)) for a in (0.7, 1.4, 2.7)],
        heat_cycles_if_4_a_year=4 * y) for y in (10, 25) for r in F.RADII}
    out["cigs_heal_days"] = {f"{t} K": float("%.2g" % F.heal_days(t)) for t in (345, 375, 392)}
    far = F.rates(v, T[F.REF], T[F.FAR], F.FAR)
    out["each_way_alone_081"] = {k: dict(say(p, 1 / x), power_of_distance=q(np.log(x) / np.log(F.REF / F.FAR))) for k, x in far.items()}
    L = {r: F.life_ratio(v, T[F.REF], T[r], r) for r in O.RADII}
    base = L[F.FAR]
    out["base"] = {f"{r:g}": say(p, L[r], r) for r in (0.65, 0.75, 0.81, 0.85, 0.90)}
    out["power_of_distance_081"] = q(np.log(base) / np.log(F.FAR / F.REF))
    c = np.array([O.compare(p, r, life=L[r])["usd_per_mwh"] for r in O.RADII])
    out["how_often_best"] = {f"{r:g}": float((c.argmin(0) == i).mean()) for i, r in enumerate(O.RADII)}
    ratio = lambda s, **k: F.life_ratio(v, T[F.REF], T[F.FAR], F.FAR, steady=s, **k)
    med = lambda x, **k: float(np.median(F.cost(p, F.FAR, x, **k)[0])) - 1
    out["steady_share"] = {f"{s:.0%}": say(p, ratio(s)) for s in (0, 0.2, 0.4, 0.6, 0.8, 0.9, 1.0)}
    out["tie"] = dict(steady_share=crossing(lambda s: med(ratio(s)), 0, 1), steady_share_for_5pct=crossing(lambda s: med(ratio(s)) + 0.05, 0, 1), life_ratio=crossing(med, 0.9, 1.6),
                      film_life_factor=crossing(lambda x: float(np.median(F.cost(dict(p, film_life=p["film_life"] * x), F.FAR, base)[0])) - 1, 1, 12))
    near = O.compare(p, 0.65, life=L[0.65])
    direct = O.compare(p, F.FAR, life=base)
    x, b = direct["usd_per_mwh"] / near["usd_per_mwh"], direct["built_a_year"] / near["built_a_year"]
    out["081_against_065"] = dict(usd_per_mwh=q(x), cheaper=float((x < 1).mean()), cheaper_by_5pct=float((x < 0.95).mean()), built_a_year=q(b))
    x = O.compare(p, F.FAR, life=1.0)["usd_per_mwh"] / O.compare(p, 0.65, life=1.0)["usd_per_mwh"]
    out["081_against_065_same_life"] = dict(usd_per_mwh=q(x), cheaper=float((x < 1).mean()))
    out["tie_power_of_distance"] = {"0.81 with 0.70": round(F.tie_power(p), 2), "0.81 with 0.65": round(F.tie_power(p, base=0.65), 2)}
    out["design_rule_of_A037"] = float(((lambda c, b: (c < 0.95) & (b <= 1))(*F.cost(p, F.FAR, base))).mean())
    out["tested_film_years_to_20pct_loss"] = {k: {f"{r} AU, {w}": round(F.tested_years(*x, r, m), 2) for r in (F.REF, F.FAR) for w, m in (("even", 1.0), ("square root", 0.5))} for k, x in F.TESTED.items()}
    a, old1, old2 = F.cost_fading(p, F.FAR, base)
    out["fading"] = dict(usd_per_mwh=q(a), cheaper=float((a < 1).mean()), cheaper_by_5pct=float((a < 0.95).mean()), replaced_after_years_070=q(old1), replaced_after_years_081=q(old2))
    n1 = np.ones(n)
    weak = dict(v, p=0.5 * n1, ea_light=0 * n1, proton=0.7 * n1)
    half = [0.5 * n1, 0 * n1, 0.5 * n1]
    z = lambda x: dict(p, film_life=p["film_life"] * x)
    out["cases"] = {
        "heat plays no part (light and protons only)": say(p, F.life_ratio(dict(v, ea_light=0 * n1), T[.7], T[.81], .81, split=half)),
        "weakest link: p 0.5, no heat, protons r^-0.7, 30% steady": say(p, F.life_ratio(weak, T[.7], T[.81], .81, steady=0.3, split=half)),
        "covered CIGS: light blocked, protons heal, heat alone": say(p, F.life_ratio(v, T[.7], T[.81], .81, split=[0 * n1, n1, 0 * n1])),
        "perovskite: light with heat only": say(p, F.life_ratio(v, T[.7], T[.81], .81, split=[n1, 0 * n1, 0 * n1])),
        "film lasts 4 times the consensus": say(z(4), base), "film lasts a tenth of the consensus": say(z(0.1), base),
        "consensus life holds at 0.81, not at 0.70": say(dict(p, film_life=p["film_life"] / base), base),
        "nothing lasts beyond 25 years": say(p, base, longest=25.0), "emitter and bus outlive the film": say(p, base, keep_emitter=True)}
    out["cost_from_real_lives"] = {f"other causes end it after {o} years": {f"film wears out in {w} years at 0.70": {f"ratio {k}": round(float(np.median(F.cost_of_lives(p, w, k, o))), 3) for k in (1.0, 1.11, 1.34, 1.6, 2.5)}
                                   for w in (5, 10, 20, 50, 100)} for o in (25, 50, 200)}
    cost = F.cost(p, F.FAR, base)[0]
    names = dict({k: v[k] for k in ("p", "ea_light", "ea_dark", "proton", "steady")}, share_light=v["split"][0], share_heat=v["split"][1], share_protons=v["split"][2], **{k: p[k] for k in ("film_life", "film_usd", "emitter_kg", "propellant_usd_kg", "front")})
    rank = lambda x: np.argsort(np.argsort(x))
    out["drivers"] = dict(sorted({k: round(float(np.corrcoef(rank(x), rank(cost))[0, 1]), 2) for k, x in names.items()}.items(), key=lambda t: -abs(t[1])))
    return out


def test():
    out = {}
    show = lambda se: dict(error=round(se, 3), power={f"life ratio {x}": round(F.power(se, x), 2) for x in (1.2, 1.34, 1.6, 2.5)})
    for spread, what in ((0.15, "even samples, 0.15"), (0.4, "0.4, assumed for cells"), (0.87, "0.87, as in Zimmermann")):
        for runs in (1, 2, 3):
            for n in (4, 8, 16):
                out[f"{what}; {runs} runs, {n} a cell"] = show(F.error_of_test(spread=spread, runs=runs, n=n)[0])
    out["no meshes: each light level its own run; 0.4, 2 runs, 8 a cell"] = show(F.error_of_test(spread=0.4, mesh=False)[0])
    out["half a year; 0.4, 2 runs, 8 a cell"] = show(F.error_of_test(spread=0.4, hours=F.YEAR_H / 2)[0])
    out["film of 50 years; 0.4, 2 runs, 8 a cell"] = show(F.error_of_test(spread=0.4, life_years=50)[0])
    out["no level at 5 Suns; 0.4, 2 runs, 8 a cell"] = show(F.error_of_test(spread=0.4, suns=(1.5, 2.4))[0])
    out["side by side copy of the two orbits, 1 year, 0.4, 36 each"] = show(F.error_of_pair(36, spread=0.4))
    se, cov = F.error_of_test(spread=0.4)
    out["chosen_errors"] = dict(p=round(float(cov[1, 1] ** 0.5), 3), ea_eV=round(float(cov[2, 2] ** 0.5), 3))
    out["drawn_tests"] = dict(zip(("mean", "spread", "true"), np.round(F.simulate_test(), 3).tolist()), formula=round(se, 3))
    out["loss_pct_after_1_year"] = {f"film of {y} years, {s} Suns, {t} K": round(float(F.loss(s, t, F.YEAR_H, y)), 2) for y in (20, 50) for s in (1.5, 2.4, 5) for t in (345, 375, 395)}
    out["share_of_20_year_light_dose_at_070_after_1_year_at_5_suns"] = round(5 / 20 * F.REF**2, 3)
    out["zimmermann_600h_spread"] = round(float(np.log([2.6, 5.0, 1.8, 19.0, 9.0, 8.1]).std(ddof=1)), 2)
    return out


if __name__ == "__main__":
    t0 = time.time()
    res = study()
    res["stability"] = {}
    for name, n, seed in (("40,000 draws", 40_000, 1), ("seed 2", 20_000, 2)):
        p, v = O.draw(n, seed), F.evidence(n, seed + 30)
        res["stability"][name] = say(p, F.life_ratio(v, O.film(p, F.REF)[1], O.film(p, F.FAR)[1], F.FAR))
    res["test"] = test()
    b = B.draw(np.random.default_rng(3), 20_000)
    need = B.steady_replacement(b, 1e12 / B.UNIT_W / b["eff"])
    v = F.evidence(20_000, 17); p = O.draw(); more = F.cost(p, F.FAR, F.life_ratio(v, O.film(p, F.REF)[1], O.film(p, F.FAR)[1], F.FAR))[1]
    res["factories_to_replace_worn_units_at_1TW"] = {"0.70 AU": q(need), "0.81 AU": q(need * more), "0.81 AU, same life as 0.70": q(need * F.cost(p, F.FAR, 1.0)[1])}
    res["inputs"] = {k: (x if isinstance(x, str) else dict(low=x[0], mode=x[1], high=x[2], source=x[3])) for k, x in F.INPUT.items()}
    res["seconds"] = round(time.time() - t0)
    OUT.write_text(json.dumps(res, indent=1))
    print(res["seconds"], "s")
