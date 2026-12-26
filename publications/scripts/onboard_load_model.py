"""A computing array in orbit against a data centre on the ground with firm power (A-048; rq-1-11, rq-2-37).

Cost per W of computing load kept working for a year, both sides with the same computers, life, interest and year.
Masses of array and radiator come from physics; prices of hardware from earth_power_prices.py.
Dollars of about 2025. Screening model. Sources: publications/data/onboard-load/SOURCES.md.
"""
from __future__ import annotations
import numpy as np
import earth_power_prices as P

S0, SIGMA, MU, RE, J2 = 1361.0, 5.670374e-8, 3.986004e14, 6.378137e6, 1.08263e-3
RATE, W_YR = 0.05, 8.766e-3                 # $/MWh times W_YR = $ per W-year
crf, tri = P.crf, P.tri

# (low, mode, high, source). Modes are judgements unless one value is named.
INPUT = {
    # both sides
    "it": (20.0, 26.0, 32.0, "$/W of computers and network. 26.1 Epoch AI 2026; 25.6 Forethought 2026; 32 SemiAnalysis 2026 (30.5 kW set); low end assumed"),
    "it_life": (4.0, 5.0, 6.0, "yr. 5 in Epoch, Forethought, SemiAnalysis; ends assumed"),
    "fail": (0.03, 0.06, 0.09, "share of computers a year that needs a hand. 3-6% SemiAnalysis; ~9% Forethought from Meta's 54 days"),
    # ground
    "building": (9.0, 11.4, 15.0, "$/W. 11.4 Epoch (Turner & Townsend, liquid cooled); 12-15 SemiAnalysis with grid; low end from KPMG's European build plus equipment (10-12), rounded down"),
    "building_life": (12.0, 15.0, 20.0, "yr. 14 Epoch, 15 SemiAnalysis, 20 Forethought"),
    "pue": (1.08, 1.14, 1.35, "power in over power to computers. 1.14 Epoch (LBNL), 1.35 SemiAnalysis; low end: best operators 7-10% (Forethought)"),
    "ground_om": (0.20, 0.33, 0.50, "$ per W-year. 0.33 Epoch: upkeep, labour, tax, land, substation, water; ends assumed"),
    "repair": (0.4, 0.6, 1.0, "price of a replaced computer over its first price; assumed"),
    # space: power
    "overhead": (1.08, 1.17, 1.25, "power made over power to computers: conversion, pumps, radio. 1.25 Turyshev 2026, 1.2 AI1 (210 kW for 175); low end assumed"),
    "array_w": (195.0, 250.0, 300.0, "W/m2 new, conversion included. 196 Starlink V3 class (50.4 kW, 257 m2), 250 AI1, 370 a proposal; high end assumed"),
    "array_kg": (0.6, 1.2, 2.2, "kg/m2 with structure. 2.16 Starlink V3 class, 1.19 stripped silicon (Forethought); 0.5 whole panel is a proposal (Gaalema 2026)"),
    "array_fade": (0.01, 0.03, 0.08, "a year. <1% Mach33 for dawn-dusk, 8% Forethought for plain silicon"),
    # space: heat
    "rad_t": (300.0, 330.0, 360.0, "K. 298-318 Forethought, 350 Turyshev, 365 claimed for AI1"),
    "rad_kg": (2.4, 5.0, 8.0, "kg/m2 of panel with loops and puncture tolerance. 2.4-3.6 Forethought, 5 in 2-10 Turyshev"),
    "rad_view": (0.75, 0.85, 0.95, "share of the view that is cold sky after array and neighbours; 0.85 Turyshev; ends assumed"),
    # space: the rest, kg per kW of computing
    "boards": (2.0, 5.0, 11.0, "computers as flown. A ground rack weighs ~12 kg/kW (search summary only); lighter ones assumed"),
    "shield": (0.5, 2.0, 5.0, "10 mm aluminium (Suncatcher) is 27 kg/m2; at 0.02-0.18 m2 per kW; area assumed"),
    "bus": (2.0, 4.0, 10.0, "structure, steering, propulsion, links, small battery. Turyshev puts all fixed mass at 5-30 kg/kW; split assumed"),
    "early_loss": (0.02, 0.05, 0.10, "launch failures and early deaths, computers included; UK 2025 uses 10% insurance; ends assumed"),
    "lost_sats": (0.005, 0.02, 0.06, "whole satellites a year, on top of computers. Turyshev uses 10-20% for nodes; assumed lower"),
    "up": (0.95, 0.98, 0.995, "share of time not lost to radiation upsets. 0.95 SemiAnalysis, 0.99998 claimed by Mach33; middle assumed"),
    "space_ops": (0.05, 0.25, 0.70, "$ per W-year for control and ground links. 1.64 now and ~0.7 by 2035 SemiAnalysis; low end assumed"),
    "to_sso": (1.0, 1.15, 1.4, "price per kg to the dawn-dusk orbit over low orbit; assumed"),
}
LOG = {"array_kg", "rad_kg", "boards", "shield", "bus", "space_ops", "lost_sats"}
LAUNCH = {2026: (1400, 1600, 3250), 2030: (400, 750, 1600), 2035: (100, 200, 700), 2040: (24, 150, 300)}
FLOOR = 20.0                 # $/kg, the lowest middle case found for 2040 (18 internal, 24 ticket: Mach33)
POWER = {                    # other ground power, $/MWh (low, mode, high)
    "grid": (50, 83, 150, "83 Epoch, US industry; 150 'already clear' in big US markets (SemiAnalysis); low end assumed"),
    "gas_on_site": (110, 140, 170, "SemiAnalysis, behind the meter, no wait"),
}


