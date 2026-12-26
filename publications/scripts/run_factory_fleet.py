"""Runs the factory fleet study (A-015) and writes publications/data/factory-fleet/results.json. One core, under a minute."""
import json
import time
from pathlib import Path

import numpy as np

import factory_fleet_model as F
import swarm_buildup_model as B

OUT = Path(__file__).parent.parent / "data" / "factory-fleet" / "results.json"
FLEETS = {True: (640, 1280, 2560, 5120, 10240, 20480), False: (40, 80, 160, 320, 640, 1280)}
CASE = {True: "A sends power away", False: "B load on board"}


def show(p, r, beam):
    out = dict(launches_a_year_at_peak=F.pct(r["peak"]), full_fleet_year=F.pct(r["full"], 1))
    for g in F.GOALS:
        ok = np.isfinite(r["hit"][g])
        at = r["imported_at"][g][ok]
        q = {k: v[ok] for k, v in p.items()}
        out[f"{g}GW"] = dict(year=F.pct(r["hit"][g], 1), never=round(float(1 - ok.mean()), 3),
                             last_limit={k: round(float((r["limit"][g] == i).mean()), 2) for i, k in enumerate(("collectors", "stations", "relays"))},
                             imported_kt_when_reached=F.pct(at / 1e3) if ok.any() else None,
                             import_cost_usd_b=F.pct(F.import_cost(q, at) / 1e9) if ok.any() else None)
    return out


def wear(p, beam, made="rock_new"):
    u = F.units_for(p, 1000, beam)
    n, film = F.need_for_wear(p, u, beam)
    unit, fac = F.imports(p, beam, made)
    year = u / p["life"] * unit + n * (p["fail"] + 1 / p["fac_life"] + p["spares"]) * fac
    return dict(collectors=F.pct(u), collectors_worn_a_year=F.pct(u / p["life"]), factories=F.pct(n), factories_without_own_upkeep=F.pct(film),
                import_t_per_collector=F.pct(unit), imports_kt_a_year=F.pct(year / 1e3), launches_a_year=F.pct(year * F.LEO / 100),
                import_cost_usd_b_a_year=F.pct(F.import_cost(p, year) / 1e9), factories_share_of_imports=F.pct(1 - u / p["life"] * unit / year))


def per_mwh(p, beam):
    """$ per MWh for the imported parts of worn collectors and factories alone, once 1 TW stands."""
    n = F.need_for_wear(p, F.units_for(p, 1000, beam), beam)[0]
    unit, fac = F.imports(p, beam)
    t = F.units_for(p, 1000, beam) / p["life"] * unit + n * (p["fail"] + 1 / p["fac_life"] + p["spares"]) * fac
    return F.import_cost(p, t) / (1e6 * F.YEAR_H)


def drivers(p, y, names):
    rank = lambda x: np.argsort(np.argsort(x))
    d = {k: round(float(np.corrcoef(rank(p[k]), rank(y))[0, 1]), 2) for k in names if np.ptp(p[k]) > 0}
    return dict(sorted(d.items(), key=lambda t: -abs(t[1]))[:8])


