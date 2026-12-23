"""Can cargo thrown from the Moon be caught? Aim error at Earth-Moon L2 and Sun-Earth L1 (rq-1-25, rq-1-51).

Planar model centred on the Earth: Moon on a circle, Sun on a circle (tidal terms kept), point masses.
A horizontal launch from the lunar equator is aimed at the catcher; small launch errors are then flown.
Off-plane sites (the poles) are not covered.
"""
from __future__ import annotations
from math import cos, sin
import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import least_squares

MU_E, MU_M, MU_S = 398600.4418, 4902.800, 1.32712440018e11
A_M, A_S, R_M = 384400.0, 1.495979e8, 1737.4
W_M, W_S = np.sqrt((MU_E + MU_M) / A_M**3), np.sqrt(MU_S / A_S**3)
EML2 = 64_515.0     # km beyond the Moon
SEL1 = 1.4915e6     # km sunward of the Earth
DAY = 86400.0


def moon(t):
    a = W_M * t
    u = np.array([np.cos(a), np.sin(a)])
    return A_M * u, A_M * W_M * np.array([-u[1], u[0]])


def sun(t, ph):
    a = ph + W_S * t
    return A_S * np.array([np.cos(a), np.sin(a)])


def target(kind, t, ph):
    if kind == "EML2":
        m, v = moon(t)
        k = (A_M + EML2) / A_M
        return m * k, v * k
    s = sun(t, ph)
    k = SEL1 / A_S
    return s * k, W_S * k * np.array([-s[1], s[0]])


def rhs(t, y, ph):
    x, z = y[0], y[1]
    mx, mz = A_M * cos(W_M * t), A_M * sin(W_M * t)
    sx, sz = A_S * cos(ph + W_S * t), A_S * sin(ph + W_S * t)
    e = MU_E / (x * x + z * z) ** 1.5
    m = MU_M / ((x - mx) ** 2 + (z - mz) ** 2) ** 1.5
    s = MU_S / ((x - sx) ** 2 + (z - sz) ** 2) ** 1.5
    km, ks = MU_M / A_M**3, MU_S / A_S**3
    return (y[2], y[3], -e * x - m * (x - mx) - km * mx - s * (x - sx) - ks * sx, -e * z - m * (z - mz) - km * mz - s * (z - sz) - ks * sz)


def launch(theta, v, elev=0.0, sense=1):
    """State at t=0 from longitude theta (0 = far side) at speed v (km/s) and elevation elev (rad)."""
    m, vm = moon(0.0)
    up = np.array([np.cos(theta), np.sin(theta)])
    east = sense * np.array([-up[1], up[0]])
    return np.array([*(m + (R_M + 0.01) * up), *(vm + v * (np.cos(elev) * east + np.sin(elev) * up))])


def fly(x, tof, ph, sense, rtol=1e-10):
    s = solve_ivp(rhs, (0, tof), launch(*x, sense=sense), args=(ph,), rtol=rtol, atol=rtol * 10, method="DOP853")
    return s.y[:, -1]


def aim(kind, tof_days, ph=0.0, sense=1, guesses=24):
    """Launch longitude and speed that reach the catcher after tof_days."""
    tof, best = tof_days * DAY, None
    tp, tv = target(kind, tof, ph)
    v0 = 2.36 if kind == "EML2" else 2.45
    for th in np.linspace(-np.pi, np.pi, guesses, endpoint=False):
        f = lambda x: (fly((x[0], x[1]), tof, ph, sense, 1e-8)[:2] - tp) / 1e3
        if np.hypot(*f([th, v0])) > 1e3:
            continue  # nowhere near: this side of the Moon does not point at the catcher
        try:
            r = least_squares(f, [th, v0], x_scale=[0.1, 0.01], bounds=([-7, 2.2], [7, 2.9]), max_nfev=15)
        except Exception:
            continue
        if r.cost < 1e-4 and (best is None or r.x[1] < best["v"]):
            y = fly(r.x, tof, ph, sense)
            best = dict(theta=r.x[0], v=r.x[1], tof=tof_days, arrive=float(np.hypot(*(y[2:] - tv))), sense=sense, ph=ph)
    return best


def sensitivity(kind, sol):
    """Miss distance (km) per 1 cm/s of speed error and per 10 microradian of elevation or heading-in-plane error."""
    x, tof = np.array([sol["theta"], sol["v"], 0.0]), sol["tof"] * DAY
    out = {}
    for k, i, h, unit in (("km_per_cm_s", 1, 1e-5, 1e-5), ("km_per_10urad", 2, 1e-5, 1e-5)):
        a, b = x.copy(), x.copy()
        a[i] += h; b[i] -= h
        out[k] = float(np.hypot(*(fly(a, tof, sol["ph"], sol["sense"])[:2] - fly(b, tof, sol["ph"], sol["sense"])[:2])) / 2 / h * unit)
    return out


def catcher_load(rate_per_h, kg, v_rel_ms, isp=2000.0):
    """Mean push on the catcher (N) and propellant to cancel it, as a share of the cargo caught."""
    f = rate_per_h * kg / 3600 * v_rel_ms
    return dict(newton=f, cargo_t_yr=rate_per_h * kg * 8766 / 1e3, propellant_share=v_rel_ms / (isp * 9.80665))


def case(c):
    kind, d, ph, sense = c
    s = aim(kind, d, ph, sense)
    if s:
        s.update(sensitivity(kind, s))
        s["cm_s_for_50km"] = 50 / s["km_per_cm_s"]
        s["mm_s_for_100m"] = 1.0 / s["km_per_cm_s"]
    return kind, s


CASES = [("EML2", d, 0.0, s) for d in (2, 3, 5, 8) for s in (1, -1)] + [("SEL1", d, ph, s) for d in (30, 50) for ph in (0.0, np.pi / 2, np.pi, 1.5 * np.pi) for s in (1, -1)]


def summary(pool=map):
    out = {"EML2": [], "SEL1": []}
    for kind, s in pool(case, CASES):
        if s:
            out[kind].append(s)
    v = min(r["arrive"] for r in out["EML2"]) * 1e3
    out["load_EML2_100kg_20_per_h"] = catcher_load(20, 100, v)
    return out
