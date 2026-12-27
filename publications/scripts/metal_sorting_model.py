"""Weight of a plant that takes metal grains out of asteroid rock (A-067; rq-2-34). kg per t of rock a year; t per (t/h)."""
from __future__ import annotations
import numpy as np
import site_model as S

HOURS = 0.85 * 8766
LUSTR = dict(kg=35.0, kg_per_h=3.0)          # Moon, sieve and magnetic drum in vacuum: NASA LuSTR 2021, Missouri S&T, aim of the project (opened)
# t of machine per t an hour, machines on sale (low, middle, high)
EARTH = {"crusher": (2.8 / 20, 2.8 / 11, 2.8 / 5), "mill": (3.4 / 2.0, 3.4 / 1.0, 3.4 / 0.5), "screen": (0.13, 0.3, 1.0), "magnet": (2.75 / 55, 0.2, 0.75), "moving and housing, on top": (1.5, 2.0, 3.0)}
# crusher 250 x 400 mm (search result); mill 0.9 x 1.8 m, 3.4 t, 0.5-2 t/h (maker's page, opened); magnet 0.8 x 1.6 m, 2.75 t, 35-55 t/h (opened), small ones heavier; screen and the last: assumed
SLOW = (1.0, 3.0, 10.0)                      # how much more machine without gravity and air; assumed


def ours():
    """What A-061 used: digging and handling of the lunar plant, 1-3 times as heavy."""
    _, t = S.rng_t(70)
    return S.GZ["rock"] / S.gz_rock() * 1e3 * t(1.0, 1.6, 3.0)


def chain(slow=SLOW, seed=67):
    _, t = S.rng_t(seed)
    x = sum(t(*v) for k, v in EARTH.items() if not k.startswith("moving")) * t(*EARTH["moving and housing, on top"])
    f = t(*slow) if isinstance(slow, tuple) else slow
    return x * f / HOURS * 1e3


def digging():
    return 0.1 * S.GZ["rock"] / S.gz_rock() * 1e3        # a tenth of the rock part of the lunar plant


METAL = {**{"H": S.METAL["stony, much metal (H)"], "LL": S.METAL["stony, little metal (LL)"]}, "L": (0.06, 0.09, 0.12)}     # L: 4.1 vol% (Vernazza table 1), ends assumed


def asteroid(kind, kg_per_t, seed=S.SEED + 1):
    """Refinery for S.factory with this sorting plant; the rest as in S.grains."""
    rng, t = S.rng_t(seed)
    dug = 1 / (t(*METAL[kind]) * rng.uniform(0.6, 0.9, S.N))
    furnace, parts = S.R.asteroid(S.N, seed)
    rest = furnace - parts["cutting"] - parts["power"]
    t(1.0, 1.6, 3.0)
    return kg_per_t / 1e3 * dug + rest, dug * t(0.02, 0.06, 0.2) * 1e9 / S.YEAR_S / 1e3 + t(1.3, 2.5, 6.0) * 1e9 / S.YEAR_S / 1e3, dug


def pole(kg_per_t=None):
    """The lunar plant; with kg_per_t the same light machines for its rock."""
    plant, kw, dug = S.SITES["lunar pole"]()
    if kg_per_t is not None:
        plant = plant - (S.GZ["rock"] / S.gz_rock() * dug) + kg_per_t / 1e3 * dug
    return np.maximum(plant, 0.02), kw, dug


def factory(kind, kg_per_t):
    return S.factory("lunar pole", ore=pole(kg_per_t)) if kind == "pole" else S.factory("stony, much metal (H)", ore=asteroid(kind, kg_per_t))
