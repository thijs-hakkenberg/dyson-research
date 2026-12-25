"""Runs the comparison of users of power in space (A-040) and writes publications/data/space-power-users/results.json."""
import json
import sys
from pathlib import Path

import numpy as np
import space_power_users_model as U

GW = 1e9
q = lambda x: [float(f"{v:.4g}") for v in np.percentile(x, [10, 50, 90])]
r3 = lambda w: {k: round(v, 3) for k, v in w.items()}
DIST = (0.4, 0.72, 1.0, 1.52, 2.7, 3.5, 5.2, 7.0, 9.5, 14.0, 19.2, 30.0, 40.0)
POWER = (1e6, 1e7, 1e8, 1e9, 1e10, 1e11, 1e12)

# Users: place (AU), price of a kg there against the swarm's orbit (assumed), dark hours, power in W (low, high) before Phase 3, own demand?
# kind: published = plan or programme with a body behind it; proposal = study or company aim; guess = ours. Sources in SOURCES.md.
USERS = [
    ("Lunar base, first reactor", "published", 1.0, 10, (354, 708), (2e4, 2e5), False),
    ("Lunar industry at the pole or in craters", "proposal", 1.0, 10, (1, 1), (2.8e6, 2e7), False),
    ("Lunar industry elsewhere", "guess", 1.0, 10, (354, 708), (1e6, 1e9), False),
    ("Mars base and propellant", "published", 1.52, 5, (12.3, 24.6), (1e4, 1e6), False),
    ("Mars settlement", "guess", 1.52, 5, (12.3, 24.6), (1e7, 1e9), False),
    ("Computing near the Earth", "proposal", 1.0, 1, None, (1e9, 1e12), False),
    ("Electric tugs and Mars ships, each", "proposal", 1.52, 3, None, (4.35e5, 1.5e7), False),
    ("Satellites that buy beamed power", "published", 1.0, 2, None, (1e2, 1e5), False),
    ("Bases and stations at Jupiter", "guess", 5.2, 3, None, (1e5, 1e8), False),
    ("Bases and stations at Saturn and beyond", "guess", 9.5, 5, None, (1e5, 1e8), False),
    ("Shield for Mars at L1", "proposal", 1.52, 1, None, (1e8, 1e11), False),
    ("Factories on Mercury", "guess", 0.39, 5, (2112, 4224), (1e6, 1e9), False),
    ("Oxygen for all of Mars", "proposal", 1.52, 5, (12.3, 24.6), (3.8e14, 3.8e15), False),
    ("Own factories, five as in the plan", "own", 1.0, 1, None, (1e8, 2.5e8), True),
    ("Own factories, 1,280 to 5,120", "own", 1.0, 1, None, (2.56e10, 2.56e11), True),
]
LATE = {"Oxygen for all of Mars"}        # its source spreads the work over 1,000 years: not a demand of the time before Phase 3
HOPS = {1.0: U.MOON_HOP, 1.52: 1.7e7, 0.39: 2.0e7}        # m: Earth-Moon L1; the orbit that stays above one place on Mars; Mercury assumed


def table(p, users):
    out = {}
    for name, kind, d, k, dark, (lo, hi), own in users:
        row = dict(kind=kind, AU=d, price_at_user=k, watts=[lo, hi], own=own)
        for tag, w in (("low", lo), ("high", hi)):
            for free in (False, True):
                o = U.options(p, d, w, k, dark, free, HOPS.get(d, U.MOON_HOP))
                row[f"{tag}{'_large_source' if free else ''}"] = dict(
                    cheapest=r3(U.winner(o)), swarm_to_best_rival=q(o["S"]["cost"] / U.rival(o)), kg_per_kw={m: q(v["kg"] * 1e3) for m, v in o.items()})
        out[name] = row
    return out


