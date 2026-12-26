"""What are the lunar mass drivers for, and when? (A-013; rq-1-53, rq-1-50, rq-2-32)

Three parts, each usable alone:
  demand()      tonnes a year by phase and material, for the laser route, geostationary arrays, or no power to Earth
  closure()     share of that mass the Moon or a carbon-rich asteroid can supply by composition
  routes()      $ per kg in high orbit against yearly tonnes: Earth, lunar mass driver, lunar rocket; asteroid() from phase0_chain_model

Screening model. INPUT holds triangular ranges (low, mode, high) with a source; "assumed" means judgement. All masses in tonnes,
money in constant dollars of about 2025. Every route pays its plant, transport and upkeep, delivers the same tonnes in the same years,
and sees the same draw of launch price. Sources are listed in publications/data/material-demand/SUMMARY.md.
"""
from __future__ import annotations
import numpy as np

RATE = 0.05
GD = "General Dynamics for NASA 1979"
METZGER = "Metzger 2023, table A-1"
INPUT = {
    # one collector of 50,000 m2 (gives the plan's 31 t, 23-44)
    "film_kg": (0.085, 0.20, 0.50, "kg/m2, as in earth_power_options.py; mode assumed"),
    "emitter_kg": (0.8, 1.5, 4.0, "kg/m2 over 11,310 m2, assumed; the values behind the plan's 31 t"),
    "bus_t": (0.5, 1.5, 4.0, "t, assumed (steering_swarm_model.py)"),
    "life": (10.0, 20.0, 25.0, "yr, consensus"),
    # size and pace
    "units_1tw": (460e3, 740e3, 1150e3, "collectors for 1 TW at 0.81 AU: plan, 435,000-940,000 x 1.17, as P10-P90"),
    "relay_mt_tw": (6.5, 12.0, 20.0, "Mt of relays per TW; plan 12 (8-17) as P10-P90"),
    "array_kg_kw": (6.5, 11.0, 20.0, "geostationary arrays, earth_power_prices.py: 11.6 (8.0-16.5) as P10-P90"),
    "p1_first": (3.0, 4.0, 5.0, "yr for the first 100 collectors, content.ts"),
    "p1_rest": (7.0, 9.5, 12.0, "yr for the next 900, content.ts"),
    "p2_build": (20.0, 35.0, 60.0, "yr to build Phase 2: 16-34 in swarm_buildup_model.py, 50-100 in content.ts; mode assumed"),
    "p1_other": (600.0, 1500.0, 3000.0, "t: node 120-450 (bom-1-4), 50 robots, 20 tugs, spares; assumed"),
    "pilot_gw": (0.01, 0.03, 0.1, "pilot power station of Phase 1, 10-100 MW (plan)"),
    # Earth
    "launch": (100.0, 400.0, 1000.0, "$/kg to low orbit, volume prices, A-023; today 900-2,700"),
    "to_high": (1.2, 1.6, 2.5, "price in high orbit over price to low orbit (A-023, geostationary; taken for Earth-Moon L2 too)"),
    "insurance": (0.03, 0.10, 0.15, "A-023"),
    "stock_usd": (3.0, 8.0, 30.0, "$/kg of aluminium, steel, glass or silicon sheet on Earth, assumed"),
    "hw": (280.0, 700.0, 1500.0, "$/kg of finished space hardware made on Earth in volume, A-023"),
    # lunar plant
    "plant": (0.10, 0.25, 0.80, "t of plant with power per t a year of refined stock. 0.23 oxygen plant with reactor (Eagle, in ICES-2021-147); 0.05-0.1 for ice (" + METZGER + "); high end assumed"),
    "fab": (23e3, 40e3, 61e3, "$/kg to build lunar equipment at the size of a first plant of 25 t, " + METZGER),
    "dev": (50e3, 90e3, 150e3, "$/kg to develop it, same table, without the outlier of 1.9 million"),
    "learn": (0.75, 0.80, 0.90, "cost per doubling of plant mass beyond 25 t; 0.75-0.80 Metzger 2023; high end assumed"),
    "dev_exp": (0.3, 0.5, 0.7, "development cost grows with plant mass to this power, assumed"),
    "land": (6.0, 10.0, 16.0, "price per kg landed on the Moon over price to low orbit; 12 refuelling flights per trip to GEO in NASA OTPS 2024; range assumed"),
    "upkeep": (0.03, 0.06, 0.15, "spares a year as share of plant; 2.6-3.9% with exchangeable modules, 28% without (Metzger 2023); mode assumed"),
    "ops": (20e6, 50e6, 150e6, "$ a year for 500 t a year, grows with output^0.6; 50 is the baseline of " + METZGER + "; 10-158 in the studies"),
    "plant_life": (10.0, 15.0, 25.0, "yr; 10-14 in " + METZGER + "; high end assumed"),
    # mass driver
    "cap": (8760.0, 17500.0, 31500.0, "t a year per driver, bom-1-5 (GPT low, plan, Gemini)"),
    "driver_t": (300.0, 600.0, 2000.0, "t landed per driver: 250-314 (NASA study of the 1970s; " + GD + "), 500-2,000 of imported conductor (bom-1-5)"),
    "moon_kg_kw": (5.0, 20.0, 60.0, "power on the Moon: 5 kg/kW (" + GD + "); rest assumed"),
    "driver_eff": (0.45, 0.70, 0.85, "bom-1-5"),
    "catcher": (2e9, 5e9, 15e9, "$ per 35,000 t a year, bom-1-9 (order of magnitude)"),
    # rocket from the Moon to high orbit
    "h2": (0.15, 0.20, 0.28, "kg of hydrogen from Earth per kg of cargo: 2.55 km/s at 450 s, lander back empty, oxygen six times hydrogen; range assumed"),
    "trips": (10.0, 50.0, 100.0, "flights per lander of $250M and 30 t of cargo (Paper 05)"),
    "o2_plant": (0.0, 0.5, 1.0, "share of the oxygen that is not already a by-product of making metal, assumed"),
    # finishing in space
    "factory": (0.45, 1.5, 5.0, "t of factory with power per t a year of finished mass. 0.45: " + GD + ", 46,000 t for 102,000 t a year; 5: 2,400 t for 2,900 m2 of film a day (bom-2-3)"),
    "import_usd": (1.0, 2.0, 4.0, "price per kg of the imported part (electronics) over average hardware, assumed"),
    "extra_mass": (1.0, 1.15, 1.8, "kg made in space per kg of the Earth design; 1.08-1.15 in the 1979 and 1985 studies; high end assumed for thin film on glass"),
}
LOG = {"film_kg", "emitter_kg", "bus_t", "units_1tw", "relay_mt_tw", "array_kg_kw", "p1_other", "pilot_gw", "launch", "stock_usd", "hw", "plant", "fab", "dev",
       "cap", "driver_t", "moon_kg_kw", "ops", "catcher", "factory", "import_usd", "trips"}
