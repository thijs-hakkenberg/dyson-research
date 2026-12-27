"""A site that grows machine by machine, with whole machines and a lead time (A-066; rq-2-34, rq-2-38). Tonnes, years."""
from __future__ import annotations
import heapq
import numpy as np
import machine_list_model as L
import site_model as S

START, END, SHARE, CLOSURE, WEAR = 2400.0, 153_600.0, 0.90, 0.94, 1 / 20 + 0.06
UNIT = {"refining": (0.01, 0.05), "casting": (0.33, 1.0), "rolling": (0.33, 1.0), "machining": (0.01, 0.05), "motors": (0.05, 0.3), "robots": (0.01, 0.05), "power": (0.01, 0.05), "halls": (0.05, 0.25)}
LEAD = (0.25, 0.5, 1.0)                                            # smallest machine as a share of its line in a factory of 2,400 t; halls: of all halls. Both assumed


def lines(n=200, seed=66):
    """t of machine per t of finished machinery a year, per line, at the pole; the mix of A-061 with halls as a line of their own."""
    out, r, raw = L.draws(S.N, 14)
    plant, kw, _ = S.SITES["lunar pole"]()
    rng, t = S.rng_t(S.SEED + 3)
    pw = (kw + t(40.0, 80.0, 200.0) * 1e6 / S.YEAR_S) * t(8.0, 16.0, 30.0) / 1e3
    duty = rng.uniform(0.75, 0.90, S.N)
    w = {"refining": plant * S.GZ["duty"] / duty, "casting": out["melting and casting"] * 0.85 / duty, "rolling": out["rolling, forging, sheet, wire"] * 0.85 / duty,
         "machining": out["machining and assembly"] * 0.85 / duty, "motors": out["motors, cables, controls"] * 0.85 / duty, "robots": out["robots in place of people"] * 0.85 / duty, "power": pw / duty}
    base, frame = sum(w.values()), 1 / (r * raw)
    w["halls"] = base * (frame - 1)
    i = np.random.default_rng(seed).choice(S.N, n, replace=False)
    return {k: v[i] for k, v in w.items()}


def grow(w, unit, lead, start=START, end=END, wear=WEAR, limit=60.0):
    """Years to `end`. w: t per t a year per line; unit: t of the smallest machine per line. Output is that of the shortest line; its product goes to the line that is shortest,
    machines on the way counted. A machine counts when it is whole and its lead time has passed."""
    need, size = [float(w[i]) for i in w], [float(unit[i]) for i in w]
    s, m, n = sum(need), start, range(len(need))
    have = [start * x / s for x in need]                              # a balanced first factory
    plan, t, way = have[:], 0.0, []
    ratio = [h / x for h, x in zip(have, need)]
    ahead = [(r, i) for i, r in enumerate(ratio)]
    heapq.heapify(ahead)
    while m < end and t < limit:
        i = heapq.heappop(ahead)[1]
        left = size[i]
        while left > 1e-9:                                            # fill the next machine with material
            rate = min(ratio) * SHARE / CLOSURE - wear * m
            if rate <= 0 and not way:
                return np.inf
            dt = left / rate if rate > 0 else np.inf
            if way and way[0][0] < t + dt:
                left -= max(rate, 0.0) * (way[0][0] - t)
                t = way[0][0]
            else:
                t, left = t + dt, 0.0
            while way and way[0][0] <= t + 1e-12:
                j = heapq.heappop(way)[1]
                have[j] += size[j]
                m += size[j]
                ratio[j] = have[j] / need[j]
            if m >= end:
                return t
        plan[i] += size[i]
        heapq.heappush(ahead, (plan[i] / need[i], i))
        if lead > 0:
            heapq.heappush(way, (t + lead, i))
        else:
            have[i] += size[i]
            m += size[i]
            ratio[i] = have[i] / need[i]
    return t


def at_once(f, ratio=END / START, wear=WEAR):
    return np.log(ratio) / (f * SHARE / CLOSURE - wear)


def copies(f, lead=0.0, ratio=END / START, wear=WEAR):
    """Whole copies: each needs its own mass of product, then the lead time. Without it this is the rate ln 2 of A-062."""
    r = np.log(2) / (CLOSURE / (f * SHARE) + lead) - wear
    return np.where(r > 0, np.log(ratio) / np.maximum(r, 1e-9), np.inf)


def study(n=200, seed=66, lead=None, unit=None):
    w, rng = lines(n, seed), np.random.default_rng(seed + 1)
    tau = np.full(n, lead) if lead is not None else np.exp(rng.triangular(*np.log(LEAD), n))
    share = {k: np.exp(rng.uniform(*np.log(v), n)) * (unit or 1.0) for k, v in UNIT.items()}
    tot = sum(w.values())
    out = dict(f=1 / tot, lead=tau, parts=np.empty(n))
    for i in range(n):
        wi = {k: w[k][i] for k in w}
        out["parts"][i] = grow(wi, {k: share[k][i] * START * wi[k] / tot[i] for k in w}, tau[i])
    out["at_once"], out["copies"], out["copies_lead"] = at_once(out["f"]), copies(out["f"]), copies(out["f"], tau)
    return out