def crossover(p, w, k=1.0, leave=(), free=False, **kw):
    """Distance (AU) from which the swarm is cheapest in at least half of the draws, and the largest such distance looked at."""
    won = [d for d in DIST if U.winner(U.options(p, d, w, k, free=free, **kw), leave)["S"] >= 0.5]
    return won[0] if won else None


def main(n=20_000, seed=1):
    p = U.draw(n, seed); s = U.draw(2000, seed)
    out = {}
    made, sent = U.swarm_power(p)
    unit, w = U.collector(p)
    out["swarm_100000_units_at_0.81"] = dict(made_TW=q(made / 1e12), delivered_in_space_TW=q(sent / 1e12), laser_step=q(sent / made), kg_per_m2=q(unit), W_per_m2=q(w))
    out["users"] = table(p, USERS)
    ext = [u for u in USERS if not u[-1]]
    half = lambda name, tag: out["users"][name][tag]["cheapest"]["S"] >= 0.5
    out["criterion"] = dict(needs_GW=37, not_before_phase_3=sorted(LATE), winners=[u[0] for u in ext if any(half(u[0], t) for t in ("low", "high"))],
                            winners_with_large_source=[u[0] for u in ext if any(half(u[0], t) for t in ("low_large_source", "high_large_source"))])
    # maps
    out["map"] = {}
    for k in (1, 3, 10, 30):
        for free in (False, True):
            o = {(d, x): U.options(s, d, x, k, free=free) for d in DIST for x in POWER}
            for leave in ((), ("M",)):
                key = f"k={k}, {'source up to 1 km' if free else '120 m source'}{', no mirrors' if leave else ''}"
                out["map"][key] = {f"{d:g}": {f"{x:.0e}": round(U.winner(o[d, x], leave)["S"], 3) for x in POWER} for d in DIST}
    o1 = {d: U.options(p, d, 1e10, free=True) for d in DIST}
    out["kg_per_kw_at_10GW_large_source"] = {f"{d:g}": {m: q(v["kg"] * 1e3) for m, v in o.items()} for d, o in o1.items()}
    out["cost_to_best_rival_at_10GW_large_source"] = {f"{d:g}": q(o["S"]["cost"] / U.rival(o)) for d, o in o1.items()}
    # how dear must a kilogram at the user be before the swarm pays?
    ks = (1, 2, 3, 5, 10, 20, 30, 50, 100, 300)
    out["price_at_user_where_swarm_wins_half"] = {f"{d:g} AU, {x:.0e} W": next((k for k in ks if U.winner(U.options(s, d, x, k, free=True))["S"] >= 0.5), None)
                                                 for d in (1.0, 1.52, 2.7, 5.2) for x in (1e8, 1e9, 1e10, 1e12)}
    # users in the dark
    out["dark"] = {}
    for name, d, k, dark, hop in (("Moon, 14-day night", 1.0, 10, (354, 708), U.MOON_HOP), ("Moon, crater", 1.0, 10, (1, 1), U.MOON_HOP), ("Mars, night", 1.52, 5, (12.3, 24.6), 1.7e7), ("Mercury, night", 0.39, 5, (2112, 4224), 2.0e7)):
        for x in (1e6, 1e8, 1e9, 1e10):
            o = U.options(p, d, x, k, dark, True, hop)
            out["dark"][f"{name}, {x:.0e} W"] = dict(cheapest=r3(U.winner(o)), kg_per_kw={m: q(v["kg"] * 1e3) for m, v in o.items()}, swarm_to_short_beam=q(o["S"]["cost"] / o["B"]["cost"]),
                                                  swarm_beats_short_beam=round(float((o["S"]["cost"] < o["B"]["cost"]).mean()), 4))
    # the same with a kilogram on the surface only three times as dear, and with arrays on the near station that send 1 kg/kW of laser
    out["dark_price_at_user_3"] = {f"{n_}, {x:.0e} W": r3(U.winner(U.options(p, d, x, 3, dark, True, HOPS[d]))) for n_, d, dark in (("Moon", 1.0, (354, 708)), ("Mars", 1.52, (12.3, 24.6))) for x in (1e6, 1e8, 1e9, 1e10)}
    # from which power does the swarm pay for a user on Mars who also needs power at night?
    out["mars_night_by_power"] = {f"{x:.0e} W": {("source up to 1 km" if fr else "120 m source"): U.winner(U.options(s, 1.52, x, 5, (12.3, 24.6), fr, HOPS[1.52]))["S"] for fr in (False, True)} for x in (1e8, 3e8, 1e9, 3e9, 1e10, 3e10, 1e11)}
    # attacks on that best case of the swarm: 10 GW, 120 m source; 1 GW, source up to 1 km
    night = {"as modelled": ({}, 5), "a kg on Mars costs the same as in orbit": ({}, 1), "a kg on Mars 10 times dearer": ({}, 10),
             "battery 1 kWh/kg": (dict(battery=1.0), 5), "reactor 5 kg/kW": (dict(reactor_kg=5.0), 5), "reactor 1 kg/kW": (dict(reactor_kg=1.0), 5),
             "film five times heavier everywhere": (dict(film_kg=1.0), 5)}
    out["mars_night_attacks"] = {}
    for name, (fixed, k) in night.items():
        z = U.draw(2000, seed, **fixed)
        out["mars_night_attacks"][name] = {t: U.winner(U.options(z, 1.52, x, k, (12.3, 24.6), fr, HOPS[1.52])) for t, x, fr in (("10 GW, 120 m", 1e10, False), ("1 GW, 1 km", 1e9, True))}
    # on the collector
    out["on_the_collector"] = {f"{r:g} AU, load {m} kg/kW": {k: q(v) for k, v in U.on_board(p, m, r).items()} for r in (0.81, 0.5) for m in (5, 14, 40)}
    # carried power
    out["carried"] = {}
    for name, dv, days, isp in (("cargo tug, 6 km/s in a year", 6e3, 365, 2500), ("Mars, 180 days, 10 km/s", 1e4, 90, 3000), ("Mars, 45 days, 40 km/s", 4e4, 30, 5000), ("500 AU probe, 190 km/s in 5 years", 1.9e5, 1826, 40000)):
        x, prop = U.carried(dv, days, isp)
        out["carried"][name] = dict(W_per_kg_of_vehicle=round(x, 1), propellant_share=round(prop, 3), power_plant_share={f"{a:g} kg/kW": round(x * a / 1e3, 3) for a in (0.3, 1, 5, 20)})
    # lights that a dedicated station would give: how many collectors is that?
    light = np.median(made) / 1e5 * np.median(p["dc_to_laser"])
    out["collectors_for_light"] = {name: round(x / light, 1) for name, x in (("100 MW, laser-thermal ship (Duplay)", 1e8), ("300 MW, probe to 550 AU (Brophy)", 3e8), ("4 GW, 40 t to Mars in 45 days (Duplay)", 4e9), ("200 GW peak, Starshot (Parkin)", 2e11))}
    out["starshot_mean_GW_at_one_shot_a_day"] = 63 / 24
    # size and growth
    m = float(np.median(made)) / GW
    out["growth_for_computing_to_use_100000_collectors"] = {f"{y}": round(U.growth_needed(945e3 / 8766, 2030, m, y), 4) for y in (2060, 2080, 2100, 2130)}
    out["data_centres_2030_GW"] = 945e3 / 8766
    out["years_of_100_GW_a_year"] = m / 100
    # $ per kWh at the price for things made on Earth, mature (A-023: 1,200 / 1,740 / 2,430 per kg)
    kwh = lambda c: q(c * 1.13 * 1740 / 8.766)
    out["usd_per_kwh_at_1740_per_kg"] = {f"{d:g} AU": {m: kwh(v["cost"]) for m, v in U.options(p, d, 1e10, free=True).items()} for d in (1.0, 1.52, 5.2, 9.5)}
    # attacks: from which distance does the swarm win?
    out["attacks"] = {}
    A = {"as modelled": ({}, {}), "reactor kg cost no more than others": (dict(reactor_usd=1.0), {}), "reactor at 5 kg/kW": (dict(reactor_kg=5.0), {}), "reactor at 1 kg/kW": (dict(reactor_kg=1.0), {}),
         "film five times heavier everywhere (as flown)": (dict(film_kg=1.0), {}), "receiver 1 kg/m2": ({}, dict(rx_kg=1.0)), "emitter sheet 1 kg/m2": (dict(emitter_kg=1.0), {}), "emitter sheet 0.3 kg/m2": (dict(emitter_kg=0.3), {}),
         "laser and optics keep 60%": ({}, dict(laser=0.6)), "laser keeps 60%, sheet 0.3 kg/m2": (dict(emitter_kg=0.3), dict(laser=0.6)), "no pointing error": (dict(jitter=0.001), {}),
         "swarm at 0.3 AU, cells that ignore heat, no extra wear": (dict(cell_beta=0.0005, laser_beta=0.0005, share_heat=0.0, share_proton=0.0), dict(r=0.3)),
         "the same, and the trip costs nothing": (dict(cell_beta=0.0005, laser_beta=0.0005, share_heat=0.0, share_proton=0.0, isp=1e9), dict(r=0.3)),
         "heavy arrays beside the user": (dict(track_kg=2.8), {}), "mirrors 0.3 kg/m2": (dict(mirror_kg=0.3), {})}
    for name, (fix, kw) in A.items():
        z = U.draw(2000, seed, **fix)
        near = U.options(z, 1.0, 1e10, free=True, **kw); mars = U.options(z, 1.52, 1e10, free=True, **kw)
        out["attacks"][name] = {"from_AU_1GW": crossover(z, 1e9, free=True, **kw), "from_AU_10GW": crossover(z, 1e10, free=True, **kw), "from_AU_1TW": crossover(z, 1e12, free=True, **kw), "from_AU_10GW_no_mirrors": crossover(z, 1e10, 1.0, ("M",), True, **kw),
                                "from_AU_10GW_120m": crossover(z, 1e10, **kw), "from_AU_10GW_everything_at_user_10x_dearer": crossover(z, 1e10, 10.0, free=True, **kw),
                                "times_dearer_at_1AU": q(near["S"]["cost"] / U.rival(near)), "times_dearer_at_Mars": q(mars["S"]["cost"] / U.rival(mars))}
    # what decides: at Jupiter and Saturn
    rank = lambda x: np.argsort(np.argsort(x))
    out["drivers"] = {}
    for d in (1.0, 9.5):
        y = rank(o1[d]["S"]["cost"] / U.rival(o1[d]))
        c = {k: float(np.corrcoef(rank(v), y)[0, 1]) for k, v in p.items()}
        out["drivers"][f"{d:g} AU, 10 GW"] = {k: round(v, 2) for k, v in sorted(c.items(), key=lambda t: -abs(t[1]))[:6]}
    out["stability"] = {}
    for m_, sd in ((n, seed), (2 * n, seed), (n, seed + 1)):
        z = U.draw(m_, sd)
        out["stability"][f"{m_} draws, seed {sd}"] = {f"{d:g}": dict(ratio=q((o := U.options(z, d, 1e10, free=True))["S"]["cost"] / U.rival(o)), swarm=round(U.winner(o)["S"], 3)) for d in (1.0, 5.2, 9.5)}
    out["inputs"] = {k: dict(low=v[0], mode=v[1], high=v[2], source=v[3]) for k, v in U.INPUT.items()}
    return out


if __name__ == "__main__":
    dest = Path(__file__).resolve().parents[1] / "data" / "space-power-users" / "results.json"
    res = main()
    dest.write_text(json.dumps(res, indent=1) + "\n")
    print(dest, file=sys.stderr)
