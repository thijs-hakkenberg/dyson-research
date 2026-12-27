"""Growth of a site with a store of imported parts (A-068), from a small first factory (A-069), and with a start-up time per line (A-070).
rq-2-34, rq-0-89, rq-0-45, rq-2-38. Tonnes, years. All draws at once, step DT. Ranges are low, middle, high of a log-triangular draw; assumed unless a source is named."""
from __future__ import annotations
import numpy as np
import building_order_model as B
import metal_sorting_model as K
import site_model as S

DT, SHARE, WEAR, START, END = 0.02, B.SHARE, B.WEAR, B.START, B.END
IMPORT = (0.02, 0.06, 0.10)                   # share of a factory that comes from Earth (A-061)
WINDOW = (4.0, 5.0, 6.0)                      # years between deliveries at an asteroid: A-064, A-065
AHEAD = 2.0                                   # years a delivery is ordered ahead
TUG = 225.0


def tri(rng, v, n):
    return np.exp(rng.triangular(*np.log(v), n))


def draws(n=400, seed=68):
    """Same draws of the machine list for every site."""
    rng = np.random.default_rng(seed)
    i = rng.choice(S.N, n, replace=False)
    f = {"pole": S.factory("lunar pole")[i], "H": K.factory("H", K.ours())[i], "L": K.factory("L", K.ours())[i]}
    return f, dict(imp=rng.triangular(*IMPORT, n), lead=tri(rng, B.LEAD, n), window=rng.triangular(*WINDOW, n))


def rate(f, imp, lead):
    """Steady growth a year with a lead time: r exp(r lead) = f share / closure - wear."""
    g = f * SHARE / (1 - imp) - WEAR
    lo, hi = np.zeros_like(g), np.maximum(g, 0)
    for _ in range(50):
        r = (lo + hi) / 2
        up = r * np.exp(r * lead) < g
        lo, hi = np.where(up, r, lo), np.where(up, hi, r)
    return (lo + hi) / 2


def supplied(f, imp, lead, window=None, cap=np.inf, loads=np.inf, off=0.0, margin=1.0, limit=60.0, end=END):
    """Years to `end`. window: years between deliveries (None: always enough). cap: most a delivery may weigh, as a share of the factory at that moment.
    loads: most tug loads a window may bring.
    off: error of the forecast of the growth rate (-0.3: it expects 30% less). Without parts nothing new is finished and wear is not made good only in its imported share."""
    n = len(f)
    lag = np.maximum(np.round(lead / DT).astype(int), 1)
    pipe, row = np.zeros((lag.max() + 1, n)), np.arange(n)
    m, t, done, r = np.full(n, START), 0.0, np.full(n, np.inf), rate(f, imp, lead)
    g = np.maximum(r * (1 + off), 0.01)
    need = lambda mass, w: margin * imp * mass * (np.exp(g * (w + lead)) - np.exp(g * lead) + WEAR * (np.exp(g * w) - 1) / g)      # parts for what is begun until the next delivery
    old, weights, empty = [m.copy()] * int(AHEAD / DT), [], np.zeros(n)
    if window is not None:
        first = np.minimum(need(m, window), np.minimum(cap * m, loads * TUG))
        store, nxt = first.copy(), window.copy()
        weights.append(first)
        last = first / m
    for k in range(int(limit / DT)):
        if window is not None:
            now = (t >= nxt - 1e-9) & ~np.isfinite(done)
            if now.any():
                seen = old[-int(AHEAD / DT)]
                ask = np.clip(need(seen * np.exp(g * AHEAD), window), 0, np.minimum(cap * m, loads * TUG))
                store = store + np.where(now, ask, 0.0)
                weights.append(np.where(now, ask, np.nan))
                last = np.where(now, ask / m, last)
                nxt = np.where(now, nxt + window, nxt)
        spare = WEAR * m * DT
        make = np.maximum(f * m * SHARE / (1 - imp) * DT, 0.0)              # finished machinery with its imported parts
        if window is not None:
            ok = np.minimum(1.0, np.divide(store, np.maximum(make * imp, 1e-12)))
            store = store - make * ok * imp
            empty += (ok < 0.999) & ~np.isfinite(done)
        else:
            ok = 1.0
        new = np.maximum(make * ok - spare, 0.0)
        slot = (k + lag) % pipe.shape[0]
        pipe[slot, row] += new
        m = m + pipe[k % pipe.shape[0]] - np.maximum(spare - make * ok, 0.0) * imp
        pipe[k % pipe.shape[0]] = 0.0
        old.append(m.copy())
        t += DT
        done = np.where((m >= end) & ~np.isfinite(done), t, done)
        if np.isfinite(done).all():
            break
    return done, dict(store=last if window is not None else None, deliveries=np.array(weights), empty=empty * DT)


# ---------- the first factory (A-069) ----------
SMALL = {"refining": (5.0, 7.0, 14.0), "casting": (10.0, 20.0, 40.0), "rolling": (20.0, 50.0, 150.0), "machining": (20.0, 40.0, 80.0), "motors": (5.0, 15.0, 40.0), "robots": (2.0, 4.0, 10.0)}
OWN_SMALL = (0.70, 0.80, 0.90)                # share made by itself at 100 t; 94% at 2,400 t