AREA, SHEET = 5e4, np.pi / 4 * 120.0**2
CLASSES = ("polymer", "glass", "cells", "metal", "electronics", "propellant")
# shares of mass by class, all assumed; drawn as a Dirichlet around these
MADE_OF = {
    "film": (0.45, 0.00, 0.10, 0.35, 0.10, 0.0),
    "emitter": (0.05, 0.15, 0.00, 0.25, 0.55, 0.0),
    "bus": (0.10, 0.00, 0.00, 0.45, 0.35, 0.10),
    "station": (0.20, 0.00, 0.05, 0.50, 0.25, 0.0),        # relay or array: transmitter, radiators, receiver
    "other": (0.15, 0.00, 0.05, 0.50, 0.20, 0.10),
}
TIGHT = 40.0
# share of each class that a source can supply by composition: (low, mode, high), assumed from the elements each class needs
MOON_NOW = dict(polymer=(0, 0, 0.001), glass=(0.85, 0.95, 1), cells=(0, 0, 0.001), metal=(0.6, 0.8, 0.95), electronics=(0, 0, 0.001), propellant=(0, 0, 0.001))
MOON_NEW = dict(polymer=(0.6, 0.85, 0.95), glass=(0.85, 0.95, 1), cells=(0.5, 0.85, 0.95), metal=(0.7, 0.9, 0.97), electronics=(0, 0.05, 0.15), propellant=(0, 0.8, 1.0))
ROCK_NEW = dict(polymer=(0.6, 0.9, 0.97), glass=(0.85, 0.95, 1), cells=(0.5, 0.85, 0.95), metal=(0.7, 0.9, 0.97), electronics=(0, 0.05, 0.15), propellant=(0, 0.8, 1.0))
# mass fractions. Soil: highland oxides (Apollo, in arXiv 2609.06496), volatiles Crawford 2014 table 1. CI: Orgueil, Lodders 2019
SOIL = dict(O=0.449, Si=0.213, Al=0.1295, Fe=0.0513, Ca=0.1047, Mg=0.0421, Ti=0.0050, C=124e-6, H=46e-6, N=81e-6)
CI = dict(O=0.459, Si=0.107, Al=0.0084, Fe=0.185, Ca=0.0091, Mg=0.0954, Ti=0.00045, C=0.0348, H=0.0197, N=0.00295)
POLYIMIDE = dict(C=0.691, H=0.0264, N=0.0733, O=0.2093)        # C22H10N2O5


