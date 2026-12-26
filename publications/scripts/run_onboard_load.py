"""Runs the comparison of computing in orbit and on the ground (A-048) and writes publications/data/onboard-load/results.json."""
import json
import sys
import time
from pathlib import Path

import numpy as np
import onboard_load_model as M

q = lambda x: [round(float(v), 4) for v in np.percentile(x, [10, 50, 90])]
share = lambda a, b, key="total": round(float((a[key] < b[key]).mean()), 4)
PRICES = (0, 10, 20, 50, 100, 150, 200, 400, 750, 1000, 1600, 3000)
ORBITS = tuple(M.ORBIT)


def pair(s, g):
    return dict(space=q(s["total"]), ground=q(g["total"]), ratio=q(s["total"] / g["total"]), space_wins=share(s, g),
                space_without_computers=q(s["infra"]), ground_without_computers=q(g["infra"]), ratio_without=q(s["infra"] / g["infra"]),
                space_wins_without=share(s, g, "infra"))


def ranks(p, y):
    r = lambda x: np.argsort(np.argsort(x)).astype(float)
    c = {k: float(np.corrcoef(r(v), r(y))[0, 1]) for k, v in p.items() if k not in ("_q",) and np.ptp(v) > 0}
    return {k: round(v, 3) for k, v in sorted(c.items(), key=lambda t: -abs(t[1])) if abs(v) > 0.05}


SELLER = dict(target_kg=13.3, hw=300.0)                     # seller's mass, and a price below any flown satellite


def seller(p, L, target_kg=13.3, hw=None, **kw):
    r = dict(p) if hw is None else dict(p, hw=np.full_like(p["hw"], hw))
    return M.space(r, L, scale=target_kg / 1e3 / M.mass(p)["total"], **kw)


def attacks(n, seed):
    p = M.draw(n, seed)
    fix = lambda **kw: M.draw(n, seed, **kw)
    rows = {}

    def add(name, s, g):                                   # s: function of launch price
        s0 = s(0.0)
        t = M.tie_launch(s0, g)
        rows[name] = dict(ratio_20=q(s(20.0)["total"] / g["total"]), wins_20=share(s(20.0), g), ratio_150=q(s(150.0)["total"] / g["total"]),
                          wins_150=share(s(150.0), g), tie_launch=q(t))

    def both(name, r, skw=None, gkw=None):
        add(name, lambda L: M.space(r, L, **(skw or {})), M.ground(r, **(gkw or {})))

    g = M.ground(p)
    both("nothing", p)
    both("ground on the grid", p, gkw=dict(power="grid"))
    both("ground burns gas on site", p, gkw=dict(power="gas_on_site"))
    both("ground in northern Europe, winter covered", p, gkw=dict(power="weak_sun"))
    both("ground building twice as dear", p, gkw=dict(building=2.0))
    both("building twice as dear and gas on site", p, gkw=dict(building=2.0, power="gas_on_site"))
    both("computers live 3 years", fix(it_life=3.0))
    both("computers and satellite live 10 years", fix(it_life=10.0))
    both("no computer fails, anywhere", fix(fail=0.0))
    r = dict(p, fail=np.zeros(n))
    add("computers fail on the ground only", lambda L: M.space(r, L), g)
    r = dict(p, fail=np.zeros(n), lost_sats=np.zeros(n), up=np.ones(n), early_loss=np.zeros(n))
    add("nothing is ever lost in space", lambda L: M.space(r, L), g)
    both("computers at $5 per W", fix(it=5.0))
    both("money at 10% for both", p, dict(rate=0.10), dict(rate=0.10))
    both("money at 15% for space, 10% for ground", p, dict(rate=0.15), dict(rate=0.10))
    both("radiator at 365 K, 2.4 kg/m2", fix(rad_t=365.0, rad_kg=2.4))
    both("array 0.33 kg/m2 (the project's film)", fix(array_kg=0.33))
    for h in (300.0, 100.0, 50.0):
        both(f"flight hardware ${h:.0f} per kg", fix(hw=h))
    add("mass as the seller claims, 13.3 kg/kW", lambda L: seller(p, L), g)
    add("mass as JPL finds, 40 kg/kW", lambda L: seller(p, L, 40.0), g)
    add("seller's mass and hardware at $300", lambda L: seller(p, L, hw=300.0), g)
    add("seller's mass and hardware at $100", lambda L: seller(p, L, hw=100.0), g)
    add("the same, against gas on site", lambda L: seller(p, L, hw=100.0), M.ground(p, "gas_on_site"))
    low = dict(p, fail=np.full(n, 0.03), lost_sats=np.full(n, 0.005), early_loss=np.full(n, 0.02), up=np.full(n, 0.995))
    add("seller's mass, $300, few losses", lambda L: seller(low, L, hw=300.0), M.ground(low))
    add("seller's mass, $100, few losses", lambda L: seller(low, L, hw=100.0), M.ground(low))
    add("seller's mass, $300, few losses, against gas on site", lambda L: seller(low, L, hw=300.0), M.ground(low, "gas_on_site"))
    add("all hard inputs of space at once (40 kg/kW, 15% money)", lambda L: seller(p, L, 40.0, rate=0.15), M.ground(p, rate=0.10))
    return rows


