"""Where the first factory stands, and how large it is (A-061, A-062; rq-2-34, rq-1-44). Tonnes, years.
Ranges are low, middle, high of a log-triangular draw; assumed unless a source is named. GZ: Guerrero-Gonzalez and Zabel 2023, table 2, plant of 25 t of
iron-silicon a year from highland rock, 75% of the time in light."""
from __future__ import annotations
import numpy as np
import machine_list_model as L
import material_demand_model as M
import refinery_model as R

GZ = dict(rock=0.132 + 0.616 + 0.684, reactor=2.144 + 0.491, energy=0.050 + 0.060 + 0.274 + 0.082, arrays=2.242, kw=311.34, duty=0.75, metal=25.0, oxygen=23.9, feo=0.06)
FE = 55.85 / 71.85                                              # t of iron per t of FeO
N, SEED = 20_000, 61
SUN = 7.2                                                       # kg per kW, arrays of GZ (after Brophy)
ROCKS = {"highland": (0.05, 0.06, 0.07), "mare": (0.14, 0.17, 0.19)}              # FeO by weight: GZ after Stoeser (6 and 17%); ends assumed
METAL = {"stony, much metal (H)": (0.13, 0.172, 0.20), "stony, little metal (LL)": (0.02, 0.044, 0.06)}   # metal grains by weight: 8.4 and 2 vol% (Vernazza 2015 table 1), densities 7.8 and 3.45; ends assumed
YEAR_S = 3.156e7


def rng_t(seed):
    rng = np.random.default_rng(seed)
    return rng, lambda *v: M.tri(rng.random(N), *v, True)


def gz_rock():
    """t of rock a year in the plant of GZ, from the iron in its alloy (all FeO reduced)."""
    return R.alloy()["Fe"] / (GZ["feo"] * FE)


def moon(rock, seed=SEED):
    """Iron alone: t of plant per t a year without arrays, and kW per t a year (mean over the year, while running). No gain from size."""
    rng, t = rng_t(seed)
    dug = 1 / (t(*ROCKS[rock]) * FE * rng.uniform(0.75, 0.95, N))                     # t of rock per t of iron
    gj_alloy = GZ["kw"] * GZ["duty"] * YEAR_S / 1e6 / GZ["metal"]                       # GJ per t of alloy
    gj = dug * t(1.6, 2.2, 4.0) + t(8.0, 12.0, 25.0)                                    # heating and melting the rock 1.6 GJ/t, losses on top; reduction of iron 7.4 GJ/t, losses on top
    e = gj / gj_alloy / GZ["metal"]                                                   # share of the energy of the whole GZ plant, per t of iron
    r = dug / gz_rock()
    w = rng.random(N)                                                                 # the reactor follows the rock or the energy: not known
    plant = GZ["rock"] * r + GZ["reactor"] * (w * r + (1 - w) * e) + GZ["energy"] * e
    return plant * rng.uniform(0.9, 1.0, N), gj * 1e9 / YEAR_S / 1e3, dug              # 0-10% gain from size: "almost imperceptible" (GZ)


def grains(kind, seed=SEED + 1):
    """Metal grains taken out of loose rock with a magnet, then melted. No gravity: handling 1-3 times as heavy, assumed."""
    rng, t = rng_t(seed)
    dug = 1 / (t(*METAL[kind]) * rng.uniform(0.6, 0.9, N))
    furnace, parts = R.asteroid(N, seed)
    rest = furnace - parts["cutting"] - parts["power"]
    return GZ["rock"] / gz_rock() * dug * t(1.0, 1.6, 3.0) + rest, dug * t(0.02, 0.06, 0.2) * 1e9 / YEAR_S / 1e3 + t(1.3, 2.5, 6.0) * 1e9 / YEAR_S / 1e3, dug     # crushing and moving 20-200 MJ per t of rock


def solid(seed=SEED + 2):
    x, parts = R.asteroid(N, seed)
    _, t = rng_t(seed)
    return x - parts["power"], t(1.3, 2.5, 6.0) * 1e9 / YEAR_S / 1e3, np.ones(N)


SITES = {"lunar pole": lambda: moon("highland"), "mare": lambda: moon("mare"), "metal asteroid": solid, **{k: (lambda k=k: grains(k)) for k in METAL}}
REACTOR, CABLE_KV = (30.0, 80.0, 150.0), (300.0, 500.0, 1000.0)    # kg per kW. 250 for the 40 kW design of NASA (10 t), 150 its target (6 t); lower for megawatts, assumed


def cable(kv, km=2500.0, loss=0.10):
    """kg per kW of an aluminium line there and back, bare, on the ground of the Moon. Mass per kW does not depend on the power."""
    length = 2 * km * 1e3
    return 2.65e-8 * length**2 / (loss * (kv * 1e3) ** 2) * 2700 * 1e3


