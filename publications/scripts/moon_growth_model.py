"""Twelfth batch: a factory on the mare that stops at night (A-074), landers for the pole (A-075), extra plants for linings, bearings and cells (A-076).
Tonnes, years. Ranges are low, middle, high; assumed unless a source is named."""
from __future__ import annotations
import numpy as np
import machine_list_model as L
import pole_import_model as Q
import site_model as S
import supply_model as P

NIGHT_H, CYCLE = 354.4, 12.37                 # hours of dark (29.53 days / 2); cycles a year
BATTERY, HEAT = (0.15, 0.20, 0.40), 0.40      # kWh per kg (as in A-061); GJ given off by a tonne of molten rock that freezes, about the heat of fusion of basalt


def night(way, seed=74, size=2400.0, restart=(1.0, 3.0, 10.0), hold=(0.03, 0.10, 0.25), warm=(0.01, 0.03, 0.10)):
    """kg per kg a year on the mare, and t added for the night per factory of `size` t.
    restart: days to melt frozen furnaces again. hold: power to keep a closed furnace hot over its mean working power. warm: kW per t of machinery to keep it from the cold."""
    out, r, raw = L.draws(S.N, 14)
    frame = 1 / (r * raw)
    plant, kw, _ = S.SITES["mare"]()
    _, t0 = S.rng_t(S.SEED + 3)
    works = raw - out["refining rock to metal and glass"] - out["mining and hauling"] - out["power and radiators"]
    wkw = t0(40.0, 80.0, 200.0) * 1e6 / S.YEAR_S
    sun = t0(8.0, 16.0, 30.0)
    rng, t = S.rng_t(seed)
    lit = rng.uniform(0.44, 0.50, S.N)
    days = t(*restart)
    furn = np.clip(lit - days / 29.53, 0.02, None) if way == "freeze" else lit                 # furnaces: refinery and foundry
    cast = out["melting and casting"]
    mach = (plant * S.GZ["duty"] + cast * 0.85) / furn + (works - cast) * 0.85 / lit            # t of machine per t a year
    power = (kw / furn + wkw / lit) * sun / 1e3
    keep = t(*warm) * (mach * frame)                                                       # kW per t a year
    hot = 0.0 if way == "freeze" else t(*hold) * kw / lit                                   # while it runs a furnace draws its yearly mean over `lit`
    if way == "battery":
        extra = (hot + keep) * NIGHT_H / t(*BATTERY) / 1e3 + (hot + keep) * NIGHT_H / 354.4 * sun / 1e3
    elif way in ("melt", "freeze"):                                                         # molten rock that freezes gives the heat, no reactor; its box weighs a tenth of the rock, assumed
        extra = (hot + keep) * NIGHT_H * 3.6e-3 / HEAT * 0.1
    else:                                                                                 # a small reactor
        extra = (hot + keep) * t(*S.REACTOR) / 1e3
    f = 1 / ((mach + power) * frame + extra)
    return f, extra * f * size, (hot + keep) * f * size                                       # output, t added, kW at night


# ---------- landers ----------
G0 = 9.80665
SHIP = dict(dry=(85.0, 100.0, 130.0), pay=(50.0, 100.0, 150.0), isp=380.0, tank=1500.0)          # Wikipedia, Starship: 85-100 t empty, 380 s, 1,500 t of propellant; 100 t to the lunar surface (HLS). Ends of payload and dry assumed
DV = dict(down=(5.8, 6.0, 6.3), up=(2.6, 2.8, 3.0))                                             # km/s: low orbit to the surface; surface back to Earth, braked by air
TANKER, LOSS = (100.0, 130.0, 200.0), (1.05, 1.15, 1.4)                                       # t of propellant per tanker flight; boil-off and transfer
OXYGEN = 1170 / 1500
PRICE = (10e6, 40e6, 100e6)                                                                 # $ per launch: 100-1,000 $/kg of A-023 at 100 t
SHIP_USD = (30e6, 60e6, 150e6)