def tri(u, lo, mo, hi, log=False):
    a, b, c = np.log([lo, mo, hi]) if log else (lo, mo, hi)
    f = (b - a) / (c - a)
    x = np.where(u < f, a + np.sqrt(u * (c - a) * (b - a)), c - np.sqrt((1 - u) * (c - a) * (c - b)))
    return np.exp(x) if log else x


def draw(n=20_000, seed=1, **fixed):
    rng = np.random.default_rng(seed)
    p = {k: tri(rng.random(n), *v[:3], k in LOG) for k, v in INPUT.items()}
    for part, s in MADE_OF.items():                            # shares, one stream per part
        g = rng.gamma(np.maximum(np.array(s) * TIGHT, 1e-9)[:, None], 1.0, (len(s), n))
        p["is_" + part] = g / g.sum(0)
    for name, t in (("moon_now", MOON_NOW), ("moon_new", MOON_NEW), ("rock_new", ROCK_NEW)):
        r2 = np.random.default_rng(seed + 77)                  # the same luck for every source
        p[name] = np.array([tri(r2.random(n), *t[c]) for c in CLASSES])
    for k, v in fixed.items():
        if k not in p:
            raise KeyError(k)
        p[k] = np.broadcast_to(np.asarray(v, float), p[k].shape).copy()
    p["n"] = n
    return p


# ---------- demand ----------
def unit(p, beam=True):
    """t per collector, by class. beam=False leaves out the laser sheet: power used where it is made."""
    parts = dict(film=p["film_kg"] * AREA / 1e3, emitter=p["emitter_kg"] * SHEET / 1e3 * beam, bus=p["bus_t"])
    return sum(m * p["is_" + k] for k, m in parts.items())


def station(p, t):
    """A relay or array of t tonnes, by class: half thin film (receiver or cells), half transmitter and radiators; the split is assumed."""
    return 0.5 * t * p["is_film"] + 0.5 * t * p["is_station"]


