"""Paper 01 recheck (A-029): Earth launch against local production with equal delivery dates and one price for the truss.

A second, faster writing of the cost equations in `isru_model.py`, evaluated on the paper's own random draws
(`isru_mc.sample_mc_params`), so every variant sees the same draws. Tests hold it against `find_crossover`.
"""
from __future__ import annotations
import numpy as np
from isru_model import BASELINE

LN2 = np.log(2.0)
SPACECRAFT = (50e6, 100e6)      # $ for the first unit, the range the Monte Carlo of the paper uses
TRUSS = (15e6, 30e6)            # $ for the first unit of "simpler commodity structures (beams, trusses)", paper section 3.1
BLEND = 75e6 / 22.5e6           # spacecraft-class over truss-class first unit, middle of both ranges


def unit_costs(q, ns, first=SPACECRAFT, isru_first=1.0, plateau=True, lr_e=None, mass=1.0):
    """Undiscounted cost of unit n on both routes, for one draw q. The draw's place in the first-unit range is kept."""
    ln = np.log(ns)
    p = {**BASELINE, **q}
    m = p["m"] * mass
    c1 = first[0] + (p["C_mfg1"] - 50e6) / 50e6 * (first[1] - first[0])
    b = np.log(lr_e or p["LR_E"]) / LN2
    nb, damp = int(p["n_break_earth"]), p["eta_earth"] if plateau else 1.0
    shape = np.exp(b * np.where(ns <= nb, ln, (1 - damp) * np.log(nb) + damp * ln))
    launch = p["p_fuel"] + max(p["p_launch"] - p["p_fuel"], 0) * np.exp(p["b_L"] * ln)
    earth = p["C_mat"] + (c1 - p["C_mat"]) * shape + m * launch
    ops1 = p["C_ops1"] * isru_first
    floor = p["C_floor"] if p["C_floor"] < ops1 else 0.1 * ops1
    own = p["alpha"] * (floor + (ops1 - floor) * np.exp(np.log(p["LR_I"]) / LN2 * ln) + m * p["p_transport"])
    fv = p["vitamin_frac_floor"] + (p["vitamin_frac"] - p["vitamin_frac_floor"]) * np.exp(-ns / p["vitamin_decay_n"])
    return earth, (1 - fv) * own + fv * m * (launch + p["c_vitamin_kg"])


def dates(q, ns, rate=1.0):
    """Delivery dates (Earth as in the paper, ISRU), years from programme start."""
    full = q["prod_rate"] * rate
    x = 2.0 * ns / (full * q["availability"])
    made = q["t0"] + 0.5 * (x + np.log(2.0 - np.exp(-x)))
    return ns / full, made + q["tau_transport"]


def capital(K, t0, r, clamp=True):
    """Five yearly payments ending at t0. The equation in the paper has no floor at t = 0; the code does (clamp)."""
    t = t0 - 5 + np.arange(5.0)
    return K / 5 * ((1 + r) ** -(np.maximum(t, 0) if clamp else t)).sum()


def compare(q, ns, costs, r=0.05, common=False, clamp=True, k=1.0, rate=1.0, dn=1.0):
    """Cumulative present value of both routes at every unit number in ns; dn is the number of units each entry stands for."""
    tE, tI = dates(q, ns, rate)
    d = np.exp(-np.log1p(r) * tI)
    dE = d if common else np.exp(-np.log1p(r) * tE)
    return np.cumsum(costs[0] * dE * dn), capital(q["K"] * k, q["t0"], r, clamp) + np.cumsum(costs[1] * d * dn)


def first_crossing(earth, isru, ns):
    hit = np.flatnonzero(isru <= earth)
    return float(ns[hit[0]]) if len(hit) else np.inf
