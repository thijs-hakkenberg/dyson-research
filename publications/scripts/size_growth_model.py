"""Sixteenth batch: growth when weight per output depends on size (A-086), and what a year is worth (A-087). Tonnes, years, $; ranges low, middle, high."""
from __future__ import annotations
import numpy as np
import supply_model as P
import size_rule_model as Z

EXP = {"refining": (0.75, 0.90, 1.00), "casting": (0.65, 0.75, 0.90), "rolling": (0.65, 0.75, 0.90), "machining": (0.65, 0.75, 0.90), "motors": (0.65, 0.75, 0.90), "robots": (0.999, 1.0, 1.001), "power": (0.999, 1.0, 1.001)}   # A-084; refining: the source we use shows almost no gain
UNIT = (0.25, 0.50, 1.00)                     # a new machine makes this share of the line's output at that moment; assumed
TOP = (1.0, 3.0, 10.0)                        # gains from size stop at this many times the machine of the list; assumed


def grow(size, goals=(1.0,), rule=True, top=None, n=400, seed=69, limit=60.0):
    """Years until a site makes what `goals` balanced factories of 2,400 t make; t standing then; t from Earth.
    State per line: output it can give (share x of the list's factory) and weight. rule=False: weight per output as in the list, as in A-069."""
    w, low, own, lead = P.smallest(n, seed)
    rng = np.random.default_rng(seed + 17)
    names = [k for k in w if k != "halls"]
    N = np.array([w[k] for k in names])
    halls = w["halls"] / N.sum(0)
    scale = P.START / sum(w.values())                                                    # list factory: output, t a year
    M1 = N * scale                                                                       # weight of a line in it
    L = np.array([low[k] for k in names])
    e = np.array([rng.triangular(*EXP[k], n) for k in names]) if rule else np.ones_like(N)
    unit = P.tri(rng, UNIT, n) if rule else 1.0
    cap = P.tri(rng, TOP, n) if top is None else np.full(n, float(top))
    weight = lambda x: np.where(x <= cap, x ** e, cap ** (e - 1) * x)                    # one machine per line, up to the cap; then more of them
    lo, hi = np.zeros(n), np.full(n, 100.0)
    room = size / (1 + halls)
    for _ in range(60):
        x = (lo + hi) / 2
        over = np.maximum(M1 * weight(x), L).sum(0) > room
        lo, hi = np.where(over, lo, x), np.where(over, x, hi)
    ok = L.sum(0) <= room
    mass = np.maximum(M1 * weight(lo), L)
    r = mass / M1
    can = np.where(r <= cap ** e, r ** (1 / e), r / cap ** (e - 1))
    plan, dt, t = can.copy(), P.DT, 0.0
    earth = np.full(n, float(size))
    lag, row = np.maximum(np.round(lead / dt).astype(int), 1), np.arange(n)
    pipe_c, pipe_m = np.zeros((lag.max() + 1, len(names), n)), np.zeros((lag.max() + 1, len(names), n))
    out = {g: [np.full(n, np.inf), np.full(n, np.nan), np.full(n, np.nan)] for g in goals}
    for s in range(int(limit / dt)):
        o = can.min(0)
        tot = mass.sum(0) * (1 + halls)
        c = np.clip(own + (0.94 - own) * np.log(np.maximum(tot, 1) / 100) / np.log(P.START / 100), 0.4, 0.94)
        new = np.maximum(o * scale * P.SHARE / c - P.WEAR * tot, 0.0) * dt
        earth = earth + (new + P.WEAR * tot * dt) * (1 - c)
        spec = M1 * np.clip(unit * can, 1e-6, cap) ** (e - 1)                             # t per share of output for a machine bought now
        level = plan.min(0)
        a, b = level, level + new / spec.min(0) + 1e-12
        for _ in range(25):
            x = (a + b) / 2
            over = (np.maximum(x - plan, 0) * spec).sum(0) * (1 + halls) > new
            a, b = np.where(over, a, x), np.where(over, x, b)
        add = np.maximum(a - plan, 0)
        plan = plan + add
        for j in range(len(names)):
            pipe_c[(s + lag) % len(pipe_c), j, row] += add[j]
            pipe_m[(s + lag) % len(pipe_c), j, row] += (add * spec)[j]
        k = s % len(pipe_c)
        can, mass = can + pipe_c[k], mass + pipe_m[k]
        pipe_c[k] = pipe_m[k] = 0.0
        t += dt
        for g, v in out.items():
            hit = ok & ~np.isfinite(v[0]) & (can.min(0) >= g * 0.999)
            v[0], v[1], v[2] = np.where(hit, t, v[0]), np.where(hit, mass.sum(0) * (1 + halls), v[1]), np.where(hit, earth, v[2])
        if all(np.isfinite(v[0][ok]).all() for v in out.values()):
            break
    return {g: dict(years=v[0], t=v[1], earth=v[2]) for g, v in out.items()}


# ---------- A-087 ----------
SOLD = (1.3e9, 2.4e9, 4.3e9)                  # $ a year from the power of 1,000 collectors, if all is sold at $50-100 per MWh (phase1-start-schedule)
NET = (0.05, 0.20, 0.50)                      # share left after all costs, assumed
RATE = (0.02, 0.04, 0.08)                     # interest, real, assumed
WAIT = {100: (15.0, 30.0, 50.0), 12: (10.0, 20.0, 35.0)}       # years from the first factory to 100,000 or 12,500 collectors, assumed; 40 of 320 factories: an eighth of them
SPEND = (0.5e9, 2e9, 8e9)                     # $ a year of spending on the swarm that a delay also puts off, assumed
FAIL = (0.10, 0.30, 0.60)                     # chance that copying does not work, assumed


def year(world, n=20_000, seed=87):
    """$ a year of delay of everything after the first factory costs."""
    rng = np.random.default_rng(seed)
    r = P.tri(rng, RATE, n)
    if world == "nobody buys":
        return -P.tri(rng, SPEND, n) * (1 - np.exp(-20 * r))                             # interest saved on twenty years of spending that starts a year later
    k = dict(all_sold=100, forty_sold=12.5)[world]
    T = rng.triangular(*WAIT[int(k)], n)
    return k * P.tri(rng, SOLD, n) * P.tri(rng, NET, n) * np.exp(-r * T)


def tie(size=700, light=0.73, way="copies", fail=None, n=400, seed=88):
    """$ a year must be worth before the full factory wins, with a chance that copying fails: then the small start loses what was spent before it worked, the full one everything."""
    a = Z.first_factory(size, way, light=light, n=n)
    p = P.tri(np.random.default_rng(seed), FAIL, n) if fail is None else np.full(n, float(fail))
    gain = a["large"] - (1 - p) * a["small"] - p * a["before_first_output"]
    return gain / (a["years"] * (1 - p))
