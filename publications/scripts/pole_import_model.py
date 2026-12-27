"""Room for factories at a lunar pole (A-071) and what the imported share of a factory consists of (A-072). Ranges are low, middle, high; assumed unless a source is named."""
from __future__ import annotations
import numpy as np
import site_model as S
import supply_model as P

# Ross, Ruppert, Glaeser, Elvis 2021 (arXiv 2102.11766v1), table 3: time-averaged MW around the south pole, (lower, mean, upper), by height of tower in m and least share of time in light.
# Panels along every lit ridge over the full height, 0.21 kW/m2.
POWER = {20: {70: (47.1, 55.4, 63.7), 80: (16.8, 21.0, 25.1), 90: (4.36, 5.99, 7.62)},
         100: {70: (352, 458, 565), 80: (146, 221, 295), 90: (48.0, 82.9, 118)},
         500: {70: (2860, 3570, 4290), 80: (1500, 2720, 3940), 90: (599, 1510, 2420)},
         1000: {70: (7520, 8450, 9380), 80: (6050, 7420, 8800), 90: (3470, 5270, 7070)}}
FULL = 2400.0


def need_mw(size=FULL):
    """Mean MW of a factory, and t of rock a year, from the machine list and the refinery for highland rock."""
    f = S.factory("lunar pole")
    _, kw, dug = S.SITES["lunar pole"]()
    _, t = S.rng_t(S.SEED + 3)
    return (kw + t(40.0, 80.0, 200.0) * 1e6 / S.YEAR_S) * f * size / 1e3, dug * f * size


def room(height, light, seed=71):
    """Factories of 2,400 t that the light around the south pole can feed."""
    rng, t = S.rng_t(seed)
    mw = rng.triangular(*POWER[height][light], S.N) * rng.uniform(light / 100, 1.0, S.N)     # the paper does not take the dark hours of a lit place off
    use = rng.triangular(0.3, 0.6, 0.9, S.N)                                               # part of the ridges that can be built on, and not used by others
    cells = t(0.7, 1.0, 1.8)                                                               # 10% cells made on the Moon to 28% cells from Earth, against 15%
    return mw * use * cells / need_mw()[0]


def pole_with(kg_per_kw=None, extra=0.0):
    """Output at the pole when the power comes from a reactor (kg per kW drawn) or when the arrays weigh `extra` more (towers)."""
    if kg_per_kw is None:
        a, b = S.SITES["lunar pole"], S.factory("lunar pole")
        _, kw, _ = a()
        rng, t = S.rng_t(S.SEED + 3)
        p = kw + t(40.0, 80.0, 200.0) * 1e6 / S.YEAR_S
        sun = t(8.0, 16.0, 30.0)
        return 1 / (1 / b + extra * p * sun / 1e3 / 0.8)
    keep = S.SITES["mare"]
    S.SITES["mare"] = S.SITES["lunar pole"]                                                # the mare formulas with highland rock
    try:
        return S.factory("mare", night="reactor")
    finally:
        S.SITES["mare"] = keep


# ---------- imports ----------
# Per cent of the mass of each line; class A: never on site in the first decades, B: a small extra plant, C: another material from the site does it, heavier; life in years.
# Machining: average of nine machine tools, 24.9 t (EuP Lot 5, task 4, 2012, opened): controller boards 0.7%, capacitors and coils 1.6%, copper 2.1%, plastics and rubber 0.24%, 18/8 steel 24.9% (a quarter of it chromium and nickel), cast iron 57% (3% carbon).
LINES = ("refining", "casting", "rolling", "machining", "motors", "robots", "power", "halls")
Z = (0.0, 0.0, 0.0)
ITEMS = {
    "controls, chips, capacitors": ("A", 10, [(.2, .5, 1.2), (.2, .5, 1.2), (.2, .5, 1.2), (.8, 1.1, 1.8), (.8, 1.1, 2), (1.5, 3, 6), (.5, 1.2, 3), (.03, .08, .2)]),
    "plastics, rubber, insulation": ("A", 8, [(.05, .15, .4), (.1, .2, .5), (.1, .2, .5), (.15, .24, .5), (.3, .6, 1.5), (.5, 1, 2), (.2, .5, 1.5), (.05, .15, .4)]),
    "lubricants": ("A", 3, [(.02, .05, .15), (.02, .1, .3), (.1, .3, .8), (.1, .3, .8), (.05, .1, .3), (.3, .6, 1.2), (.01, .03, .1), Z]),
    "cutting tools, dies": ("A", 1, [Z, Z, (.02, .05, .15), (.05, .15, .4), (.02, .05, .15), Z, Z, Z]),
    "special electrodes": ("A", 3, [(.02, .1, .5), Z, Z, Z, Z, Z, Z, Z]),
    "bearings, precision gears": ("B", 8, [(.1, .3, .8), (.1, .3, .8), (.5, 1.5, 3), (.5, 1, 2), (.5, 1, 2), (2, 5, 10), (.05, .1, .3), (.01, .02, .05)]),
    "furnace linings": ("B", 2, [(.5, 2, 6), (.5, 2, 5), Z, Z, Z, Z, Z, Z]),
    "solar cells": ("B", 15, [Z, Z, Z, Z, Z, Z, (2, 5, 12), Z]),
    "copper": ("C", 20, [(.5, 1.5, 3), (.5, 1.5, 3), (1, 2, 4), (2, 3, 4), (2, 3, 5), (2, 4, 7), (1, 3, 6), (.1, .3, .8)]),
    "carbon, chromium, nickel": ("C", 20, [(.5, 2, 5), (1, 2, 5), (1, 2, 5), (1, 3, 7), (.5, 1, 3), (.5, 1, 3), (.1, .3, 1), (.1, .4, 1)]),
}


def imports(n=2000, seed=72):
    """{item: (per cent of a new factory, per cent of the factory a year for wear)}; and as a share of all machinery made while growing, the figure the growth models use."""
    rng = np.random.default_rng(seed)
    w, _ = P.delay(n)
    tot = sum(w[k] for k in LINES)
    f, x = P.draws(n) if n <= S.N else None
    r = P.rate(f["pole"], x["imp"], x["lead"])
    first, share = {}, {}
    for name, (_, life, rows) in ITEMS.items():
        first[name] = sum(w[k] / tot * (P.tri(rng, v, n) if v[2] else 0.0) for k, v in zip(LINES, rows))
        share[name] = first[name] * (r + max(1 / life, 1 / 20)) / (r + P.WEAR)
    return first, share


def total(d, classes):
    return sum(v for k, v in d.items() if ITEMS[k][0] in classes)
