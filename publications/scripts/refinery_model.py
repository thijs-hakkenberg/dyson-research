"""Weight of a refinery per tonne of usable metal a year, Moon and asteroid (A-058; rq-2-34), and big plants brought to our size (A-059; rq-2-38).
Ranges are low, middle, high of a log-triangular draw; assumed unless a source is named."""
from __future__ import annotations
import numpy as np
import machine_list_model as L
import material_demand_model as M

GZ = dict(plant=6.776, alloy=25.0, oxygen=23.9)                 # t, t/yr: Guerrero-Gonzalez & Zabel 2023 (abstract): digging, power, radiators inside
O_PER = dict(Fe=16 / 55.85, Si=32 / 28.09, Al=48 / 53.96)       # t oxygen freed per t metal
ROCK = {"highland": dict(Fe=(0.04, 0.05, 0.06), Al=(0.12, 0.14, 0.15), Si=0.21), "mare": dict(Fe=(0.11, 0.13, 0.15), Al=(0.05, 0.07, 0.08), Si=0.21)}
SIZE = 2000.0                                                   # t of metal a year, one factory


def alloy():
    """Silicon and iron in the 25 t, from the oxygen that came off."""
    si = (GZ["oxygen"] - O_PER["Fe"] * GZ["alloy"]) / (O_PER["Si"] - O_PER["Fe"])
    return dict(Si=si, Fe=GZ["alloy"] - si)


def moon(rock="highland", target="iron", n=20_000, seed=16, grow=True):
    """t of plant per t a year. target: iron (nothing else reduced), iron+aluminium (all reduced, silicon not counted), alloy (as published)."""
    rng = np.random.default_rng(seed)
    t = lambda *v: M.tri(rng.random(n), *v, True)
    share, keep = rng.uniform(0.3, 0.7, n), rng.uniform(0.75, 0.95, n)
    fe, al, exponent = t(*ROCK[rock]["Fe"]), t(*ROCK[rock]["Al"]), rng.uniform(0.8, 1.0, n)
    harder = t(1.0, 1.4, 2.5)                                   # aluminium needs more heat and a second cell
    dug = alloy()["Si"] / 0.21 / 0.85                           # t of rock a year behind the 25 t
    per_rock, per_oxygen = share * GZ["plant"] / dug, (1 - share) * GZ["plant"] / GZ["oxygen"]
    if target == "alloy":
        x = np.full(n, GZ["plant"] / GZ["alloy"])
    elif target == "iron":
        x = per_rock / (fe * keep) + per_oxygen * O_PER["Fe"]
    else:
        ox = fe * O_PER["Fe"] + al * O_PER["Al"] + 0.21 * O_PER["Si"]
        x = (per_rock + per_oxygen * ox * keep) * harder / ((fe + al) * keep)
    return x * (np.maximum(SIZE / GZ["alloy"], 1) ** (exponent - 1) if grow else 1)


def asteroid(n=20_000, seed=17):
    """Nickel-iron cut up, melted and cleaned. Furnace: 15.2 t for 500 kg a heat (ALD VIM70, seen in a catalogue), 2-8 heats a day; power equipment 4.5 t for 1 t an hour (a maker's page)."""
    rng = np.random.default_rng(seed)
    t = lambda *v: M.tri(rng.random(n), *v, True)
    furnace = 15.2 / (0.5 * t(2.0, 4.0, 8.0) * 330)
    power = t(1.3, 2.5, 6.0) * 1e9 / (8766 * 3600) * t(8.0, 16.0, 30.0) / 1e3 / 1e3      # MJ/kg -> t per t a year
    cutting, cleaning = t(0.02, 0.06, 0.25), t(0.005, 0.02, 0.10)                         # assumed, no source
    parts = dict(furnace=furnace, power=power, cutting=cutting, cleaning=cleaning)
    return sum(parts.values()), parts


def factory(refinery, n=20_000, seed=14):
    """Output of the A-056 list with this refinery. Mining and 70% of the power line leave the list: they are inside the refinery."""
    out, r, raw = L.draws(n, seed)
    frame = 1 / (r * raw)
    rest = raw - out["refining rock to metal and glass"] - out["mining and hauling"] - 0.7 * out["power and radiators"]
    return 1 / ((rest + refinery) * frame), rest * frame


GENEVA = dict(standing=36_000.0, output=2.2e6)                  # tons: Daily Herald 13 June 2005 (opened); capacity from the 10-K for 2000 (search result)


def at_our_size(n=20_000, seed=18, size=SIZE):
    rng = np.random.default_rng(seed)
    return GENEVA["standing"] / GENEVA["output"] * (size / (GENEVA["output"] * 0.907)) ** (rng.uniform(0.65, 0.8, n) - 1)