def lander(n=20_000, seed=75):
    """Per way: launches per landing, t of propellant, $ per t at the pole."""
    rng = np.random.default_rng(seed)
    t = lambda v: P.tri(rng, v, n)
    dry, pay, tank, loss = t(SHIP["dry"]), t(SHIP["pay"]), t(TANKER), t(LOSS)
    down, up = (np.exp(rng.triangular(*DV[k], n) * 1e3 / (G0 * SHIP["isp"])) for k in ("down", "up"))
    price, ship = t(PRICE), t(SHIP_USD)
    back = dry * (up - 1)                                                                 # propellant to fly home empty
    res = {}
    for k, carried, lost in (("ship stays on the Moon", 0.0, 1.0), ("comes back, all from Earth", back, 0.1), ("comes back, oxygen from the pole", back * (1 - OXYGEN), 0.1)):
        prop = (dry + pay + carried) * (down - 1)
        launches = 1 + prop * loss / tank
        res[k] = dict(launches=launches, propellant=prop, fits=prop <= SHIP["tank"], usd_t=(launches * price + lost * ship) / pay, pay=pay, steel=dry * (lost == 1.0))
    return res


def shipments(imp, first=2400.0, years=10, n=2000, seed=70):
    """t to the pole in each year while a site grows at the rate of A-070; imp: share of all machinery made that comes from Earth."""
    w, d = P.delay(n, seed)
    r = P.rate_lines(w, d)
    y = np.arange(years)
    m = first * np.exp(np.outer(r, y))
    grown = m * (np.exp(r)[:, None] - 1) * (1 + P.WEAR / r[:, None])                              # made in the year: growth and wear
    return imp * grown, m, r


# ---------- extra plants ----------
# weight per t a year of product; smallest plant, t. Sources seen in search results: brick press of 2.5 t for 1,000 small bricks an hour; ring grinders 2.5-11 t, centreless grinders 8-17 t, superfinishers 2.6-4 t each.
PLANTS = {
    "furnace linings": dict(item="furnace linings", per=(0.1, 0.3, 1.0), least=(8.0, 20.0, 50.0), gj=(5.0, 10.0, 30.0)),            # crusher, mixer, press, kiln
    "bearings, precision gears": dict(item="bearings, precision gears", per=(0.5, 1.5, 4.0), least=(30.0, 60.0, 120.0), gj=(10.0, 30.0, 80.0)),   # 8 to 12 grinders, hardening furnace, ball mill, measuring
    "solar cells": dict(item="solar cells", per=(2.0, 6.0, 20.0), least=(20.0, 60.0, 200.0), gj=(200.0, 600.0, 2000.0)),            # purer silicon, vacuum chambers, cover glass
}


def extra(sites=1, n=2000, seed=76):
    """Per plant for `sites` factories of 2,400 t that share one: per cent of the factories' mass, t of imports saved a year per t of plant."""
    rng = np.random.default_rng(seed)
    f, x = P.draws(n)
    _, share = Q.imports(n)
    made = f["pole"] * 2400.0 * P.SHARE * sites
    res = {}
    for k, v in PLANTS.items():
        t = made * share[v["item"]] / 100
        sun = t * P.tri(rng, v["gj"], n) * 1e9 / S.YEAR_S / 1e3 * 16.0 / 0.8 / 1e3
        mass = (np.maximum(t * P.tri(rng, v["per"], n), P.tri(rng, v["least"], n)) + sun) * 1.5              # hall and control on top, as FRAME
        res[k] = dict(needed=t, mass=mass, percent=100 * mass / 2400.0 / sites, saved=t / mass)
    return res


def growth(plants, sites=1, n=2000, seed=76):
    """Growth a year with these extra plants made on site; the others imported (class A always)."""
    f, x = P.draws(n)
    _, share = Q.imports(n)
    e = extra(sites, n, seed)
    imp = (Q.total(share, "A") + sum(share[v["item"]] for k, v in PLANTS.items() if k not in plants)) / 100
    load = sum(e[k]["percent"] for k in plants) / 100 if plants else 0.0
    return P.rate(f["pole"] / (1 + load), imp, x["lead"]), imp
