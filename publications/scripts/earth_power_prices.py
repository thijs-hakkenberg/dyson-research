"""Prices for the routes that bring power to Earth (rq-2-37, A-023): what a kilogram in orbit costs when it is made
on Earth and launched, what is known when it is made in space, and firm ground solar on the same terms.

Extends earth_power_options.py: its physics, masses and random draws are used unchanged. New here are the prices,
the rectenna, the emitter mass and a ground yardstick in $/MWh at equal discount rate, availability and building time.
Dollars of about 2025. Screening model. Sources: publications/data/earth-power-prices/SOURCES.md.
"""
from __future__ import annotations
import numpy as np
import earth_power_options as E

HOURS = 8.766e-3            # $/W per year to $/MWh
RATE = 0.05                 # real, the same for every route
LOG = {"hw", "launch", "assembly", "emitter_kg"}

# (low, mode, high, source). The modes are judgements.
EARTH = {
    # made on Earth and launched, at the volume of a first terawatt
    "mature": {
        "hw": (280, 700, 1500, "$/kg. 280: floor of $200 (2012) in Mankins; 377-750: UK 2025 study for 2040; 830-1170: NASA 2024 modules after 1.5-2 million units; 800-1100: Starlink, analyst estimates"),
        "launch": (100, 400, 1000, "$/kg to low orbit. 1000 NASA 2024 baseline, 500 its best case, 67-233 scenarios of Aerospace Corp. 2026; low end and mode judgement"),
        "to_geo": (1.2, 1.6, 2.5, "price to GEO over price to low orbit. 1.17-1.25 electric transfer (propellant or added mass only), 1.5 UK 2025 (high elliptical orbit), 2.0 Mankins; high end assumed"),
        "assembly": (50, 250, 1000, "$/kg. 314 MMR-SPS construction; about 2300 in NASA's baseline with $1B servicers, a tenth with $100M ones; low end assumed"),
        "insurance": (0.03, 0.10, 0.15, "share of hardware and launch. 0.10 in 2040 and 0.15 in 2030, UK 2025; low end assumed"),
    },
    # what a buyer could order in 2026
    "today": {
        "hw": (800, 1500, 5000, "$/kg. Starlink 800-1100, the only mass-made spacecraft; UK 2025 first of a kind 1000-2000; US military constellation 26,000; high end assumed"),
        "launch": (900, 1600, 2700, "$/kg to low orbit. Starship contract $90M for 100-150 t (600-900), Falcon Heavy 1400, Falcon 9 2700"),
        "to_geo": (1.5, 2.0, 2.6, "as above; 2.1 Falcon Heavy to transfer orbit (57 t against 26.7 t, UK 2025); high end assumed"),
        "assembly": (300, 1000, 2300, "$/kg; 2300 NASA 2024 baseline; nothing of this size was ever assembled"),
        "insurance": (0.10, 0.15, 0.20, "UK 2025, 15% in 2030; ends assumed"),
    },
}
SHARED = {
    "rect_usd_w": (0.4, 1.7, 4.1, "$/W delivered with grid link. 0.4: UK 2025 at 8 GBP/m2 plus 0.15 GBP/W on our 220 km2 for 10 GW; 1.6 and 4.1 NASA 2024 ground segments; 1.7 MMR-SPS"),
    "emitter_kg": (1.5, 3.0, 6.0, "kg/m2 at ~1 kW of light per m2: laser amplifiers 5 kg/kW, roadmap 1 (Lubin 2016), plus optics with a goal below 1 kg/m2 that 'no current technology can meet' (Lubin 2014). No built sheet"),
    "avail": (0.94, 0.97, 0.99, "share of the time the station works, besides eclipses; assumed"),
    "build_years": (3.0, 5.0, 8.0, "7 years in NASA 2024; rest assumed"),
}
# firm solar or wind with storage, $/MWh at 95% reliability in 2025, brought to 5% for all, 20 years
def to_rate(usd_mwh, was, now=RATE, om=0.0225):
    return usd_mwh * (crf(20, now) + om) / (crf(20, was) + om)


def crf(life, i=RATE):
    return i / (1 - (1 + i) ** -np.asarray(life, float))


IRENA = {   # site: (2025, 2030, rate used by IRENA)
    "Oman": (69, 47, 0.075), "Hebei, China": (54, 37, 0.05), "Bahia, Brazil": (65, 44, 0.075), "Rajasthan, India": (79, 54, 0.075),
    "North West, South Africa": (80, 49, 0.075), "Queensland, Australia": (82, 58, 0.05), "Tabernas, Spain": (91, 58, 0.05), "Nevada, USA": (113, 77, 0.05),
    "Schleswig-Holstein, wind": (91, 73, 0.05)}