def smallest(n=400, seed=69):
    rng = np.random.default_rng(seed)
    w = B.lines(n, seed)
    low = {k: tri(rng, SMALL[k], n) if k in SMALL else np.zeros(n) for k in w}
    return w, low, rng.triangular(*OWN_SMALL, n), tri(rng, B.LEAD, n)


def seed_factory(size, w, low, own, lead, limit=40.0, full=START):
    """Years and t from Earth until the output of a balanced factory of `full` t. A seed of `size` t has every line at least at its smallest; the rest is shared by need."""
    k = list(w)
    need, least = np.array([w[i] for i in k]), np.array([low[i] for i in k])
    halls = need[k.index("halls")] / (need.sum(0) - need[k.index("halls")])
    mach = [i for i, x in enumerate(k) if x != "halls"]
    N, L = need[mach], least[mach]
    room = size / (1 + halls)
    n = len(own)
    lo, hi = np.zeros(n), np.full(n, full / N.sum(0).min())
    for _ in range(50):
        o = (lo + hi) / 2
        over = np.maximum(N * o, L).sum(0) > room
        lo, hi = np.where(over, lo, o), np.where(over, o, hi)
    starts = L.sum(0) <= room
    have = np.maximum(N * lo, L)
    goal = full / need.sum(0)
    plan, t, done, earth = have.copy(), 0.0, np.full(n, np.inf), np.full(n, float(size))
    lag = np.maximum(np.round(lead / DT).astype(int), 1)
    pipe, row = np.zeros((lag.max() + 1, len(mach), n)), np.arange(n)
    for s in range(int(limit / DT)):
        o = (have / N).min(0)
        live = ~np.isfinite(done)
        mass = have.sum(0) * (1 + halls)
        c = np.clip(own + (0.94 - own) * np.log(mass / 100) / np.log(full / 100), 0.4, 0.94)
        new = np.maximum(o * SHARE / c - WEAR * mass, 0.0) * DT
        earth = earth + np.where(live, (new + WEAR * mass * DT) * (1 - c), 0.0)
        level = (plan / N).min(0)                                              # raise the shortest lines together
        a, b = level, level + new / N.min(0) + 1e-12
        for _ in range(25):
            x = (a + b) / 2
            over = (np.maximum(N * x - plan, 0).sum(0) * (1 + halls)) > new
            a, b = np.where(over, a, x), np.where(over, x, b)
        add = np.maximum(N * a - plan, 0)
        plan = plan + add
        for j in range(len(mach)):
            pipe[(s + lag) % pipe.shape[0], j, row] += add[j]
        have = have + pipe[s % pipe.shape[0]]
        pipe[s % pipe.shape[0]] = 0.0
        t += DT
        done = np.where(((have / N).min(0) >= goal * 0.999) & live, t, done)
        if np.isfinite(done).all():
            break
    if size >= full:
        done, earth = np.where(lo >= goal * 0.98, 0.0, done), np.where(lo >= goal * 0.98, float(size), earth)
    return np.where(starts, done, np.inf), np.where(starts, earth, np.nan)


# ---------- start-up time (A-070) ----------
# months to put a finished unit up; months until it gives its full output, while it gives 30 to 100% (a straight line)
UP = {"refining": ((2, 4, 12), (2, 30, 110)), "casting": ((2, 6, 13), (3, 6, 12)), "rolling": ((3, 8, 13), (3, 6, 12)), "machining": ((0.3, 1, 3), (0.5, 1, 3)), "motors": ((1, 3, 6), (1, 3, 12)),
      "robots": ((0.3, 1, 3), (0.5, 1, 3)), "power": ((0.5, 2, 6), (0.3, 1, 3)), "halls": ((1, 3, 9), (0.0001, 0.0002, 0.0003))}
# refinery: new mineral plants take 2.5 years on average, 30% are there within a year, 10% not after four (SME, opened); this draw: 25 months, 30%, 13%; no draw of this shape fits all three
LOST = 0.35                                   # months of output lost per month of start-up: mean of 30% and 100%


def delay(n=400, seed=70, repeat=1.0):
    """Years of delay per line that cost as much output; repeat: share of the start-up time left when the same plant is built again."""
    rng = np.random.default_rng(seed)
    w = B.lines(n, seed)
    d = {k: (tri(rng, UP[k][0], n) + LOST * repeat * tri(rng, UP[k][1], n)) / 12 for k in w}
    return w, d


def rate_lines(w, d, closure=B.CLOSURE):
    """Steady growth with a delay per line, every line begun early enough: share / closure - wear W = r sum(w exp(r d))."""
    N, D = np.array(list(w.values())), np.array(list(d.values()))
    g = SHARE / closure - WEAR * N.sum(0)
    lo, hi = np.zeros(N.shape[1]), np.maximum(g / N.sum(0), 0)
    for _ in range(50):
        r = (lo + hi) / 2
        up = r * (N * np.exp(r * D)).sum(0) < g
        lo, hi = np.where(up, r, lo), np.where(up, hi, r)
    return (lo + hi) / 2
