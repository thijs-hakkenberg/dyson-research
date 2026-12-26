"""How long from Phase 2 to a real share of the Sun, and what sets the pace? (A-050; rq-2-38, rq-1-49, rq-2-30)

Factories at the source of material copy themselves, then make collectors; collectors wear out and are replaced. The pace is limited by
  copying      output per mass of factory a year, wear of factories, delay from rock to working machine
  heat         a planet must shed the waste heat of mining and launching (Mercury, Moon); asteroids hardly have this limit
  material     what the source holds, and how much of it is usable
Also: hits between collectors at a given share, Earth's sunlight, scarce elements, parts from Earth.

Screening model. INPUT holds triangular ranges (low, mode, high) with a source; "assumed" means judgement. SI units, time in years.
Every source sees the same draws. Sources are listed in publications/data/one-percent/SUMMARY.md.
"""
from __future__ import annotations
import numpy as np

AU, YR, SB = 1.496e11, 3.156e7, 5.67e-8
L_SUN = 3.828e26
R_SWARM = 0.81                       # AU, plan
UNIT = 5e4                           # m2, plan
V_EARTH = 29.78                      # km/s
INPUT = {
    "wear": (0.03, 0.07, 0.15, "share of factory mass replaced a year; 0.02-0.10 lost (bom-2-3), more for wear, assumed"),
    "delay": (0.3, 1.0, 3.0, "yr from rock to working machine at the source, assumed; 5 yr to a working collector in Armstrong & Sandberg 2013"),
    "seed_t": (12e3, 1e6, 6.2e6, "t of factories at the start: five of 2,400 t to 2,600 (plan); mode assumed"),
    "life": (10.0, 20.0, 25.0, "yr, collector life, consensus; no test behind it (A-017)"),
    "recycle": (0.5, 0.8, 0.95, "share of worn collectors and machines used again, assumed"),
    "usable": (0.3, 0.5, 0.7, "share of rock that ends in the product, assumed; 0.5 in Armstrong & Sandberg 2013"),
    "eff": (0.45, 0.70, 0.90, "mass driver, bom-1-5 0.45-0.85; high end raised in its favour"),
    "receive": (0.60, 0.80, 0.90, "beamed power to electricity on the ground, assumed"),
    "mine": (0.02, 0.1, 0.5, "MJ of heat per kg of rock dug and loaded; rock is ground and refined in space, for every source; assumed"),
    "carry": (0.0, 0.25, 0.6, "MJ of heat per kg that leaves with the rock: 0.84 kJ/kg K x 0-700 K; assumed"),
    "power_part": (0.05, 0.10, 0.25, "share of factory mass that is its solar power at 1 AU; grows with distance squared; assumed"),
    "refine": (20.0, 50.0, 100.0, "MJ of heat per kg refined, if done on the planet; aluminium takes about 80 (Shubov 2021); range assumed"),
    "rad_share": (0.05, 0.20, 0.50, "share of the planet covered with radiators, assumed"),
    "rad_K": (500.0, 750.0, 1000.0, "K, their temperature, assumed"),
    "isp_kms": (20.0, 40.0, 60.0, "km/s, exhaust speed of electric thrust with oxygen from the rock, assumed"),
}
# escape speed km/s, direct launch to 0.81 AU km/s, slow spiral to 0.81 AU km/s, surface m2, mass kg, share of it that may be used (assumed)
SOURCES = {
    "belt": dict(esc=0.51, direct=5.88, spiral=15.2, sun=2.77, area=5.05e12, mass=2.394e21, reach=0.8),       # 4.008e-4 Earth masses, Pitjeva & Pitjev 2018;
    # area: Ceres, Vesta, Pallas and Hygiea only (939, 525, 511, 433 km), which hold about 60% of the mass; escape speed of Ceres
    "Mercury": dict(esc=4.25, direct=8.90, spiral=14.78, sun=0.387, area=7.48e13, mass=3.301e23, reach=0.5),
    "Moon": dict(esc=2.78, direct=3.21, spiral=3.31, sun=1.0, area=3.79e13, mass=7.346e22, reach=0.05),   # esc with the Earth's pull at its distance
}
# log-normal: median and P10-P90 of publications/data/factory-fleet (A-015), kg or m2 a year per kg of factory at real uptime
RATES = {
    "machine": (0.66, 0.34, 1.25, "machinery; assumed there, no measured value (rq-2-38)"),
    "film_m2": (0.33, 0.17, 0.58, "collector without laser sheet: 0.08 (0.04-0.14) kg at 0.24 kg/m2; ground solar lines, scaled"),
}
SHEET_SLOWS = 0.69                    # with laser sheet: 0.14 kg at 0.62 kg/m2 = 0.23 m2 (A-015: 1.45 times the factory time)
DESIGNS = {"as planned, with laser sheet": 0.62, "without laser sheet": 0.25, "bare thin film": 0.085}   # kg/m2


