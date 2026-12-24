"""Runs the price comparison (rq-2-37, A-023) and writes publications/data/earth-power-prices/results.json."""
import json
import sys
from pathlib import Path

import numpy as np
import earth_power_options as E
import earth_power_prices as P

q = lambda x: [round(float(v), 4) for v in np.percentile(x, [10, 50, 90])]
less = lambda a, b: round(float((a["usd_per_mwh"] < b["usd_per_mwh"]).mean()), 4)
SPACE = ("geo_tracking", "geo_fixed", "swarm")
PLACES = ("desert", "sunny", "weak_sun", "ordinary")


def compare(p, S, g):
    """All options in one set of draws."""
    out = {k: {m: q(s[m]) for m in ("usd_per_w", "usd_per_mwh")} for k, s in S.items()}
    out |= {"ground_" + k: {m: q(v[m]) for m in v} for k, v in g.items()}
    out["arrays_cheaper_than"] = {k: less(S["geo_tracking"], g[k]) for k in PLACES}
    out["swarm_cheaper_than"] = {k: less(S["swarm"], g[k]) for k in PLACES} | {"arrays": less(S["swarm"], S["geo_tracking"]), "fixed_arrays": less(S["swarm"], S["geo_fixed"])}
    out["arrays_cheaper_than_fixed_arrays"] = less(S["geo_tracking"], S["geo_fixed"])
    ratio = S["swarm"]["usd_per_w"] / S["geo_tracking"]["usd_per_w"]
    out["swarm_to_arrays_usd_per_w"] = q(ratio)
    for name in ("sunny", "weak_sun", "desert"):
        allc = {k: S[k]["usd_per_mwh"] for k in SPACE} | {"ground": g[name]["usd_per_mwh"]}
        win = np.argmin(np.array(list(allc.values())), axis=0)
        out[f"cheapest_with_{name}_ground"] = {k: round(float((win == i).mean()), 4) for i, k in enumerate(allc)}
    return out


def routes(p, **kw):
    return {k: P.space(k, p, **kw) for k in SPACE}


def project(p, f=1.0):
    """The project's own prices for things made mostly in space."""
    return dict(price=p["space_usd_kg"] * f, film_usd=p["film_usd"] * f)