def yearly_check(p, L, years=60):
    """Second method: a standing fleet written out in half-year steps, launches on time, everything discounted."""
    m, o = M.mass(p), M.ORBIT["dawn_dusk_600"]
    life, cost, work = p["it_life"], 0.0, 0.0
    one = (1 + p["early_loss"]) * ((m["total"] - m["boards"]) * p["hw"] + m["total"] * L * p["to_sso"] + p["it"])
    sun = M.sunlit(o["h"])[0]
    dt = 0.05
    for t in np.arange(0, years, dt):
        age = np.mod(t + dt / 2, life)
        new = np.mod(t, life) < dt - 1e-9                    # a fresh set at the start of each life
        cost = cost + new * one * 1.05 ** -(t - 0.5) + p["space_ops"] * dt * 1.05 ** -(t + dt / 2)
        work = work + (1 - m["gone"]) ** age * p["up"] * sun * dt * 1.05 ** -(t + dt / 2)
    return cost / work


def main(n=20_000, seed=1):
    t0 = time.time()
    p, now = M.draw(n, seed), M.draw(n, seed, "today")
    g = M.ground(p)
    out = {"draws": n, "seed": seed}
    m = M.mass(p)
    out["mass_kg_per_kw"] = {k: q(m[k] * 1e3) for k in ("array", "radiator", "boards", "shield", "bus", "total")}
    out["array_m2_per_kw"], out["radiator_m2_per_kw"], out["radiator_w_per_m2"] = q(m["array_m2"] * 1e3), q(m["rad_m2"] * 1e3), q(M.radiator_w(p))
    out["ground_parts"] = {k: q(g[k]) for k in ("building", "energy", "om", "it", "infra", "total")}
    s150 = M.space(p, 150.0)
    out["space_parts_at_150"] = {k: q(s150[k]) for k in ("hardware", "launch", "ops", "it", "infra", "total", "keeps")}
    out["space_usd_per_w_upfront_at_150"] = q(s150["usd_per_w"])

    out["launch_axis"] = {str(L): pair(M.space(p, float(L)), g) for L in PRICES}
    out["launch_axis_other_ground"] = {w: {str(L): share(M.space(p, float(L)), M.ground(p, w)) for L in PRICES} for w in ("desert", "grid", "gas_on_site", "weak_sun")}
    s0 = M.space(p, 0.0)
    out["tie_launch"] = {"with_computers": q(M.tie_launch(s0, g)), "without_computers": q(M.tie_launch(s0, g, "infra")), "possible_with": round(float((M.tie_launch(s0, g) > 0).mean()), 4),
                         "possible_without": round(float((M.tie_launch(s0, g, "infra") > 0).mean()), 4)}
    out["by_date"] = {}
    for y, d, gy in ((2026, now, 2025), (2030, now, 2030), (2035, p, 2035), (2040, p, 2035)):
        L = M.launch(d, y)
        out["by_date"][str(y)] = {"launch": q(L), "hardware": "today" if d is now else "mature"} | pair(M.space(d, L), M.ground(d, year=gy))

    # second axis
    out["ranks_of_the_ratio_at_drawn_2040_price"] = ranks(p, M.space(p, M.launch(p, 2040))["total"] / g["total"])
    HW, LA = (0, 50, 100, 200, 300, 500, 700, 1000, 1500), (0, 20, 50, 100, 150, 200, 400, 1000)
    out["map_hardware_launch"] = dict(hardware=HW, launch=LA, wins=[[share(M.space(dict(p, hw=np.full(n, float(h))), float(L)), g) for L in LA] for h in HW],
                                      ratio=[[round(float(np.median(M.space(dict(p, hw=np.full(n, float(h))), float(L))["total"] / g["total"])), 3) for L in LA] for h in HW])
    # flown cost allowed: everything in orbit, launch included, $ per W of computing, besides the computers
    k = (s0["hardware"] / (s0["usd_per_w"]))
    allowed = (g["total"] - s0["it"] - s0["ops"]) / k
    out["allowed_usd_per_w_in_orbit"], out["allowed_usd_per_kg_all_in"] = q(allowed), q(allowed / s0["kg_per_kw"] * 1e3)
    few = dict(p, fail=np.full(n, 0.0), lost_sats=np.full(n, 0.0), early_loss=np.zeros(n), up=np.ones(n))
    z = M.space(few, 0.0)
    out["allowed_usd_per_w_if_nothing_is_lost"] = q((g["total"] - z["it"] - z["ops"]) / (z["hardware"] / z["usd_per_w"]))
    out["allowed_usd_per_kg_if_nothing_is_lost"] = q((g["total"] - z["it"] - z["ops"]) / (z["hardware"] / z["usd_per_w"]) / z["kg_per_kw"] * 1e3)
    # published cases on our formula: SemiAnalysis 2026 (ratio 4.4 with 15% and 10.3% money), Forethought (arrays at ~$70-90 per kg)
    a, b = M.space(now, 1600.0, rate=0.15), M.ground(now, "grid", rate=0.103)
    out["semianalysis_2026_terms"] = {"ratio": q(a["total"] / b["total"]), "usd_per_w_in_orbit": q(a["usd_per_w"])}
    out["forethought_terms_infra_5_years_usd_per_w"] = {"space, hardware 90, launch 100": round(5 * float(np.median(M.space(dict(p, hw=np.full(n, 90.0)), 100.0)["infra"])), 1),
                                                        "ground": round(5 * float(np.median(g["infra"])), 1)}
    # what the ground must cost before space wins, launch at 150 and 20
    out["ground_must_cost_without_computers"] = {str(L): q(M.space(p, float(L))["total"] - g["it"]) for L in (20, 150)}
    out["ground_power_price_at_tie_usd_mwh"] = {str(L): q((M.space(p, float(L))["total"] - g["it"] - g["building"] - g["om"]) / p["pue"] / M.W_YR) for L in (20, 150)}

    out["attacks"] = attacks(n, seed)

    # waiting for a connection: margin lost per year of waiting, spread over the life of the building
    margin = np.maximum(12.5 - g["total"], 0)
    out["waiting"] = {"margin_usd_per_w_year": q(margin), "four_years_spread_over_building_life": q(4 * margin * M.crf(p["building_life"])),
                      "four_years_spread_over_one_life_of_computers": q(4 * margin * M.crf(p["it_life"])),
                      "gap_at_150": q(s150["total"] - g["total"]), "extra_for_gas_on_site": q(M.ground(p, "gas_on_site")["total"] - g["total"])}

    # orbits
    out["orbits"] = {}
    for k, o in M.ORBIT.items():
        sun = (1.0, 0.0) if o["kind"] is None else M.sunlit(o["h"], o["kind"])
        s = M.space(p, 150.0, k)
        out["orbits"][k] = {"sunlit": round(sun[0], 4), "longest_shadow_min": round(sun[1], 1), "round_trip_ms": round(2 * o["h"] / 2.998e8 * 1e3, 1),
                            "kg_per_kw": q(s["kg_per_kw"]), "total_at_150": q(s["total"]), "to_600km": q(s["total"] / s150["total"]), "wins_at_20": share(M.space(p, 20.0, k), g)}
    out["room"] = {
        "twilight 600-850 km, 5 km rings, 50 km gap, 120 kW": M.shell_gw(600e3, 850e3, 5e3, 50e3, 120),
        "twilight 600-850 km, 2 km rings, 25 km gap, 175 kW": M.shell_gw(600e3, 850e3, 2e3, 25e3, 175),
        "twilight 600-850 km, 1 km rings, 10 km gap, 175 kW": M.shell_gw(600e3, 850e3, 1e3, 10e3, 175),
        "eclipse-free 1400-2000 km, 5 km rings, 50 km gap, 175 kW": M.shell_gw(1400e3, 2000e3, 5e3, 50e3, 175),
        "eclipse-free 1400-2000 km, 2 km rings, 25 km gap, 175 kW": M.shell_gw(1400e3, 2000e3, 2e3, 25e3, 175),
        "geostationary, 73 km gap (0.1 degree), 1 MW": M.ring_gw(73.6e3, 1000),
        "geostationary, 10 km gap, 10 MW": M.ring_gw(10e3, 10_000)}

    # scale
    out["scale"] = {str(G): {k: q(v) for k, v in M.fleet(G, p).items()} for G in (1, 10, 100, 1000)}
    per_gw = M.fleet(1, p)
    out["gw_for_film_of_1000_collectors"], out["gw_for_film_of_100000_collectors"] = q(1000 / per_gw["collectors_worth"]), q(100_000 / per_gw["collectors_worth"])
    out["gw_from_69_launches_a_year"] = q(69 / per_gw["launches"])
    out["film_cost_share_of_total_at_150"] = q(m["array"] * (p["hw"] + 150 * p["to_sso"]) * (s150["hardware"] / ((m["total"] - m["boards"]) * p["hw"])) / s150["total"])
    low = dict(p, fail=np.full(n, 0.03), lost_sats=np.full(n, 0.005), early_loss=np.full(n, 0.02), up=np.full(n, 0.995))
    gl = M.ground(low)
    out["saving_if_the_seller_is_right"] = {}
    for name, hw in (("hardware 300", 300.0), ("hardware 100", 100.0)):
        for L in (20.0, 150.0):
            save = gl["total"] - seller(low, L, hw=hw)["total"]
            med = float(np.median(save))
            out["saving_if_the_seller_is_right"][f"{name}, launch {L:.0f}"] = {"usd_per_w_year": q(save), "wins": round(float((save > 0).mean()), 4),
                "gw_to_earn_back_25_billion_in_15_years": round(25 * float(M.crf(15)) / med, 1) if med > 0 else None}

    out["mark_usd_per_w_in_orbit"] = {}
    for w in ("own_firm", "gas_on_site"):                    # few losses, seller's mass: everything in orbit may cost this much
        z = seller(low, 0.0, hw=300.0)
        out["mark_usd_per_w_in_orbit"][w] = q((M.ground(low, w)["total"] - z["it"] - z["ops"]) / (z["hardware"] / z["usd_per_w"]))

    # stability and second method
    p2, p3 = M.draw(2 * n, seed), M.draw(n, seed + 7)
    out["stability_ratio_at_150"] = {"double": q(M.space(p2, 150.0)["total"] / M.ground(p2)["total"]), "other_seed": q(M.space(p3, 150.0)["total"] / M.ground(p3)["total"])}
    few = {k: (v[:2000] if k != "_q" else v) for k, v in p.items()}
    out["written_out_year_by_year_over_formula"] = q(yearly_check(few, 150.0) / s150["total"][:2000])
    out["seconds"] = round(time.time() - t0, 1)
    Path(__file__).resolve().parents[1].joinpath("data/onboard-load/results.json").write_text(json.dumps(out, indent=1))
    return out


if __name__ == "__main__":
    r = main(int(sys.argv[1]) if len(sys.argv) > 1 else 20_000)
    print(json.dumps(r, indent=None if len(sys.argv) > 2 else 1))