GROUND = {
    "desert": (54, 60, 70, "Hebei 54, Oman 59 at 5%, Abu Dhabi 70 (IRENA 2026)"),
    "sunny": (55, 75, 113, "Brazil 55, India 67, South Africa 68, Australia 82, Spain 91, Nevada 113, all at 5% (IRENA 2026)"),
    "weak_sun": (75, 110, 220, "northern Europe with winter covered. 91 wind and batteries in Schleswig-Holstein (IRENA); 1.32 times plain wind and solar with hydrogen turbines, 3.72 with batteries only (IEA PVPS 2026) on ~$55; mode a judgement"),
}
FIRM = (1.15, 1.35, 1.60, "cost at 99% over 95% reliability: 46/34 at the best Chinese sites (IRENA 2026); ends assumed")
# cost against 2025 in IRENA's paths. Solar: 0.68 in 2030 (0.61-0.71 over eight sites), 0.52-0.61 in 2035. Wind: 0.80 and 0.66-0.78
FALL = {2025: (1.0, 1.0), 2030: (0.68, 0.80), 2035: (0.60, 0.72)}
ARRAY_KG_KW = {"CASSIOPeiA": 1.5, "NASA RD1": 3.0, "NASA RD2": 5.0, "MMR-SPS": 9.2}


def tri(u, v, log=False):
    a, b, c = np.log(v[:3]) if log else v[:3]
    f = (b - a) / (c - a)
    x = np.where(u < f, a + np.sqrt(u * (c - a) * (b - a)), c - np.sqrt((1 - u) * (c - a) * (c - b)))
    return np.exp(x) if log else x


def draw(n=20_000, seed=1, era="mature", **fixed):
    """Draws of the old model, untouched, and of the prices. The price streams are the same for both eras."""
    p = E.draw(n, seed)
    rng = np.random.default_rng(seed + 1000)
    new = {**EARTH[era], **SHARED}
    assert set(new) & set(p) == {"emitter_kg"}             # only the emitter mass replaces an input of the old model
    for k, v in new.items():
        p[k] = tri(rng.random(n), v, k in LOG)
    for k, v in GROUND.items():
        p["g_" + k] = tri(rng.random(n), v)
    p["firm"] = tri(rng.random(n), FIRM)
    p["which"] = rng.random(n)
    for k, v in fixed.items():
        if k not in p:
            raise KeyError(k)
        p[k] = np.broadcast_to(np.asarray(v, float), (n,)).copy()
    return p


def earth_price(p):
    """$ per kg working in its orbit, made on Earth."""
    return (p["hw"] + p["launch"] * p["to_geo"]) * (1 + p["insurance"]) + p["assembly"]


def space(name, p, price=None, film_usd=None, rate=RATE, mass=1.0):
    """One space route. price: $ per kg in orbit for everything; film_usd: $/m2 of film instead of a price per kg."""
    r = E.route(name, p)
    joint = p["track_kg"] if name == "geo_tracking" else 1.0
    a = p["avail"]
    film = p["film_kg"] * joint / r["w_per_m2"] * mass / a
    plant = (r["kg_per_w"] * mass / a - film)
    price = earth_price(p) if price is None else price
    film_cost = film * price if film_usd is None else film_usd * joint / r["w_per_m2"] / a
    plant_cost = plant * price
    rect = p["rect_usd_w"] / a
    idc = (1 + rate) ** (p["build_years"] / 2)
    yearly = (film_cost * (crf(p["film_life"], rate) + p["om_space"]) + (plant_cost + rect) * (crf(p["plant_life"], rate) + p["om_space"])
              + (idc - 1) * (film_cost * crf(p["film_life"], rate) + (plant_cost + rect) * crf(p["plant_life"], rate)))
    fixed = rect * (idc * crf(p["plant_life"], rate) + p["om_space"]) / HOURS
    slope = (film * (idc * crf(p["film_life"], rate) + p["om_space"]) + plant * (idc * crf(p["plant_life"], rate) + p["om_space"])) / HOURS
    return dict(usd_per_w=(film_cost + plant_cost + rect), usd_per_mwh=yearly / HOURS, kg_per_kw=(film + plant) * 1e3,
                fixed=fixed, slope=slope)          # $/MWh = fixed + slope * price per kg, if film is priced per kg


def ground(p, year=2025, rate=RATE, firm=True):
    """$/MWh and the $/W it stands for, at 99% reliability (95% with firm=False)."""
    k = to_rate(1.0, RATE, rate) * (p["firm"] if firm else 1.0)
    out = {c: p["g_" + c] * k * FALL[year][c == "weak_sun"] for c in GROUND}
    out["ordinary"] = np.where(p["which"] < 0.5, out["sunny"], out["weak_sun"])     # half sunny, half weak sun: a convention
    return {c: dict(usd_per_mwh=v, usd_per_w=v * HOURS / (crf(20, rate) + 0.0225)) for c, v in out.items()}


def tie_price(s, g):
    """$/kg in orbit, all in, at which a space route costs the same per MWh as the ground."""
    return (g["usd_per_mwh"] - s["fixed"]) / s["slope"]


def tie_launch(p, s, g):
    """$/kg to low orbit at which it ties, with the drawn hardware and assembly. Below zero: not even free launch is enough."""
    return ((tie_price(s, g) - p["assembly"]) / (1 + p["insurance"]) - p["hw"]) / p["to_geo"]


def made_in_space(factory_usd_kg, output_per_kg_year, life=10.0, om=0.05, earth_share=0.05, earth=1500.0):
    """What it takes, not a forecast: $ per kg of product from the price of the factory and its yearly output per kg of itself."""
    return (1 - earth_share) * factory_usd_kg * (crf(life) + om) / output_per_kg_year + earth_share * earth