def draw(n=20_000, seed=1, era="mature", **fixed):
    """Prices of hardware and firm ground power are the draws of earth_power_prices; the rest is new."""
    q = P.draw(n, seed, era)
    p = {"hw": q["hw"], "to_geo": q["to_geo"], "_q": q}
    rng = np.random.default_rng(seed + 4800)
    for k, v in INPUT.items():
        p[k] = tri(rng.random(n), v, k in LOG)
    for k, v in POWER.items():
        p["p_" + k] = tri(rng.random(n), v)
    p["u_launch"] = rng.random(n)
    for k, v in fixed.items():
        if k not in p:
            raise KeyError(k)
        p[k] = np.broadcast_to(np.asarray(v, float), (n,)).copy()
    return p


def launch(p, year):
    return tri(p["u_launch"], LAUNCH[year], True)


def pv(decay, life, rate=RATE):
    """Present value of 1 a year that shrinks by `decay` a year, over `life` years."""
    k = np.log1p(rate) - np.log1p(-np.asarray(decay, float))
    return -np.expm1(-k * life) / k * np.log1p(rate) / rate          # equals 1/crf when decay = 0


# --- heat and sunlight ---------------------------------------------------------------------------------------------------

def earth_view(h):
    """View factor from one face of a plate edge-on to the ground towards a sphere (vertical plate)."""
    H = 1 + h / RE
    s = np.sqrt(H * H - 1)
    return (np.arctan(1 / s) - s / H**2) / np.pi


def radiator_w(p, h=600e3, eps=0.90, alpha=0.20, earth_ir=239.0, albedo=60.0):
    """Net W per m2 of panel, both faces, edge-on to the Sun and to the ground. alpha is for worn white paint (assumed);
    albedo light is weak above the twilight line (assumed 60 W/m2 of the ground below)."""
    heat = 2 * earth_view(h) * (eps * earth_ir + alpha * albedo)
    return 2 * eps * p["rad_view"] * SIGMA * p["rad_t"] ** 4 - heat


def sso_inclination(h):
    a = RE + h
    return np.arccos(-(2 * np.pi / (365.2422 * 86400)) / (1.5 * np.sqrt(MU / a**3) * J2 * (RE / a) ** 2))


def sunlit(h, kind="dawn_dusk", days=366):
    """Share of the year in sunlight and longest shadow in minutes, cylinder shadow, true Sun."""
    d = np.arange(days)
    M = np.radians(357.5 + 0.98560028 * d)                 # day 0 near 1 January
    lam = np.radians(280.46 + 0.98564736 * d) + np.radians(1.915) * np.sin(M)
    ob = np.radians(23.44)
    sun = np.array([np.cos(lam), np.cos(ob) * np.sin(lam), np.sin(ob) * np.sin(lam)])
    a = RE + h
    if kind == "dawn_dusk":
        inc = sso_inclination(h)
        node = np.radians(280.46 + 0.98564736 * d) + np.pi / 2       # follows the mean Sun, 18:00 node
        normal = np.array([np.sin(inc) * np.sin(node), -np.sin(inc) * np.cos(node), np.cos(inc) * np.ones(days)])
    else:
        normal = np.array([np.zeros(days), np.zeros(days), np.ones(days)])          # over the equator
    beta = np.arcsin(np.abs((sun * normal).sum(0)))
    c = np.sqrt(1 - (RE / a) ** 2) / np.cos(beta)
    dark = np.where(c < 1, np.arccos(np.minimum(c, 1)) / np.pi, 0.0)
    return float(1 - dark.mean()), float(dark.max() * 2 * np.pi * np.sqrt(a**3 / MU) / 60)


ORBIT = {   # height, sunlight, price of the trip (key), array fade a year added, glass kg/m2 added, shield factor, delay
    "dawn_dusk_600": dict(h=600e3, kind="dawn_dusk", trip="to_sso", fade=0.0, glass=0.0, shield=1.0),
    "dawn_dusk_1400": dict(h=1400e3, kind="dawn_dusk", trip="to_sso", fade=0.01, glass=0.7, shield=2.5),
    "geostationary": dict(h=35786e3, kind="equator", trip="to_geo", fade=0.02, glass=1.4, shield=1.5),
    "sun_earth_L1": dict(h=1.5e9, kind=None, trip="to_geo", fade=0.01, glass=0.7, shield=1.5),
}