def demand(case, p, size, beam=True):
    """Tonnes by class: Phase 1 total, Phase 1 yearly peak, Phase 2 total and yearly at the end of the build-up.

    case A: size in TW through relays; B: size in TW of arrays; C: size in collectors, no power to Earth."""
    one = unit(p, beam)
    other = p["p1_other"] * p["is_other"]
    pilot = {"A": station(p, p["pilot_gw"] * 1e3 * p["relay_mt_tw"]), "B": station(p, p["pilot_gw"] * 1e3 * p["array_kg_kw"]), "C": 0 * one}[case]
    p1 = 1000 * one + other + pilot
    peak1 = (900 * one + pilot) / p["p1_rest"]
    if case == "A":
        stock = size * p["units_1tw"] * one
        plant = station(p, size * p["relay_mt_tw"] * 1e6)
    elif case == "B":
        stock, plant = 0 * one, station(p, size * p["array_kg_kw"] * 1e6)
    else:
        stock, plant = size * one, 0 * one
    T, L = p["p2_build"], p["life"]
    # steady building over T years; collectors wear out from the start, stations not within Phase 2 (in the drivers' disfavour)
    worn = stock * np.maximum(T - L, 0) / T
    first = (stock + plant) / T                                # new mass a year
    end = first + stock / T * (T > L)                          # and, after one lifetime, the oldest are replaced at the rate they were built
    return dict(p1=p1, p1_year=peak1, p2=stock + plant + worn, p2_first=first, p2_year=end)


def closure(mass, share):
    """Share of the mass that a source can supply."""
    return (mass * share).sum(0) / mass.sum(0)


def soil_for(element_need, source):
    """t of raw soil per t of product for its scarcest element, and which one it is. Perfect extraction."""
    r = {e: f / source[e] for e, f in element_need.items()}
    k = max(r, key=r.get)
    return r[k], k


# ---------- cost ----------
def crf(life, i=RATE):
    return i / (1 - (1 + i) ** -np.asarray(life, float)) if i else 1 / np.asarray(life, float)


def equipment(p, tonnes, to_site, life=None, rate=RATE):
    """$ a year for equipment of this mass: development, building with learning, transport, three years of building time, spares."""
    m = np.maximum(tonnes, 1e-6)
    fab = np.maximum(p["fab"] * np.maximum(m / 25, 0.2) ** np.log2(p["learn"]), 1000.0)
    dev = p["dev"] * 25e3 * (m / 25) ** p["dev_exp"]
    copy = (fab + to_site) * m * 1e3
    return (dev + copy) * (1 + rate) ** 1.5 * crf(p["plant_life"] if life is None else life, rate) + p["upkeep"] * copy


def earth_stock(p):
    return (p["stock_usd"] + p["launch"] * p["to_high"]) * (1 + p["insurance"])


def lunar_stock(p, q, how="driver", rate=RATE):
    """$ per kg of refined stock in high orbit at q tonnes a year, thrown by as many drivers as q needs, or flown by rocket."""
    land = p["launch"] * p["land"]
    plant = p["plant"] * q
    ops = p["ops"] * (q / 500) ** 0.6
    kg = q * 1e3
    if how == "rocket":
        plant = plant + 0.23 * 6 * p["h2"] * p["o2_plant"] * q
        extra = p["h2"] * land * kg + 250e6 / (30e3 * p["trips"]) * kg
        return (equipment(p, plant, land, rate=rate) + ops + extra) / kg
    k = np.ceil(q / p["cap"])
    power_kw = q * 1e3 * 0.5 * 2400.0**2 / p["driver_eff"] / 3.156e7 / 1e3
    drv = k * p["driver_t"] + power_kw * p["moon_kg_kw"] / 1e3
    catch = p["catcher"] * np.maximum(q / 35e3, 0.5) ** 0.7
    return (equipment(p, plant + drv, land, rate=rate) + ops + catch * ((1 + rate) ** 1.5 * crf(p["plant_life"], rate) + p["upkeep"])) / kg


