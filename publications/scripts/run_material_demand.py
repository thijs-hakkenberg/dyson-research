"""Runs the material demand study (A-013) and writes publications/data/material-demand/results.json. About 15 s on one core."""
import json
import time
from pathlib import Path

import numpy as np
from scipy.stats import spearmanr

import material_demand_model as M

OUT = Path(__file__).parent.parent / "data" / "material-demand" / "results.json"
N = 10_000
P1_END, RAMP = 30.5, 10.0           # programme year (node-launch-evidence, start in year 6); years to full pace in Phase 2, assumed
TO_LOW = 1.25 * 1.15                # t in low orbit per t at work: electric climb (0.17-0.25 kg per kg, NASA 2024 and DOE 1978) and trip to 0.81 AU (A-037)
SIZES = {
    "A laser, 1 TW": ("A", 1.0, True), "A laser, 100,000 collectors": ("A", 0.135, True),
    "B arrays, 1 TW": ("B", 1.0, True), "B arrays, 100 GW": ("B", 0.1, True),
    "C 1,000": ("C", 1e3, True), "C 3,000": ("C", 3e3, True), "C 10,000": ("C", 1e4, True), "C 30,000": ("C", 3e4, True), "C 100,000": ("C", 1e5, True), "C 740,000": ("C", 7.4e5, True),
    "C 100,000, no laser sheet": ("C", 1e5, False),
}


def q(x):
    v = np.percentile(x, [10, 50, 90], method="nearest")
    return [None if not np.isfinite(i) else float(f"{i:.4g}") for i in v]


def stock_be(p, how="driver"):
    e = M.earth_stock(p)
    return M.break_even(p, lambda t: M.lunar_stock(p, t, how), e)


def finished_be(p, share):
    e = M.earth_finished(p)
    return M.break_even(p, lambda t: M.space_finished(p, t, share), e)


def cases(p, be):
    out = {}
    for name, (c, size, beam) in SIZES.items():
        d = M.demand(c, p, size, beam)
        now, new = (M.closure(d["p2"], p[k]) for k in ("moon_now", "moon_new"))
        tot, first = d["p2_year"].sum(0), d["p2_first"].sum(0) * new * p["extra_mass"]
        moon = tot * new * p["extra_mass"]
        # programme year in which the yearly lunar-suitable mass passes the break-even: during the ramp, or once replacements start
        year = P1_END + np.where(first >= be, RAMP * be / np.maximum(first, 1e-9), np.where(moon >= be, p["life"], np.inf))
        out[name] = dict(phase1_t=q(d["p1"].sum(0)), phase1_t_year=q(d["p1_year"].sum(0)), phase2_t=q(d["p2"].sum(0)), phase2_t_year=q(tot),
                         by_class_phase2_kt={k: q(d["p2"][i] / 1e3) for i, k in enumerate(M.CLASSES)}, by_class_phase1_t={k: q(d["p1"][i]) for i, k in enumerate(M.CLASSES)},
                         by_class_phase2_kt_year={k: q(d["p2_year"][i] / 1e3) for i, k in enumerate(M.CLASSES)},
                         launches_a_year=q(tot * TO_LOW / 100), moon_share_now=q(now), moon_share_redesigned=q(new), rock_share_redesigned=q(M.closure(d["p2"], p["rock_new"])),
                         moon_t_year=q(moon), drivers=q(np.ceil(moon / p["cap"])), factories_in_space_t=q(p["factory"] * moon), moon_pays=float((moon >= be).mean()), first_year_it_pays=q(year))
    return out


def pays_by_price(p_of, sizes=("A laser, 1 TW", "B arrays, 1 TW", "B arrays, 100 GW", "C 10,000", "C 30,000", "C 100,000")):
    """Share of draws in which lunar stock is cheaper at the yearly pace of each case, by launch price, with a ten-year ramp."""
    out = {}
    for L in (100, 200, 400, 1000, 1600):
        z = p_of(L)
        out[f"${L}"] = {}
        for name in sizes:
            c, size, beam = SIZES[name]
            d = M.demand(c, z, size, beam)
            moon = d["p2_year"].sum(0) * M.closure(d["p2"], z["moon_new"]) * z["extra_mass"]
            out[f"${L}"][name] = dict(steady=float((M.lunar_stock(z, moon) < M.earth_stock(z)).mean()), ramp=float((M.campaign(z, moon) < 1).mean()))
    return out