def draw(n, seed=50, **fixed):
    rng = np.random.default_rng(seed)
    p = {k: rng.triangular(*v[:3], n) for k, v in INPUT.items()}
    for k, (mid, lo, hi, _) in RATES.items():
        p[k] = mid * np.exp(rng.standard_normal(n) * np.log(hi / lo) / 2.563)
    p["seed_t"] = np.exp(rng.triangular(*np.log(INPUT["seed_t"][:3]), n))
    for k, v in fixed.items():
        p[k] = np.full(n, float(v))
    return p


def swarm_area(share, r=R_SWARM):
    return share * 4 * np.pi * (r * AU) ** 2


def paced(p, T):
    """The same draws with factories that double in T years at 1 AU (number or array): machinery output is what that pace asks for."""
    k = np.log(2) / T
    return {**p, "machine": (k + p["wear"]) * np.exp(k * p["delay"])}


def far(p, src):
    """Factory mass against one at 1 AU."""
    return 1 + p["power_part"] * (SOURCES[src]["sun"] ** 2 - 1)


def collectors_out(p, src, areal):
    """kg of collector a year per kg of factory."""
    return p["film_m2"] * (SHEET_SLOWS if areal > 0.5 else 1.0) * areal / far(p, src)


def output(p, src):
    """kg of machinery a year per kg of factory. Factories stand near the source; their solar panels grow with distance squared."""
    return p["machine"] / far(p, src)


def growth_rate(p, src="Moon"):
    """k with k = P exp(-k delay) - wear: all output goes into copies, which start work after the delay."""
    P = output(p, src)
    lo, hi = -np.ones_like(P), P.copy()
    for _ in range(60):
        m = (lo + hi) / 2
        up = P * np.exp(-m * p["delay"]) - p["wear"] > m
        lo, hi = np.where(up, m, lo), np.where(up, hi, m)
    return (lo + hi) / 2


def heat_per_kg(p, src, direct=False, refine_there=False):
    """J of heat left on the planet per kg that ends in the product, and kg launched per kg of product."""
    s = SOURCES[src]
    e = (s["direct" if direct else "esc"] * 1e3) ** 2 / 2
    prop = np.exp((0 if direct else s["spiral"]) / p["isp_kms"])      # propellant for the spiral, taken from the oxygen of the rock
    lifted = prop if refine_there else np.maximum(prop, 1 / p["usable"])   # raw rock: its waste serves as propellant
    h = e * (1 / p["eff"] - 1) + e / p["eff"] * (1 / p["receive"] - 1)
    dug = np.maximum(1 / p["usable"], lifted) * p["mine"] * 1e6
    return np.maximum(lifted * (h - p["carry"] * 1e6) + dug + (p["refine"] * 1e6 if refine_there else 0), 0), lifted


def max_rate(p, src, **kw):
    """kg of product a year at which the planet can still shed its heat (inf if the rock carries it all away)."""
    s = SOURCES[src]
    heat = min((heat_per_kg(p, src, refine_there=r, **kw)[0] for r in (False, True)), key=lambda x: float(np.median(x)))
    return p["rad_share"] * s["area"] * 0.85 * SB * p["rad_K"] ** 4 * YR / np.maximum(heat, 1e-3)