def campaign(p, q, ramp=10.0, years=25):
    """Second method, every year written out: cost of the lunar route over that of Earth stock for the same deliveries. Building takes three years,
    the plant is sized for q tonnes a year from the start, and deliveries grow to q over `ramp` years (0: at once)."""
    land = p["launch"] * p["land"]
    power = q * 1e3 * 0.5 * 2400.0**2 / p["driver_eff"] / 3.156e7 / 1e3
    mass = p["plant"] * q + np.ceil(q / p["cap"]) * p["driver_t"] + power * p["moon_kg_kw"] / 1e3
    fab = np.maximum(p["fab"] * np.maximum(mass / 25, 0.2) ** np.log2(p["learn"]), 1000.0)
    copy = (fab + land) * mass * 1e3 + p["catcher"] * np.maximum(q / 35e3, 0.5) ** 0.7
    first = copy + p["dev"] * 25e3 * (mass / 25) ** p["dev_exp"]
    moon = sum(first / 3 * (1 + RATE) ** (t - 0.5) for t in (1, 2, 3))
    earth = 0.0
    for t in range(years):
        f = (1 + RATE) ** -(t + 0.5) * (t < p["plant_life"])
        out = min(1.0, (t + 0.5) / ramp) if ramp else 1.0
        moon = moon + (p["upkeep"] * copy + p["ops"] * (q * out / 500) ** 0.6) * f
        earth = earth + q * out * 1e3 * earth_stock(p) * f
    return moon / earth


def earth_finished(p):
    return (p["hw"] + p["launch"] * p["to_high"]) * (1 + p["insurance"])


def space_finished(p, q, share, how="driver", rate=RATE):
    """$ per kg (of the Earth design) of finished collector mass at q tonnes a year; `share` of it from lunar stock, the rest from Earth."""
    made = q * share * p["extra_mass"]
    raw = lunar_stock(p, made, how, rate)
    high = p["launch"] * p["to_high"]
    factory = equipment(p, p["factory"] * made, high, rate=rate) + p["ops"] * (made / 500) ** 0.6
    imported = (p["hw"] * p["import_usd"] + high) * (1 + p["insurance"])
    return share * p["extra_mass"] * raw + factory / (q * 1e3) + (1 - share) * imported


Q = np.logspace(2, 8, 121)              # t a year


def break_even(p, cost, earth, grid=Q):
    """Smallest yearly tonnage from which the route stays cheaper than Earth; inf if never within the grid."""
    win = np.array([cost(q) < earth for q in grid])            # grid x draws
    stays = np.logical_and.accumulate(win[::-1], 0)[::-1]
    return np.where(stays.any(0), grid[stays.argmax(0)], np.inf)


def ramped_break_even(p, grid=Q[::3], ramp=10.0):
    return break_even(p, lambda q: campaign(p, q, ramp), 1.0, grid)


def asteroid(product=(1000, 1300), launch=640.0, years=20, scale=0.7, n=5000):
    """Iron-nickel at Sun-Earth L1 with the best settings of phase0_chain_model (20 years, 300 t loads, 3,000-3,500 s, flybys), undiscounted.
    That model holds plant, robots and node at the size for 1,150 t a year, so they are scaled here with output^scale, both price and mass."""
    from phase0_chain_model import ChainSettings, load_bom, simulate, sample_lines, Settings
    bom = load_bom()
    r = simulate(bom, ChainSettings(n=n, product_t_per_yr=product, ops_years=(years, years), launch_price_per_kg=(launch, launch), trajectory="optimised",
                                    replacements=True, isp_s=(3000, 3500), payload_t=(250, 300), leg_cap=5.0))
    s = (np.mean(product) / 1150) ** scale - 1
    b = sum(float(np.median(sample_lines(bom, Settings(n=2000))[k][1])) for k in ("bom-0-2", "bom-0-3", "bom-0-5", "bom-0-13", "bom-0-14"))
    add = 1.65 * s * (b + 540e3 * launch) / (r["delivered_kt"]["P50"] * 1e6)
    c = r["per_kg_0B_with_contingency"]
    return {k: c[k] + add for k in ("P10", "P50", "P90")}


def pct(x, d=None):
    v = np.percentile(x, [10, 50, 90], method="nearest" if not np.isfinite(x).all() else "linear")
    return [None if not np.isfinite(i) else (float(i) if d is None else round(float(i), d)) for i in v]
