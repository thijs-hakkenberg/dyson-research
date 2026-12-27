"""Thirteenth batch: price of a small and a large first factory (A-077), what a test on Earth tells about the copy time (A-078), power to hold a closed furnace (A-079).
Ranges are low, middle, high; assumed unless a source is named."""
from __future__ import annotations
import numpy as np
import material_demand_model as M
import moon_growth_model as G
import site_model as S
import supply_model as P

RATE = 0.05
# ---------- A-077 ----------
OPS = (100e6, 300e6, 1000e6)                  # $ a year to run one site from Earth; NASA studies have 10-158 million for a plant of 500 t a year (Metzger 2023)
FIRST = 25.0                                  # t of plant for which the source gives its price per kg


def money(n=400, seed=77):
    rng = np.random.default_rng(seed)
    t = lambda v: P.tri(rng, v[:3], n)
    e = M.INPUT
    ship = G.lander(n)["ship stays on the Moon"]["usd_t"]
    return dict(fab=t(e["fab"]) * 1e3, dev=t(e["dev"]) * 1e3, learn=rng.triangular(*e["learn"][:3], n), exp=rng.triangular(*e["dev_exp"][:3], n), land=ship, ops=t(OPS))


def built(p, a, b):
    """$ for the machines from cumulative mass a to b, t: the source gives the average price per kg at a total mass, so the total is fab m (m/25)^log2(learn)."""
    k = np.log2(p["learn"])
    tot = lambda m: p["fab"] * m * np.maximum(m / FIRST, 0.2) ** k
    return tot(b) - tot(a)


def start(size, p, ops_years=True, dev_same=False, n=400):
    """$ until a full factory of 2,400 t works, spent as follows: development and first factory before year 0, imports and operation spread over the years of growth."""
    w, low, own, lead = P.smallest(n)
    y, earth = P.seed_factory(size, w, low, own, lead)
    ok = np.isfinite(y)
    y0 = np.where(ok, y, np.nan)
    disc = np.where(y0 > 0, (1 - (1 + RATE) ** -np.maximum(y0, 1e-9)) / (np.log(1 + RATE) * np.maximum(y0, 1e-9)), 1.0)      # mean discount over the years
    dev = p["dev"] * FIRST * ((2400.0 if dev_same else size) / FIRST) ** p["exp"]
    first = built(p, 0.0, size) + p["land"] * size
    later = (built(p, size, np.maximum(earth, size)) + p["land"] * (earth - size)) * disc
    ops = p["ops"] * y0 * disc
    return dict(years=y0, dev=dev, machines=built(p, 0.0, size), landing=p["land"] * size, imports=later, ops=ops, total=dev + first + later + ops)


# ---------- A-078 ----------
SCALE = (0.10, 0.20, 0.40)                    # error of a small line on Earth against a full one on the Moon, as a share: size, gravity, vacuum; assumed
STOP = dict(gap=(3.0, 10.0, 30.0), fix=(0.1, 0.5, 3.0))        # days between stops of a line that robots must clear, days to clear one; assumed


def chance_error(days=365, runs=4000, seed=78):
    """Spread of the output of one line over the test from the luck of its stops: standard deviation of the logarithm, mean over the range of gaps and fixes."""
    rng = np.random.default_rng(seed)
    gap, fix = P.tri(rng, STOP["gap"], runs), P.tri(rng, STOP["fix"], runs)
    n = rng.poisson(np.outer(days / gap, np.ones(40)))
    lost = rng.gamma(np.maximum(n, 1e-9), fix[:, None])                # sum of n exponential repair times
    up = np.clip(1 - lost / days, 0.02, 1)
    return float(np.sqrt((np.log(up).var(1)).mean()))


def prior(n=20_000, seed=79):
    w, d = P.delay(n, seed)
    return w, d, np.log(2) / np.maximum(P.rate_lines(w, d), 1e-6)


