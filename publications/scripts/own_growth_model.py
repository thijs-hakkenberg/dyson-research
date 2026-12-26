"""How fast could an industry grow that makes nothing but its own machines? From official US tables (A-053; rq-2-38, rq-2-34)

K = years of machine stock behind one dollar of new machines, over the whole chain of suppliers. Growth g solves (g + d) exp(g L) K = 1 with wear d and
delay L; the doubling time is ln 2 / g. A growth rate has no unit, so no weights are needed. Von Neumann (1937) and Leontief asked the same of a model economy.
Tables: own_growth_tables.py. "assumed" means judgement.
"""
from __future__ import annotations
import gzip
import json
from functools import lru_cache
from pathlib import Path

import numpy as np

DATA = Path(__file__).parent.parent / "data" / "own-growth" / "bea-extract.json.gz"
INPUT = {
    "life": (10.0, 15.0, 20.0, "yr a machine works; the stock is what was bought in that time; assumed, 15 is close to the average in national accounts"),
    "delay": (0.5, 1.0, 2.0, "yr from making a machine to its first product, assumed"),
    "robot": (0.5, 1.0, 3.0, "dollars of robots standing per dollar of wages a year they replace, assumed; no industry runs without people"),
}


@lru_cache
def tables():
    return json.loads(gzip.open(DATA).read())


def stock(year, life, kind="equipment", net=False):
    """Dollars of machines standing in each industry. Gross: all that was bought in the last `life` years. Industries of the state have no
    private stock in the table and get the average per dollar of output."""
    t = tables()
    x = np.array(t["years"][str(year)]["output"])
    out = np.full(len(x), np.nan)
    for i, c in enumerate(t["industries"]):
        if net and c in t["stock"]:
            out[i] = t["stock"][c][kind].get(str(year), 0)
        elif c in t["invest"]:
            b = t["invest"][c][kind]
            whole = int(life)
            out[i] = sum(b.get(str(year - n), 0) for n in range(whole)) + (life - whole) * b.get(str(year - whole), 0)
    known = np.isfinite(out)
    return np.where(known, out, x * out[known].sum() / x[known].sum())


@lru_cache
def chain(year, buy="equipment"):
    """Output needed from every industry for one dollar of new equipment (or structures), all suppliers of suppliers included, imports as if made at home."""
    y = tables()["years"][str(year)]
    use, make, x = np.array(y["use"]), np.array(y["make"]), np.array(y["output"])
    B = use / x                                                       # goods per dollar of an industry's output
    W = make / np.maximum(make.sum(0), 1e-9)                           # who makes each good
    b = np.maximum(np.array(y[buy]), 0)
    b = b / b.sum()
    return np.linalg.solve(np.eye(len(x)) - W @ B, W @ b), W @ b


def years_of_stock(year=2017, life=15.0, robot=None, buildings=False, net=False, scope="chain"):
    """K, and the part of each industry in it. scope: chain, or only the industries that sell the machines themselves (they buy all parts)."""
    y = tables()["years"][str(year)]
    x = np.array(y["output"])
    full, direct = chain(year)
    need = full if scope == "chain" else direct
    k = stock(year, life, net=net)
    if robot is not None:
        k = k + robot * np.array(y["wages"])
    part = need * k / x
    if buildings:                                                     # buildings last long; making them needs machines and robots, not only standing stock
        s = stock(year, 40.0 if not net else life, "structures", net=net) / x
        part = part + need * s
    return part.sum(), part


def two_kinds(year=2017, life=15.0, robot=1.0, delay=1.0, life_b=40.0):
    """Check on case 4: machines and buildings as two goods with their own chain and wear. Largest g for which the need for both can be met."""
    y = tables()["years"][str(year)]
    x = np.array(y["output"])
    k = [(stock(year, life) + robot * np.array(y["wages"])) / x, stock(year, life_b, "structures") / x]
    need = [chain(year, b)[0] for b in ("equipment", "structures")]
    M = np.array([[(k[i] * need[j]).sum() for j in (0, 1)] for i in (0, 1)])       # stock of kind i behind a dollar a year of kind j
    lo, hi = 0.0, 5.0
    for _ in range(60):
        g = (lo + hi) / 2
        big = max(abs(np.linalg.eigvals(M @ np.diag([g + 1 / life, g + 1 / life_b])))) * np.exp(g * delay)
        lo, hi = (g, hi) if big < 1 else (lo, g)
    return np.log(2) / g


def growth(K, wear, delay):
    lo, hi = -wear * np.ones_like(np.asarray(K, float)), 1 / np.asarray(K, float)
    for _ in range(80):
        m = (lo + hi) / 2
        up = (m + wear) * np.exp(m * delay) * K < 1
        lo, hi = np.where(up, m, lo), np.where(up, hi, m)
    return (lo + hi) / 2


def doubling(K, wear, delay):
    g = growth(K, wear, delay)
    return np.where(g > 0, np.log(2) / np.maximum(g, 1e-12), np.inf)


def draws(n=600, seed=12, year=2017, robots=True, buildings=False, scope="chain", busy=1.0):
    """busy: how much more each machine makes if it runs round the clock."""
    rng = np.random.default_rng(seed)
    life = rng.triangular(*INPUT["life"][:3], n)
    delay = rng.triangular(*INPUT["delay"][:3], n)
    robot = np.exp(rng.triangular(*np.log(INPUT["robot"][:3]), n)) if robots else [None] * n
    K = np.array([years_of_stock(year, l, r, buildings, scope=scope)[0] for l, r in zip(life, robot)]) / busy
    return dict(K=K, T=doubling(K, 1 / life, delay), life=life, delay=delay, robot=robot)