def years_to(share, src, p, areal=0.62, dt=0.5, horizon=3000, seeds=1.0, heat=True, fleets=(1.0, 0.3, 0.1, 0.03), r_swarm=R_SWARM, **kw):
    """Best of several fleet sizes per draw: a large fleet is quicker, a small one leaves more rock for collectors."""
    best = None
    for f in fleets:
        r = _years(share, src, p, areal, dt, horizon, seeds, heat, f, r_swarm, **kw)
        if best is None:
            best = r
            continue
        better = (r["years"] < best["years"]) | (np.isinf(best["years"]) & (r["reached"] > best["reached"]))
        best = {k: np.where(better, r[k], best[k]) for k in r}
    return best


def most_held(src, p, areal, r_swarm=R_SWARM, **kw):
    """Largest share of the Sun a source can keep up, in closed form: losses not above the flow the heat allows, and rock enough for swarm and fleet."""
    P, Pc = output(p, src), collectors_out(p, src, areal)
    fleet = 1 / (p["life"] * Pc * np.maximum(1 - p["wear"] / P, 1e-6))              # kg of factory per kg of swarm, for wear alone
    lost = (1 / p["life"] + p["wear"] * fleet) * (1 - p["recycle"])
    heat = max_rate(p, src, **kw) / lost
    rock = SOURCES[src]["mass"] * SOURCES[src]["reach"] * p["usable"] / (1 + fleet)
    return dict(share=np.minimum(heat, rock) / (swarm_area(1.0, r_swarm) * areal), by_heat=heat < rock, fleet=fleet)


def _years(share, src, p, areal, dt, horizon, seeds, heat, fleet, r_swarm, **kw):
    """Years until the swarm stands; limit (0 copying, 1 heat, 2 rock); largest swarm reached as part of the goal; factories; rock used."""
    M = swarm_area(share, r_swarm) * areal
    P, k = output(p, src), growth_rate(p, src)
    cap = max_rate(p, src, **kw) if heat else np.full_like(P, np.inf)
    store = SOURCES[src]["mass"] * SOURCES[src]["reach"] * p["usable"]
    # quickest: stop copying when factories weigh k/P of the swarm; never fewer than wear of swarm and factories asks for
    Pc = collectors_out(p, src, areal)
    keep = np.clip(p["wear"] / P, 0, 1)                                # share of the fleet's time that keeps the fleet itself
    want = np.maximum(fleet * M * np.clip(k, 0, None) / Pc, 1.3 * M / p["life"] / np.maximum(Pc * (1 - keep), 1e-6))
    F, C = p["seed_t"] * 1e3 * seeds, np.zeros_like(P)
    used, done, best, peak = np.zeros_like(P), np.full_like(P, np.inf), np.zeros_like(P), F.copy()
    hot = np.zeros_like(P, bool)
    for i in range(int(horizon / dt)):
        old = (C / p["life"] + p["wear"] * F) * p["recycle"]           # worn collectors and machines come back as feed
        left = used < store
        feed = np.where(left, cap, 0.0) + old
        most = np.maximum(store - used, 0) / dt + old
        room = (F < want) & (k > 0) & (Pc * F * (1 - keep) + p["wear"] * F < feed)     # no more factories than the rock flow can feed
        ask = np.where(room, P * F, (Pc * (1 - keep) + p["wear"]) * F)
        out = np.minimum(np.minimum(ask, feed), most)
        hot |= (ask >= feed) & left & np.isinf(done)
        fed = out / np.maximum(ask, 1e-30)
        make = np.where(room, 0.0, np.maximum(out - p["wear"] * F, 0))
        live = np.isinf(done)
        used = used + dt * np.where(live, np.maximum(out - old, 0), 0)
        C = np.where(live, np.maximum(C + dt * (make - C / p["life"]), 0), C)
        F = np.where(room & live, np.minimum(F * np.exp(k * dt * fed), want), F)
        best, peak = np.maximum(best, C / M), np.maximum(peak, F)
        done = np.where(live & (C >= M), (i + 1) * dt, done)
        if np.all(np.isfinite(done)):
            break
    limit = np.where(used >= store, 2, np.where(hot, 1, 0))
    return dict(years=done, limit=limit, reached=np.minimum(best, 1), factories=peak, rock=used / p["usable"])