# --- the two machines ---------------------------------------------------------------------------------------------------

def mass(p, orbit="dawn_dusk_600"):
    """kg per W of computing load at the start, by part."""
    o = ORBIT[orbit]
    fade = p["array_fade"] + o["fade"]
    gone = p["fail"] + p["lost_sats"]
    over = np.maximum(1.0, ((1 - p["fail"]) / (1 - fade)) ** p["it_life"])      # only the surviving computers need power
    area = p["overhead"] / p["array_w"] * over
    heat = p["overhead"] / radiator_w(p, o["h"])
    m = dict(array=area * (p["array_kg"] + o["glass"]), radiator=heat * p["rad_kg"],
             boards=p["boards"] / 1e3, shield=p["shield"] * o["shield"] / 1e3, bus=p["bus"] / 1e3)
    m["total"] = sum(m.values())
    m["array_m2"], m["rad_m2"], m["gone"] = area, heat, gone
    return m


_SUN = {}


def space(p, usd_kg, orbit="dawn_dusk_600", rate=RATE, scale=1.0, life=None):
    """usd_kg: price to low orbit. scale: factor on all mass. Results in $ per W-year of computing that works."""
    o, m = ORBIT[orbit], mass(p, orbit)
    if orbit not in _SUN:
        _SUN[orbit] = 1.0 if o["kind"] is None else sunlit(o["h"], o["kind"])[0]
    life = p["it_life"] if life is None else life
    trip = usd_kg * p[o["trip"]]
    kg = m["total"] * scale
    bought = (m["total"] - m["boards"]) * scale * p["hw"]                       # the boards are paid with the computers
    k = (1 + p["early_loss"]) * (1 + rate) ** 0.5                               # a year from paying to working
    work = pv(m["gone"], life, rate) * p["up"] * _SUN[orbit]
    dim = pv(0.0, life, rate) / work
    infra = (bought + kg * trip) * k / work + p["space_ops"] * dim
    it = p["it"] * k / work
    slope = kg * p[o["trip"]] * k / work
    return dict(infra=infra, it=it, total=infra + it, hardware=bought * k / work, launch=kg * trip * k / work, ops=p["space_ops"] * dim,
                kg_per_kw=kg * 1e3, usd_per_w=bought + kg * trip, slope=slope, keeps=work / pv(0.0, life, rate))


def ground(p, power="own_firm", year=2035, rate=RATE, building=1.0, life=None):
    """power: own_firm (solar, wind, storage in a sunny country), desert, weak_sun, grid, gas_on_site or a number in $/MWh."""
    names = {"own_firm": "sunny", "desert": "desert", "weak_sun": "weak_sun"}
    if power in names:
        price = P.ground(p["_q"], year, rate)[names[power]]["usd_per_mwh"]
    elif isinstance(power, str):
        price = p["p_" + power]
    else:
        price = power
    life = p["it_life"] if life is None else life
    b = p["building"] * building * (1 + rate) * crf(p["building_life"], rate)              # two years of building
    energy = price * p["pue"] * W_YR
    infra = b + energy + p["ground_om"]
    it = p["it"] * ((1 + rate) ** 0.5 / pv(0.0, life, rate) + p["fail"] * p["repair"])
    return dict(infra=infra, it=it, total=infra + it, building=b, energy=energy, om=p["ground_om"] * np.ones_like(b))


def tie_launch(s0, g, key="total"):
    """$/kg to low orbit at which the two cost the same; s0 is space() at a launch price of zero. Below zero: free launch is not enough."""
    return (g[key] - s0[key]) / s0["slope"]


def tie_hardware(p, usd_kg, g, **kw):
    """$ per kg of flight hardware at which space ties at a given launch price."""
    a, b = space(dict(p, hw=np.zeros_like(p["hw"])), usd_kg, **kw), space(dict(p, hw=np.ones_like(p["hw"])), usd_kg, **kw)
    return (g["total"] - a["total"]) / (b["total"] - a["total"])


# --- room in the orbits -------------------------------------------------------------------------------------------------

def shell_gw(h_low, h_high, step, gap, kw_each):
    """Satellites in stacked rings that all lie near the twilight plane: one ring per `step` of height, one satellite per `gap`."""
    rings = np.arange(h_low, h_high + 1e-6, step)
    n = (2 * np.pi * (RE + rings) / gap).sum()
    return dict(rings=len(rings), satellites=float(n), gw=float(n * kw_each / 1e6))


def ring_gw(gap, kw_each, h=35786e3):
    n = 2 * np.pi * (RE + h) / gap
    return dict(satellites=float(n), gw=float(n * kw_each / 1e6))


def fleet(gw, p, tonnes=100.0):
    """What a standing fleet asks every year."""
    m = mass(p)
    kt = gw * 1e9 * m["total"] / 1e6 / p["it_life"]
    return dict(kt_a_year=kt, launches=kt * 1e3 / tonnes, film_km2=gw * 1e9 * m["array_m2"] / 1e6,
                collectors_worth=gw * 1e9 * m["array_m2"] / 50_000.0)