def study(n=6000):
    p = F.draw(n)
    res = dict(draws=n)
    s = F.PV_SITE
    site = [s["ingot"][i] + s["wafer"] + s["cell"] + s["panel"] + s["facilities"] for i in (0, 1)]
    res["ground"] = dict(pv_site_t=site, m2_per_t=[s["modules_m2"] / x for x in site], m2_per_t_with_building_steel=s["modules_m2"] / (site[1] + s["steel"]),
                         cells_only_m2_per_t=s["cells_m2"] / s["cell"], silicon_kg_per_kg=[s["ingot_t"] / x for x in site],
                         node_film_m2_a_day=F.pct(F.film_rate(p)), consensus_film_m2_a_day=B.RANGES["film"],
                         consensus_m2_per_t_a_year=[v * 365 / F.NODE for v in B.RANGES["film"]])
    r_eff = p["r"] * p["uptime"]
    res["output_per_kg_of_factory_a_year"] = dict(
        machinery_running_all_the_time=F.pct(p["r"]), machinery_at_real_uptime=F.pct(r_eff), second_method_by_stages=F.pct(F.stages()),
        film_only=F.pct(F.film_rate(p) * 365 * p["uptime"] * (p["t_load"] / F.AREA) / F.NODE),
        collectors_with_sheet=F.pct(F.per_factory(p) * p["t_beam"] / F.NODE), collectors_without_sheet=F.pct(F.per_factory(p, False) * p["t_load"] / F.NODE),
        claimed={"Claude 4.5, 10 t a day from 2,400 t": 3650 / 2400, "Claude 4.6, 5,000 t a year from 2,500 t": 2.0, "GPT, 40 t a day, taken over 2,400 t": 14600 / 2400,
                 "GPT, 40 t a day, over its own 300-600 t": [14600 / 600, 14600 / 300], "NASA 1982, assumed": 1.0, "Metzger 2013, first set": 0.5 * F.YEAR_H * 0.7 / 7700, "General Dynamics 1979": 1 / 0.45})
    T = F.build_time(p) * 12
    res["copy_time_months"] = {"whole factory at work on it": F.pct(T), "90%, as in the build-up model": F.pct(T / 0.9), "30%, as the consensus recommends": F.pct(T / 0.3),
                               "modules that work at once, 90%: doubling": F.pct(np.log(2) * T / 0.9), "share under 24 months at 90%": round(float((T / 0.9 < 24).mean()), 2), "share under 24 at 30%": round(float((T / 0.3 < 24).mean()), 2),
                               "by stages (second method), 90%": F.pct(12 * p["closure"] / F.stages(n=n) / 0.9),
                               "if machinery came out as slowly as collectors, 90%": F.pct(12 * p["closure"] / (F.per_factory(p) * p["t_beam"] / F.NODE) / 0.9)}
    for s in (0.9, 0.3):
        for whole, f in ((True, np.log(2)), (False, 1.0)):
            net = f * np.maximum(s - p["spares"] * T / 12, 0) / (T / 12) - p["fail"] - 1 / p["fac_life"]
            res["copy_time_months"][f"net of failures and spares, {'whole copies' if whole else 'modules'}, {s:.0%}"] = dict(
                doubling=F.pct(np.where(net > 0, 12 * np.log(2) / np.maximum(net, 1e-9), np.inf)), never=round(float((net <= 0).mean()), 3))
    for x in (12, 18, 24, 36):
        res.setdefault("r_needed_running_all_the_time", {})[f"{x} months at 90%"] = F.pct(p["closure"] / p["uptime"] / 0.9 / (x / 12))
        res["r_needed_running_all_the_time"][f"{x} months at 30%"] = F.pct(p["closure"] / p["uptime"] / 0.3 / (x / 12))
    res["work_t_years_per_collector"] = {k: F.pct(v) for k, v in F.work(p).items()}
    res["collectors_a_year_per_factory"] = {CASE[b]: F.pct(F.per_factory(p, b)) for b in (True, False)}
    res["sheet_multiplies_factory_time_by"] = F.pct(F.per_factory(p, False) / F.per_factory(p))
    res["wear_at_1TW"] = {CASE[b]: wear(p, b) for b in (True, False)}
    res["wear_at_1TW"]["A, collector as designed now"] = wear(p, True, "moon_now")
    res["wear_at_1TW"]["B, collector as designed now"] = wear(p, False, "moon_now")
    res["import_cost_usd_per_mwh"] = {"A": F.pct(per_mwh(p, True)), "B": F.pct(per_mwh(p, False)), "A, link 20%": F.pct(per_mwh(dict(p, eff=np.full(n, 0.206)), True))}
    ok = F.overhead(p) < 0.9
    res["import_cost_usd_per_mwh"]["A, draws in which factories hold themselves"] = F.pct(per_mwh(p, True)[ok])
    best = dict(p, r=np.full(n, 3.0), line=np.full(n, 2500.0), fail=np.full(n, 0.01), closure=np.full(n, 0.98))
    res["everything_for_the_copy_route"] = dict(wear=wear(best, True), old_bet_2560=show(best, F.run(best, 2560), True), usd_per_mwh=F.pct(per_mwh(best, True)))
    res["film_km2_a_year"] = {**{CASE[b] + ", hold 1 TW": F.pct(F.units_for(p, 1000, b) / p["life"] * F.AREA / 1e6) for b in (True, False)},
                              "Phase 1, 900 collectors in 9.5 years": 900 / 9.5 * F.AREA / 1e6, "one ground site of 5 GW a year": F.PV_SITE["modules_m2"] / 1e6}
    res["launch_cap_A"] = {f"{L} launches a year": {str(N): show(p, F.run(p, N, cap=L), True) for N in (320, 640, 1280, 2560)} for L in (300, 1000, 3000)}
    res["fleets"] = {CASE[b]: {str(N): show(p, F.run(p, N, b), b) for N in FLEETS[b]} for b in (True, False)}
    a = F.need_for_wear(p, F.units_for(p, 1000))[0]
    names = list(F.INPUT) + ["life", "eff", "uptime", "fail"]
    res["drivers_of_factories_for_wear"] = drivers(p, a, names)
    res["drivers_of_copy_time"] = drivers(p, F.build_time(p), names)
    return p, res