def factory(site, night="best", ore=None, seed=14):
    """kg of machinery per kg of factory a year at this site, for the draws of the list A-056. ore: replaces the refinery (plant, kW, dug)."""
    out, r, raw = L.draws(N, seed)
    frame = 1 / (r * raw)
    plant, kw, _ = ore or SITES[site]()
    rng, t = rng_t(SEED + 3)
    works = raw - out["refining rock to metal and glass"] - out["mining and hauling"] - out["power and radiators"]
    works_kw = t(40.0, 80.0, 200.0) * 1e6 / YEAR_S                                       # as in the list
    au = {"metal asteroid": (1.3, 2.0, 2.8)}.get(site, (0.95, 1.05, 1.25)) if site not in ("lunar pole", "mare") else (1.0, 1.0001, 1.0002)
    sun = t(8.0, 16.0, 30.0) * t(*au) ** 2                                              # kg per kW with radiators
    P = kw + works_kw
    def total(duty, power):                                                               # everything stands still outside `duty`; the list counts machines that run 85% of the time, GZ 75%; P is a mean over the year
        return 1 / ((works * 0.85 + plant * GZ["duty"] + P * power / 1e3) / duty * frame)
    if site == "lunar pole":
        res = {"arrays": total(rng.uniform(0.75, 0.90, N), sun)}
    elif site == "mare":
        res = {"stands still at night": total(rng.uniform(0.44, 0.5, N), sun), "reactor": total(np.full(N, 0.85), t(*REACTOR) + 5.0),
               "batteries": total(np.full(N, 0.85), 2.2 * sun + 354 / t(0.15, 0.2, 0.4)), "line around the Moon": total(np.full(N, 0.85), sun * 2.0 / 0.9 + cable(t(*CABLE_KV)))}
    else:
        res = {"arrays": total(np.full(N, 0.85), sun)}
    if night == "all":
        return res
    best = max(res, key=lambda k: np.median(res[k]))
    return res[best if night == "best" else night]


def with_haul(f, share, t_per_t):
    """Output left when a share of every copy is carried by machines that weigh t_per_t per t a year."""
    return 1 / (1 / f + share * t_per_t)


def tug(load=225.0, dry=54.0, years=4.5):
    """t of tug per t a year brought in regular service (A-046)."""
    return dry * years / load


# ---------- size (A-062) ----------
POWER = {"works": (0.65, 0.80), "refinery": (0.95, 1.0), "modules": (0.90, 1.0), "power": (0.95, 1.0), "digging": (1.0, 1.1)}


def by_size(size, base=2400.0, seed=14, site="lunar pole", refinery=None):
    """kg per kg a year of a site of `size` t against one of `base` t."""
    out, r, raw = L.draws(N, seed)
    frame = 1 / (r * raw)
    rng, t = rng_t(SEED + 4)
    plant, kw, dug = SITES[site]()
    dig = GZ["rock"] / gz_rock() * dug * 0.1 if site in ("lunar pole", "mare") else 0 * dug                      # digging alone is a tenth of the rock part (GZ)
    ref = plant - dig
    works = out["melting and casting"] + out["rolling, forging, sheet, wire"]
    mod = out["machining and assembly"] + out["motors, cables, controls"] + out["robots in place of people"]
    pw = (kw + t(40.0, 80.0, 200.0) * 1e6 / YEAR_S) * t(8.0, 16.0, 30.0) / 1e3 * {"metal asteroid": 4.0, "lunar pole": 1.0}.get(site, 1.1)    # distance from the Sun
    e = {k: rng.uniform(*v, N) for k, v in POWER.items()}
    if refinery is not None:
        e["refinery"] = np.full(N, refinery)
    s = size / base
    tot = lambda s: works * s ** (e["works"] - 1) + ref * s ** (e["refinery"] - 1) + mod * s ** (e["modules"] - 1) + pw * s ** (e["power"] - 1) + dig * s ** (e["digging"] - 1)
    f0, g = 1 / (tot(1.0) * frame), tot(1.0)
    for _ in range(40):                                                                    # powers count output, not mass: the output that this mass gives
        g = tot(s * tot(1.0) / g)
    return f0, 1 / (g * frame), dict(works=works / tot(1.0), refinery=ref / tot(1.0), modules=mod / tot(1.0), power=pw / tot(1.0), digging=dig / tot(1.0))


def years_to(total, sites, start=12_000.0, copies=False, share=0.9, closure=0.94, life=20.0, spares=0.06, loss=0.0, f=None, base=2400.0, dt=0.05):
    """Years from `start` to `total` t. sites: number of sites that grow (None: always factories of `base` t). copies: a copy works when it is finished.
    f(size) -> kg per kg a year, a number. loss: chance a year that a site is lost, taken as a mean drain."""
    m, t = start, 0.0
    while m < total and t < 200:
        size = base if sites is None else max(m / sites, base)
        out = f(size) * share / closure * (np.log(2) if copies else 1.0) - 1 / life - spares - loss
        m, t = m * np.exp(out * dt), t + dt
    return t
