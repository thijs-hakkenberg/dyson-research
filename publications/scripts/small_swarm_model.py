"""How far apart a small swarm should fly (A-063; rq-2-30, rq-1-6). The rope of A-045 with its thickness as a free choice. SI units unless named."""
from __future__ import annotations
import numpy as np
import one_percent_model as P
import ring_shape_model as RS
import sun_facing_model as S
import swarm_orbit_model as O

R = RS.R
V = np.sqrt(O.MU / (R * O.AU))                                 # m/s along the orbit
MASS = 11_700.0
PUSH = S.PRESSURE * S.AREA / MASS                              # m/s2, light swallowed, facing the Sun
DENSE = {"0.001%": 1e-5, "0.01%": 1e-4, "0.1%": 1e-3, "1%": 1e-2}


def units(share, A):
    """Units for this share in a rope of half thickness A, with the shade they throw on each other. None when the rope cannot catch it."""
    lo, hi = 1e-9, 60.0
    if RS.share_caught(A, hi) < share:
        return None
    for _ in range(80):
        mid = np.sqrt(lo * hi)
        lo, hi = (mid, hi) if RS.share_caught(A, mid) < share else (lo, mid)
    return 4 * np.pi * (R * O.AU) ** 2 * np.sin(A) * hi * np.pi / 4 / P.UNIT


def rope(share, A):
    n = units(share, A)
    if n is None:
        return None
    vol = np.pi * (A * RS.KM * R * 1e3) ** 2 * RS.RING_KM * 1e3
    return dict(units=n, distance_km=(vol / n) ** (1 / 3) / 1e3, density=n / vol, wasted=1 - share * 4 * np.pi * (R * O.AU) ** 2 / P.UNIT / n)


def days(share, A, lost):
    """Days a dead unit may stay that lost this share of its push: rule of A-045, less than 1 hit in 10,000 a year with 5% of units failing a year."""
    r = rope(share, A)
    if r is None:
        return None
    b = S.beta(MASS) * lost
    inside = min(1.0, A / (2 * b))
    return 1e-4 / 0.05 / (P.UNIT / 2 * np.sqrt(2) * b * V * r["density"] * inside) / 86400


AUTHORITY = S.AUTHORITY * 31_000.0 / MASS                       # m/s2 across or along the path (A-037, scaled to the lighter unit as in A-057)


def reach_years(A):
    """Slow travel to the edge of the rope. The tilt A costs A V with push at the two nodes in turn (2/pi of it counts); the stretch A costs A V / 2 along the path, same loss."""
    dv = 1.5 * A * V
    return dv, dv / (AUTHORITY * 2 / np.pi) / O.YEAR


def passes(share, A, lost, draws=400, steps=4000, seed=6):
    """Second method: a dead unit flown on its new ellipse, in the frame that turns with the rope, where all working units stand still. The length of its path inside the
    rope gives the units it meets. Returns days allowed. Along the ring it moves with the units around it, to first order."""
    rng = np.random.default_rng(seed)
    b, M = S.beta(MASS) * lost, np.linspace(0, 2 * np.pi, steps + 1)
    path = 0.0
    for _ in range(draws):
        a, c, ph = A * np.sqrt(rng.random()), rng.uniform(0, 2 * np.pi), rng.uniform(0, 2 * np.pi)
        t = M + ph
        x = a * np.cos(t + c) - b * (1 - np.cos(M))               # distance from the middle line, toward and across the plane; it fails at its farthest point
        z = a * np.sin(t + c)
        X, Z = x * np.cos(t) + z * np.sin(t), z * np.cos(t) - x * np.sin(t)
        path += float((np.hypot(np.diff(X), np.diff(Z)) * (np.hypot(X, Z)[:-1] < A)).sum())
    a_year = path / draws * R * O.AU / (2 * np.pi * R * O.AU / V) * O.YEAR
    return 1e-4 / 0.05 / (a_year * P.UNIT / 2 * rope(share, A)["density"]) * 365.25


def thinnest(share, lost, want=100.0, most=0.05):
    """Thinnest rope that gives a dead unit this many days, and the travel of the middle unit (two thirds of the way to the edge)."""
    for A in np.geomspace(max(share, 1e-4), most, 200):
        d = days(share, A, lost)
        if d and d >= want:
            return dict(tilt=float(f"{A:.3g}"), years_middle_unit=float(f"{reach_years(A)[1] * 2 / 3:.3g}"), days=round(d))
    return None


def results(q):
    tilts = (0.0005, 0.001, 0.002, 0.005, 0.01, 0.02, 0.03, 0.05)
    lost = {"aged 1% more": 0.01, "aged 2% more": 0.02, "all push gone": 1.0}
    f = lambda x: None if x is None else float(f"{x:.3g}")
    res = {"push_um_s2": PUSH * 1e6, "beta": S.beta(MASS), "days": {n: {str(A): {k: f(days(s, A, l)) for k, l in lost.items()} for A in tilts} for n, s in DENSE.items()}}
    res["rule of A-045"] = {n: dict(tilt=f(RS.rope_for(s, 1.0)["A"]), **{k: f(days(s, RS.rope_for(s, 1.0)["A"], l)) for k, l in lost.items()}) for n, s in DENSE.items()}
    res["distance_km"] = {n: {str(A): f((rope(s, A) or {"distance_km": None})["distance_km"]) for A in tilts} for n, s in DENSE.items()}
    res["light_wasted"] = {n: {str(A): f((rope(s, A) or {"wasted": None})["wasted"]) for A in tilts} for n, s in DENSE.items()}
    res["travel"] = {str(A): dict(zip(("dv_m_s", "years_to_the_edge"), map(f, reach_years(A)))) for A in tilts}
    res["closest_paths"] = {str(A): round(RS.squeeze(A)[0], 3) for A in (0.01, 0.02, 0.03, 0.05)}
    res["nearest_to_Venus_AU"] = {str(A): round(R * (1 - A) - 0.728, 3) for A in (0.01, 0.02, 0.05)}
    res["second_method_ratio"] = {f"{n}, {A}, {l}": round(passes(DENSE[n], A, l) / days(DENSE[n], A, l), 2) for n in ("0.1%", "1%") for A in (0.02, 0.03) for l in (0.01, 1.0)}
    res["thinnest rope for 100 days"] = {n: {k: thinnest(s, l) for k, l in lost.items()} for n, s in DENSE.items()}
    return res