def attacks(n=3000):
    base = F.draw(n)
    m = {k: v[1] for k, v in F.INPUT.items()}
    cases = {
        "base": ({}, {}), "machinery 0.3 kg per kg": (dict(r=0.3), {}), "machinery 1": (dict(r=1), {}), "machinery 3": (dict(r=3), {}),
        "30% of time on copies": ({}, dict(share=0.3)), "modules work at once": ({}, dict(whole=False)),
        "film line as light as cells need (2,500 m2 per t)": (dict(line=2500), {}), "film line 700 m2 per t": (dict(line=700), {}),
        "laser sheet three times the work": ("sheet", {}), "link 20%": (dict(eff=0.206), {}), "factories fail 1% a year": (dict(fail=0.01), {}),
        "collectors live half as long": ("half", {}), "collectors live twice as long": ("double", {}),
        "1,000 launches a year": ({}, dict(cap=1000)), "3,000 launches a year": ({}, dict(cap=3000)), "10,000 launches a year": ({}, dict(cap=10000)),
        "1,000 launches, collector as designed now": ({}, dict(cap=1000, made="moon_now")),
        "100 launches a year": ({}, dict(cap=100))}
    out = {}
    for name, (fix, kw) in cases.items():
        p = dict(base)
        if fix == "sheet":
            p.update(coat=p["coat"] * 3, chip_mm2=p["chip_mm2"] * 3, parts=p["parts"] * 3)
        elif fix in ("half", "double"):
            p["life"] = p["life"] * (0.5 if fix == "half" else 2)
        else:
            p.update({k: np.full(n, float(v)) for k, v in fix.items()})
        out[name] = {}
        for b, N in ((True, 5120), (False, 320)):
            r = F.run(p, N, b, **kw)
            out[name][f"{CASE[b]}, {N}"] = dict(factories_for_wear_at_1TW=F.pct(F.need_for_wear(p, F.units_for(p, 1000, b), b)[0]),
                                               **{f"{g}GW": dict(year=F.pct(r["hit"][g], 1), never=round(float(np.isinf(r["hit"][g]).mean()), 3)) for g in F.GOALS})
    return out