def energy_check(areal=0.62, make_mj=1000.0, r=R_SWARM, cell=0.20, src="Mercury", launch_eff=0.7, link=0.10):
    """Days in which a collector earns back the energy of making and lifting it. make_mj per kg assumed (aluminium 80, solar modules more)."""
    power = 1361 / r**2 * cell / areal                                # W per kg of collector
    lift = (SOURCES[src]["direct"] * 1e3) ** 2 / 2 / launch_eff / link
    return dict(W_per_kg=power, days=(make_mj * 1e6 + lift) / power / 86400, lift_MJ=lift / 1e6)


def surface_K(watt, area):
    """Mean temperature of a body that has to shed this much heat."""
    return (watt / area / SB) ** 0.25


# ── hits between collectors, and Earth's sunlight ──
def hit_years(share, r=R_SWARM):
    """Years between hits for one unit nobody steers, in a swarm of evenly spread random orbits (Lacki 2025: orbit time over covered share,
    scaled from his table: 0.16 orbits at a share of 1)."""
    return 0.16 * r**1.5 / share


def dead_time_allowed(share, fail=0.05, limit=1e-4):
    """Days within which a dead unit must be gone, so that hits per working unit stay below the limit a year."""
    return limit * hit_years(share) / fail * 365.25


def flat_ring_share(half_angle_deg):
    """Largest share a band of this half height can catch with nobody behind another."""
    return np.sin(np.radians(half_angle_deg))


def earth_dimming(share, incl_deg, n=2_000_000, seed=1, r=R_SWARM, belt=0.4):
    """Share of sunlight taken from Earth by units on circles of one tilt with random nodes, counted near the ecliptic (Monte Carlo)."""
    rng = np.random.default_rng(seed)
    sinb = np.sin(np.radians(incl_deg)) * np.sin(rng.uniform(0, 2 * np.pi, n))
    near = np.abs(sinb) < np.sin(np.radians(belt))
    return share * near.mean() / np.sin(np.radians(belt))


def edge_on_time(r=R_SWARM):
    """Share of the time a unit in the ecliptic stands between Sun and Earth: it can turn edge-on or let go of its light then."""
    sun, earth = 6.957e8, 6.371e6
    x = r                                                              # cone from the Sun's disc to the Earth's
    half = (sun * (1 - x) + earth * x) / (r * AU)
    return 2 * half / (2 * np.pi)


def scarce(share=0.01, cell=0.20):
    """kg needed against kg in the source, for the design as drawn. Contents by mass."""
    a = swarm_area(share)
    gw = share * L_SUN * cell / 1e9
    need = {"indium (CIGS cells, 10-30 t/GW)": 10e3 * gw, "carbon (polymer film, 0.12 kg/m2)": 0.12 * 0.69 * a, "silicon (5 um cell)": 5e-6 * 2330 * a}
    have = {  # content x mass of the whole body
        "indium (CIGS cells, 10-30 t/GW)": {"belt": 80e-9, "Mercury": 80e-9, "Moon": 80e-9},          # assumed: at most the share in carbon-rich meteorites
        "carbon (polymer film, 0.12 kg/m2)": {"belt": 0.02, "Mercury": 0.014, "Moon": 124e-6},        # belt assumed; Mercury surface 1.4 +- 0.9 % (Nittler 2019)
        "silicon (5 um cell)": {"belt": 0.15, "Mercury": 0.08, "Moon": 0.20},                          # assumed, whole body
    }
    return {k: dict(need_kg=need[k], **{s: need[k] / (have[k][s] * SOURCES[s]["mass"]) for s in SOURCES}) for k in need}


def closure_needed(share=0.01, areal=0.62, from_earth_t=1e9, years=100):
    """Largest share of mass that may come from Earth at this yearly launch total."""
    return from_earth_t * 1e3 * years / (swarm_area(share) * areal)