def main(n=20_000, seed=1):
    p, t = P.draw(n, seed), P.draw(n, seed, "today")
    g, now = P.ground(p, 2035), P.ground(t, 2025)
    out = {"cases": {
        "earth-made, today's prices, ground 2025": compare(t, routes(t), now),
        "earth-made, mature prices, ground 2035": compare(p, routes(p), g),
        "earth-made, mature prices, ground 2025": compare(p, routes(p), P.ground(p, 2025)),
        "project prices in space, ground 2035": compare(p, routes(p, **project(p)), g),
        "project prices in space, ground 2025": compare(p, routes(p, **project(p)), P.ground(p, 2025)),
        "project prices x3, ground 2025": compare(p, routes(p, **project(p, 3)), P.ground(p, 2025)),
    }}
    S = routes(p)
    out["price_per_kg_in_orbit"] = {"today": q(P.earth_price(t)), "mature": q(P.earth_price(p)),
                                    "project, film": q(p["film_usd"] / p["film_kg"]), "project, relays and transmitters": q(p["space_usd_kg"])}
    a = S["geo_tracking"]
    out["arrays_kg_per_kw"] = q(a["kg_per_kw"])
    out["swarm_kg_per_kw"] = q(S["swarm"]["kg_per_kw"])
    # average price the project's inputs imply for the arrays
    w = routes(p, **project(p))["geo_tracking"]
    out["project_price_averaged_over_an_array"] = q((w["usd_per_w"] - p["rect_usd_w"] / p["avail"]) / a["kg_per_kw"] * 1e3)
    out["break_even"] = {}
    for y in (2025, 2035):
        gy = P.ground(p, y)
        out["break_even"][str(y)] = {k: {
            "usd_per_kg_all_in": q(P.tie_price(a, gy[k])), "launch_usd_per_kg_LEO": q(P.tie_launch(p, a, gy[k])),
            "free_launch_enough": round(float((P.tie_launch(p, a, gy[k]) > 0).mean()), 4)} for k in PLACES}
    # how often arrays win over a grid of all-in price, both ground dates
    out["by_price_per_kg"] = {str(x): {str(y): {k: less(P.space("geo_tracking", p, price=float(x)), P.ground(p, y)[k]) for k in PLACES} for y in (2025, 2035)}
                              | {"usd_per_mwh": q(P.space("geo_tracking", p, price=float(x))["usd_per_mwh"]), "swarm_usd_per_mwh": q(P.space("swarm", p, price=float(x))["usd_per_mwh"])}
                              for x in (0, 50, 100, 200, 300, 500, 1000, 2000)}
    # hardware x launch: median arrays against ordinary ground 2035
    out["by_hardware_and_launch"] = {f"hardware {h}, launch {l}": less(P.space("geo_tracking", dict(p, hw=np.full(n, float(h)), launch=np.full(n, float(l)))), g["ordinary"])
                                     for h in (100, 200, 400, 700) for l in (0, 50, 100, 400, 1000)}
    # attacks
    att = {}
    def attack(name, pp, gg=None, **kw):
        s = routes(pp, **kw); gg = gg or P.ground(pp, 2035)
        att[name] = dict(arrays_usd_per_mwh=q(s["geo_tracking"]["usd_per_mwh"]), swarm_to_arrays=q(s["swarm"]["usd_per_w"] / s["geo_tracking"]["usd_per_w"]),
                         arrays_beat={k: less(s["geo_tracking"], gg[k]) for k in PLACES}, swarm_beats_arrays=less(s["swarm"], s["geo_tracking"]))
    for tag, kw, year in (("mature, 2035", {}, 2035), ("project prices, 2035", project(p), 2035), ("mature, 2025", {}, 2025)):
        G = P.ground(p, year)
        attack(f"{tag}: base", p, G, **kw)
        for name, kg in P.ARRAY_KG_KW.items():
            attack(f"{tag}: arrays weigh {kg} kg/kW ({name})", p, G, mass=kg / (a["kg_per_kw"] * p["avail"]), **kw)
        for r in (0.03, 0.075, 0.10):
            attack(f"{tag}: {r:.1%} for all", p, P.ground(p, year, r), rate=r, **kw)
        attack(f"{tag}: 10% for space, 5% for ground", p, G, rate=0.10, **kw)
        attack(f"{tag}: ground at 95% reliability", p, P.ground(p, year, firm=False), **kw)
        attack(f"{tag}: ground pays $20/MWh more for long lines", p, {k: dict(usd_per_mwh=v["usd_per_mwh"] + 20) for k, v in G.items()}, **kw)
        attack(f"{tag}: old rectenna price", dict(p, rect_usd_w=E.draw(n, seed)["rectenna_usd_w"]), G, **kw)
        attack(f"{tag}: old emitter mass", dict(p, emitter_kg=E.draw(n, seed)["emitter_kg"]), G, **kw)
        attack(f"{tag}: everything lasts 30 years", dict(p, film_life=np.full(n, 30.), plant_life=np.full(n, 30.)), G, **kw)
    # swarm film and relays at the project's price, arrays from Earth, and the other way round
    s1, s2 = P.space("swarm", p, **project(p)), P.space("geo_tracking", p)
    att["swarm made in space, arrays made on Earth"] = dict(swarm_beats_arrays=less(s1, s2), swarm_to_arrays=q(s1["usd_per_mwh"] / s2["usd_per_mwh"]))
    att["price gap at which the swarm ties"] = q((s2["slope"] * P.earth_price(p) + s2["fixed"] - S["swarm"]["fixed"]) / S["swarm"]["slope"] / P.earth_price(p))
    out["attacks"] = att
    out["made_in_space"] = {f"factory ${c}/kg, {o} kg a year per kg": round(float(P.made_in_space(c, o)), 1) for c in (1000, 5000, 20000, 60000) for o in (1, 5, 20, 100)}
    d = a["usd_per_mwh"] - g["ordinary"]["usd_per_mwh"]
    out["drivers_arrays_minus_ordinary_mature_2035"] = E.drivers(p, d, 8)
    out["drivers_swarm_to_arrays"] = E.drivers(p, S["swarm"]["usd_per_w"] / a["usd_per_w"], 8)
    z = {}
    for m, k in ((n, seed), (2 * n, seed), (n, seed + 7)):
        pp = P.draw(m, k); s = routes(pp); gg = P.ground(pp, 2035)
        z[f"{m} draws, seed {k}"] = dict(arrays=q(s["geo_tracking"]["usd_per_mwh"]), beats_ordinary=less(s["geo_tracking"], gg["ordinary"]), ratio=q(s["swarm"]["usd_per_w"] / s["geo_tracking"]["usd_per_w"]))
    out["stability"] = z
    out["ground_sites_at_5pct"] = {k: [round(float(P.to_rate(v[i], v[2])), 1) for i in (0, 1)] for k, v in P.IRENA.items()}
    out["inputs"] = {"mature": P.EARTH["mature"], "today": P.EARTH["today"], "shared": P.SHARED, "ground": P.GROUND, "firm": P.FIRM, "fall": P.FALL}
    return out


if __name__ == "__main__":
    f = Path(__file__).parent.parent / "data" / "earth-power-prices" / "results.json"
    f.write_text(json.dumps(main(), indent=1) + "\n")
    print(f.read_text() if "-v" in sys.argv else f)