def test(lines, scale=SCALE, cases=400, n=20_000, seed=80, delay_too=False, corr=False):
    """What a test of these lines leaves of the doubling time. Halls are a share of all machines, so testing them measures that share.
    corr: the error of scale is common to all lines. Returns the width of the range (P90/P10) before and after, and right sorting of <=1.5 against >=3 years."""
    w, d, dbl = prior(n)
    rng = np.random.default_rng(seed)
    mach = sum(v for k, v in w.items() if k != "halls")
    val = {k: np.log(w["halls"] / mach if k == "halls" else w[k]) for k in lines}
    luck = chance_error()
    mid = np.mean(scale)
    fast, slow = np.nonzero(dbl <= 1.5)[0], np.nonzero(dbl >= 3.0)[0]
    pick = np.concatenate([rng.choice(n, cases, replace=False), rng.choice(fast, cases), rng.choice(slow, cases)])
    err = rng.normal(0, 1, (len(pick), len(lines))) * np.hypot(mid, luck)
    if corr:
        err = np.repeat(rng.normal(0, mid, (len(pick), 1)), len(lines), 1) + rng.normal(0, luck, (len(pick), len(lines)))
    s2 = mid**2 + luck**2
    ld = np.log(dbl)
    wide, right = [], []
    for j, i in enumerate(pick):
        ll = np.zeros(n)
        for m, k in enumerate(lines):
            ll -= (val[k] - (val[k][i] + err[j, m])) ** 2 / (2 * s2)
        if delay_too:
            for k in lines:
                ll -= (np.log(d[k]) - np.log(d[k][i]) - rng.normal(0, 0.3)) ** 2 / (2 * 0.09)
        p = np.exp(ll - ll.max())
        p[i] = 0.0                                                        # the true draw may not vote for itself
        if p.sum() <= 0:
            continue
        p /= p.sum()
        if j < cases:
            o = np.argsort(ld)
            c = np.cumsum(p[o])
            wide.append(np.exp(ld[o][min(np.searchsorted(c, 0.9), n - 1)] - ld[o][min(np.searchsorted(c, 0.1), n - 1)]))
        else:                                                             # even odds before the test
            a, b = p[fast].sum() / len(fast), p[slow].sum() / len(slow)
            right.append(0.5 if a == b else float((a > b) == (j < 2 * cases)))
    q = np.percentile(dbl, [10, 90])
    return dict(before=float(q[1] / q[0]), after=float(np.median(wide)), sorted_right=float(np.mean(right)))


def explained(lines):
    """Second method, no sampling: part of the spread of log(doubling time) that the weights of these lines explain (R2, linear), and the range (P90/P10) a perfect test leaves."""
    w, d, dbl = prior()
    mach = sum(v for k, v in w.items() if k != "halls")
    X = np.column_stack([np.ones(len(dbl))] + [np.log(w["halls"] / mach if k == "halls" else w[k]) for k in lines])
    y = np.log(dbl)
    left = y - X @ np.linalg.lstsq(X, y, rcond=None)[0]
    a, b = np.percentile(left, [10, 90])
    return float(1 - left.var() / y.var()), float(np.exp(b - a))


# ---------- A-079 ----------
IRON = dict(t=60.0, kwh=2e6, kelvin=1750.0)        # channel furnace holding 60 t of iron, 2 million kWh a year (Foundry-Planet, opened)
KIND = (1.0, 1.7, 3.0)                              # same source: a coreless furnace of 15 t loses 275 kW with its lid closed, 3 times the channel furnace at that size
MELT_K = (1700.0, 1850.0, 1950.0)
CELL_T = (0.5, 3.0, 20.0)                           # t of melt in one cell; assumed
STAY_H = (6.0, 24.0, 72.0)                          # hours the melt stays in a cell; assumed


def hold(n=20_000, seed=81):
    """Holding power over mean working power of the refinery on the plains: (from iron furnaces, from its own losses)."""
    rng = np.random.default_rng(seed)
    _, kw, dug = S.SITES["mare"]()                    # kW and t of rock per t of iron a year
    i = rng.choice(S.N, n)
    kw, dug = kw[i], dug[i]
    work = kw / 0.47                                  # it works in the light only
    melt = dug / (8766 * 0.47) * P.tri(rng, STAY_H, n)                 # t of melt per t of iron a year
    per_t = IRON["kwh"] / 8766 / IRON["t"] * (IRON["t"] / P.tri(rng, CELL_T, n)) ** (1 / 3) * P.tri(rng, KIND, n) * (P.tri(rng, MELT_K, n) / IRON["kelvin"]) ** 4
    gj = kw * S.YEAR_S * 1e3 / 1e9
    own = 1 - (1.6 * dug + 7.4) / gj                                       # drawn less needed: heating the rock and splitting the oxide
    return melt * per_t / work, own