def closure_limits(p):
    """Local share that a collector or a factory needs so that imports fit under a number of launches a year (100 t to low orbit)."""
    out = {}
    T = F.build_time(p)
    for L in (100, 1000, 3000, 10000):
        t = L * 100 / F.LEO
        d = out[f"{L} launches a year"] = {}
        for b in (True, False):
            u = F.units_for(p, 1000, b) / p["life"] * p["t_beam" if b else "t_load"]
            d[f"collector, {CASE[b]}, hold 1 TW"] = F.pct(np.maximum(1 - t / u, 0))
            d[f"GW held as redesigned (55 or 73% local), {CASE[b]}"] = F.pct(1000 * t / (F.units_for(p, 1000, b) / p["life"] * F.imports(p, b)[0]))
        for N in (320, 1280, 5120):
            d[f"factory, last doubling to {N}"] = F.pct(np.maximum(1 - t / (N / 2 * np.log(2) * 0.9 / T * F.NODE), 0))
    # load carried on board, left out of case B
    out["load_on_board_kt_a_year_at_1TW"] = {f"{k} kg per kW, renewed with the collector": F.pct(1e9 * k / 1e6 / p["life"]) for k in (1, 5, 20)}
    return out


def errors():
    out = {}
    for eps in (0.01, 0.02, 0.05):
        s = F.quality(eps)
        d = out[f"{eps:.0%} lost per copy"] = dict(uncorrected={g: round(float(s[g]), 2) for g in (9, 25, 38)},
            time_for_all_copies_over_perfect={g: round(float(np.mean(1 / s[:g])), 2) for g in (9, 25, 38)},
            find_and_repair_to_hold_95pct=round(F.inspection_needed(eps), 2), to_hold_99pct=round(F.inspection_needed(eps, 0.01), 2))
        grid = np.linspace(0, 1, 201)
        d["same, when the gauges are copied too"] = next((round(float(f), 2) for f in grid if F.quality(eps, f, 400, True)[-1] >= 0.95), None)
        d["with 30% found: gauges from a master"] = {g: round(float(F.quality(eps, 0.3)[g]), 2) for g in (9, 25, 38)}
        d["with 30% found: gauges copied"] = {g: round(float(F.quality(eps, 0.3, checker_drifts=True)[g]), 2) for g in (9, 25, 38)}
    # faults that inspection does not look for: share h of the loss stays hidden
    out["hidden share of faults, 2% lost, 90% of the visible found"] = {f"{h:.0%} hidden": {g: round(float(F.quality(0.02 * h)[g] * F.quality(0.02 * (1 - h), 0.9)[g]), 2) for g in (9, 25, 38)} for h in (0.05, 0.2, 0.5)}
    p = F.draw(3000)
    fleet = out["fleet with every copy as good as generation"] = {}
    for eps in (0.0, 0.02, 0.05):                             # whole fleet at the quality of its last generation: pessimistic
        q = float(F.quality(eps)[10])
        x = dict(p, r=p["r"] * q, line=p["line"] * q, place=p["place"] * q, wafer_line=p["wafer_line"] * q)
        r = F.run(x, 5120)
        fleet[f"{eps:.0%} lost per copy, 10 generations"] = {f"{g}GW": dict(year=F.pct(r["hit"][g], 1), never=round(float(np.isinf(r["hit"][g]).mean()), 3)) for g in F.GOALS}
    return out


if __name__ == "__main__":
    t0 = time.time()
    p, res = study()
    res["attacks"], res["closure"], res["errors"] = attacks(), closure_limits(p), errors()
    res["stability"] = {}
    for name, n, seed, dt in (("12,000 draws", 12_000, 3, 0.25), ("seed 11", 6000, 11, 0.25), ("half the step", 3000, 3, 0.125)):
        q = F.draw(n, seed)
        res["stability"][name] = {f"{CASE[b]}, {N}": {f"{g}GW": dict(year=F.pct(r["hit"][g], 1), never=round(float(np.isinf(r["hit"][g]).mean()), 3)) for g in F.GOALS}
                                  for b, N in ((True, 5120), (False, 320)) for r in [F.run(q, N, b, dt=dt)]}
        res["stability"][name]["factories_for_wear"] = F.pct(F.need_for_wear(q, F.units_for(q, 1000))[0])
    res["inputs"] = {k: dict(low=v[0], mode=v[1], high=v[2], source=v[3]) for k, v in F.INPUT.items()}
    OUT.write_text(json.dumps(res, indent=1, default=float) + "\n")
    print(round(time.time() - t0), "s", OUT)