def main():
    t0 = time.time()
    p = M.draw(N, 1)
    res = {"draws": N, "unit_t": q(M.unit(p).sum(0)), "unit_without_laser_sheet_t": q(M.unit(p, False).sum(0))}
    be = stock_be(p)
    res["cases"] = cases(p, be)
    m = M.unit(p)
    res["closure_collector"] = {k: q(M.closure(m, p[k])) for k in ("moon_now", "moon_new", "rock_new")}
    res["closure_film_only"] = {k: q(M.closure(p["is_film"], p[k])) for k in ("moon_now", "moon_new", "rock_new")}
    res["closure_laser_sheet_only"] = {k: q(M.closure(p["is_emitter"], p[k])) for k in ("moon_now", "moon_new", "rock_new")}
    res["raw_t_per_t_polyimide"] = {"lunar soil": M.soil_for(M.POLYIMIDE, M.SOIL), "carbon-rich asteroid": M.soil_for(M.POLYIMIDE, M.CI)}
    # cost
    res["earth_stock_usd_kg"], res["earth_finished_usd_kg"] = q(M.earth_stock(p)), q(M.earth_finished(p))
    share = res["closure_collector"]["moon_new"][1]
    res["share_used_for_finished"] = share
    res["cost_by_tonnage"] = {f"{int(t)}": dict(driver=q(M.lunar_stock(p, t)), rocket=q(M.lunar_stock(p, t, "rocket")), finished=q(M.space_finished(p, t, share)),
        driver_beats_earth=float((M.lunar_stock(p, t) < M.earth_stock(p)).mean()), rocket_beats_earth=float((M.lunar_stock(p, t, "rocket") < M.earth_stock(p)).mean()),
        rocket_beats_driver=float((M.lunar_stock(p, t, "rocket") < M.lunar_stock(p, t)).mean()),
        finished_beats_earth=float((M.space_finished(p, t, share) < M.earth_finished(p)).mean())) for t in (1000, 3000, 10_000, 17_500, 50_000, 200_000, 1_000_000)}
    res["break_even_t_year"] = {"all launch prices": dict(stock=q(be), stock_never_below_1Mt=float((be > 1e6).mean()), finished=q(finished_be(p, share)))}
    for L in (100, 200, 400, 700, 1000, 1600, 2700):
        z = M.draw(N, 1, launch=L)
        b, r, f = stock_be(z), stock_be(z, "rocket"), finished_be(z, share)
        res["break_even_t_year"][f"${L}"] = dict(earth_stock=q(M.earth_stock(z)), stock=q(b), rocket=q(r), finished=q(f), pays_at={f"{t}": float((b <= t).mean()) for t in (3000, 17_500, 50_000, 100_000, 200_000, 1_000_000)},
                                                 finished_pays_at={f"{t}": float((f <= t).mean()) for t in (3000, 17_500, 50_000, 200_000, 1_000_000)})
    # what a buyer pays in 2026
    today = M.draw(N, 1, launch=1600.0, hw=1500.0)
    res["today_prices"] = dict(stock=q(stock_be(today)), finished=q(finished_be(today, share)))
    # Phase 1: every launch price, plant used for 9.5 years only
    res["phase1"] = {}
    for L in (400, 1000, 1600, 2700):
        z = M.draw(N, 1, launch=L)
        z["plant_life"] = z["p1_rest"]
        d = M.demand("C", z, 0)
        moon = d["p1_year"].sum(0) * M.closure(d["p1_year"], z["moon_new"]) * z["extra_mass"]
        blankets = 225e3 / (z["p1_first"] + z["p1_rest"]) * M.closure(z["is_film"], z["moon_new"]) * z["extra_mass"]
        res["phase1"][f"${L}"] = dict(moon_t_year=q(moon), cost_over_earth=q(M.lunar_stock(z, moon) / M.earth_stock(z)), pays=float((M.lunar_stock(z, moon) < M.earth_stock(z)).mean()),
                                      launch_bill_B=float(1000 * 31 * 1.44 * L * 1e3 / 1e9), with_225kt_of_blankets=dict(moon_t_year=q(blankets), pays=float((M.lunar_stock(z, blankets) < M.earth_stock(z)).mean())))
    # asteroid iron, launch price to the network = low orbit x 1.6
    res["asteroid"] = {f"${L}": {f"{a}-{b}": {k: round(v) for k, v in M.asteroid((a, b), L * 1.6).items()} for a, b in ((1000, 1300), (4500, 5500), (18_000, 22_000), (45_000, 55_000))} for L in (100, 400, 1000, 1600)}
    # attacks, all at $400 per kg
    base = dict(launch=400.0)
    tries = {
        "base, $400": {}, "learning 0.75": dict(learn=0.75), "learning 0.90": dict(learn=0.90), "plant 0.10 t per yearly t": dict(plant=0.10), "plant 0.80": dict(plant=0.80),
        "equipment $23,000 per kg": dict(fab=23e3), "equipment $61,000": dict(fab=61e3), "landing 6 x": dict(land=6.0), "landing 16 x": dict(land=16.0), "no spares above 3%": dict(upkeep=0.03), "spares 15%": dict(upkeep=0.15),
        "driver 300 t": dict(driver_t=300.0), "driver 2,000 t": dict(driver_t=2000.0), "catcher $15B": dict(catcher=15e9), "plant lasts 25 years": dict(plant_life=25.0), "high orbit at 2.5 x": dict(to_high=2.5), "high orbit at 1.2 x": dict(to_high=1.2),
        "development free": dict(dev=1.0),
        "all in the Moon's favour at once (P20-like)": dict(plant=0.15, fab=30e3, learn=0.78, land=8.0, upkeep=0.04, dev=70e3, to_high=1.9),
    }
    res["attacks_stock_$400"] = {k: dict(break_even=q(stock_be(z)), pays_at_50kt=float((M.lunar_stock(z, 5e4) < M.earth_stock(z)).mean())) for k, z in ((k, M.draw(N, 1, **{**base, **v})) for k, v in tries.items())}
    z = M.draw(N, 1, **base)
    res["attacks_stock_$400"].update({f"money at {int(r * 100)}%": dict(break_even=q(M.break_even(z, lambda t: M.lunar_stock(z, t, rate=r), M.earth_stock(z)))) for r in (0.0, 0.02, 0.08)})
    raw = M.draw(N, 1, launch=400.0, plant=0.02)
    res["raw_soil_$400"] = q(stock_be(raw))
    res["rocket_with_lunar_hydrogen_$400"] = q(stock_be(M.draw(N, 1, launch=400.0, h2=0.02), "rocket"))
    fin = {"base": {}, "factory 0.45 t per yearly t": dict(factory=0.45), "Earth hardware $1,500 per kg": dict(hw=1500.0), "both": dict(factory=0.45, hw=1500.0), "both, imported part at the average price": dict(factory=0.45, hw=1500.0, import_usd=1.0)}
    res["attacks_finished_$400"] = {k: dict(break_even=q(finished_be(z, share)), pays_at_200kt=float((M.space_finished(z, 2e5, share) < M.earth_finished(z)).mean())) for k, z in ((k, M.draw(N, 1, launch=400.0, **v)) for k, v in fin.items())}
    # what decides the break-even
    y = np.where(np.isfinite(be), be, 1e9)
    keys = [k for k in M.INPUT if np.ndim(p[k]) == 1]
    s = {k: float(spearmanr(p[k], y).statistic) for k in keys}
    res["drivers_of_break_even"] = dict(sorted(s.items(), key=lambda kv: -abs(kv[1]))[:10])
    # second method: cash flows year by year
    z = M.draw(N, 1, launch=400.0)
    res["second_method_$400"] = {f"{int(t)}": dict(formula=q(M.lunar_stock(z, t) / M.earth_stock(z)), cash_flow_flat=q(M.campaign(z, t, 0)), cash_flow_ramp_10_years=q(M.campaign(z, t))) for t in (17_500, 50_000, 200_000)}
    res["trigger_t_year_with_ramp"] = {f"${L}": q(M.ramped_break_even(M.draw(N, 1, launch=float(L)))) for L in (200, 400, 700, 1000, 1600, 2700)}
    res["trigger_t_year_with_ramp"]["all"] = q(M.ramped_break_even(p))
    res["moon_pays_by_launch_price"] = pays_by_price(lambda L: M.draw(N, 1, launch=float(L)))
    res["driver_beats_rocket_from_t_year"] = q(M.Q[np.array([M.lunar_stock(p, t) < M.lunar_stock(p, t, "rocket") for t in M.Q]).argmax(0)])
    # the asteroid model carries a 65% reserve, the lunar one none
    res["lunar_with_65pct_reserve"] = {f"${L}": q(M.break_even(w, lambda t: 1.65 * M.lunar_stock(w, t), M.earth_stock(w))) for L, w in ((L, M.draw(N, 1, launch=float(L))) for L in (400, 1000, 1600))}
    res["lunar_at_asteroid_tonnage_with_reserve"] = {f"${L}": {f"{t}": q(1.65 * M.lunar_stock(w, t)) for t in (1150, 5000, 20_000, 50_000)} for L, w in ((L, M.draw(N, 1, launch=float(L))) for L in (400, 1600))}
    fab = p["fab"] * (p["driver_t"] / 25) ** np.log2(p["learn"])
    res["one_driver_B_without_development"] = dict(drawn=q(p["driver_t"] * 1e3 * (fab + p["launch"] * p["land"]) / 1e9), landing_only_at_list_price_100000=q(p["driver_t"] * 1e8 / 1e9))
    res["refining_plant_t_for_17500_t_a_year"] = q(p["plant"] * 17_500)
    res["trip_propellant_kt"] = dict(phase1=dict(climb=q(0.25 * 1.15 * M.demand("C", p, 0)["p1"].sum(0) / 1e3), to_081_AU=q(0.15 * M.demand("C", p, 0)["p1"].sum(0) / 1e3)))
    annuity = M.crf(p["plant_life"]) * 1.05 ** 1.5 + p["upkeep"]
    w = M.draw(N, 1, launch=400.0)
    res["capital_limit_musd_per_t_year_$400"] = dict(stock=q(M.earth_stock(w) / annuity / 1e3), finished=q(M.earth_finished(w) / annuity / 1e3))
    # costs of the parts list taken as they stand: $4B driver, $6B plant, both per 17,500 t a year, $5B catcher per 35,000 t. The product is pressed soil, not metal
    def list_price(t):
        k = np.ceil(t / 17_500)
        return ((10e9 * k + 5e9 * np.ceil(t / 35e3)) * annuity + p["ops"] * (t / 500) ** 0.6) / (t * 1e3)
    res["parts_list_costs_pressed_soil"] = {f"${L}": q(M.break_even(w, list_price, M.earth_stock(w))) for L, w in ((L, M.draw(N, 1, launch=float(L))) for L in (100, 400, 1000, 1600))}
    res["parts_list_costs_pressed_soil"]["usd_kg_at_17500"] = q(list_price(17_500.0))
    # what one full lunar chain (17,500 t a year of refined stock) costs before it delivers anything
    mass = p["plant"] * 17_500 + p["driver_t"] + 17_500e3 * 0.5 * 2400.0**2 / p["driver_eff"] / 3.156e7 / 1e3 * p["moon_kg_kw"] / 1e3
    unit_cost = np.maximum(p["fab"] * (mass / 25) ** np.log2(p["learn"]), 1000.0) + p["launch"] * p["land"]
    res["first_chain_B"] = q((p["dev"] * 25e3 * (mass / 25) ** p["dev_exp"] + unit_cost * mass * 1e3 + p["catcher"] * 0.5**0.7) / 1e9)
    # Phase 1 under the doubtful assumptions changed
    res["phase1_attacks"] = {}
    for name, fix in {"laser sheet 3 kg per m2": dict(emitter_kg=3.0), "today's price $1,600, landing at the $100,000 list price": dict(launch=1600.0, land=62.5), "plant 0.10 t per yearly t, $1,000": dict(plant=0.10, launch=1000.0),
                      "all in the Moon's favour, $400": {**base, **tries["all in the Moon's favour at once (P20-like)"]}, "all in the Moon's favour, $1,600": {**tries["all in the Moon's favour at once (P20-like)"], "launch": 1600.0}}.items():
        z = M.draw(N, 1, **fix)
        d = M.demand("C", z, 0)
        moon = d["p1_year"].sum(0) * M.closure(d["p1_year"], z["moon_new"]) * z["extra_mass"]
        for tag, life in (("used in Phase 1 only", z["p1_rest"]), ("used for its whole life", z["plant_life"])):
            y1 = {**z, "plant_life": life}
            res["phase1_attacks"][f"{name}; {tag}"] = dict(moon_t_year=q(moon), cost_over_earth=q(M.lunar_stock(y1, moon) / M.earth_stock(y1)), pays=float((M.lunar_stock(y1, moon) < M.earth_stock(y1)).mean()))
    # size at which the median yearly trigger is reached (demand grows in proportion to size)
    res["size_at_trigger"] = {f"${L}": {} for L in (200, 400, 1000)}
    for L in (200, 400, 1000):
        t = res["break_even_t_year"][f"${L}"]["stock"][1]
        for name in ("A laser, 1 TW", "B arrays, 1 TW", "C 100,000"):
            res["size_at_trigger"][f"${L}"][name] = float(f"{SIZES[name][1] * t / res['cases'][name]['moon_t_year'][1]:.3g}")
    # stable?
    o = M.draw(2 * N, 7)
    res["stable_double_draws_other_seed"] = dict(stock=q(stock_be(o)), pays={k: v["moon_pays"] for k, v in cases(o, stock_be(o)).items()})
    res["seconds"] = round(time.time() - t0)
    OUT.write_text(json.dumps(res, indent=1) + "\n")
    print(OUT, res["seconds"], "s")
    return res


if __name__ == "__main__":
    main()
