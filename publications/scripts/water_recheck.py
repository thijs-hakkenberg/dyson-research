"""Paper 05 recheck (A-033): the archived water cost model and the model the paper prints, on the same random draws.

`water_extraction_model.py` is left as it is, so the printed 90.4% stays reproducible. This module evaluates the same
cost equations for whole arrays of draws, with one switch per difference between paper and code:

  inputs      'code' or 'printed' (Tables 2 and 3 of version b: lunar vehicle 20 t, $100-400M, 25-100 trips,
              Isp 400-480 s; asteroid vehicle 5-20 trips)
  payload     'exp' = exp(-dv/ve), what the code runs and what gives the 83.2% in the text;
              'printed' = 1-exp(-dv/ve), the equation in the text, which is the propellant fraction
  transit     'code' = r * transport cost * min(2 tau, 1 yr); 'printed' = whole delivered cost * ((1+r)^tau - 1); 'none'
  production  'code' = target capped by extraction rate * availability * yield; 'printed' = the ramp equation, no cap
  trips       'lifetime' = the sampled number of trips; 'in_program' = no more round trips than fit in the programme
  fleet       'both' = fleet capital and vehicle cost per trip (as code and paper); 'per_trip' = fleet capital dropped
  thrust      multiplies the assumed 2 N of the asteroid vehicle
"""
from __future__ import annotations
import numpy as np
from water_extraction_model import ASTEROID_BASELINE, LUNAR_BASELINE, G0
from water_extraction_mc import ASTEROID_DISTRIBUTIONS, LUNAR_DISTRIBUTIONS

YEAR = 365.25 * 86400
BASE = {"nea": ASTEROID_BASELINE, "lunar": LUNAR_BASELINE}
CODE_RANGE = {"nea": {n: (a, b) for n, _, a, b in ASTEROID_DISTRIBUTIONS},
              "lunar": {n: (a, b) for n, _, a, b in LUNAR_DISTRIBUTIONS}}
PRINTED_BASE = {"nea": {"vehicle_lifetime_trips": 10},
                "lunar": {"vehicle_capacity_kg": 20_000, "vehicle_cost": 200e6, "vehicle_lifetime_trips": 50,
                          "delta_v_to_L4L5": 2.4}}
PRINTED_RANGE = {"nea": {"vehicle_lifetime_trips": (5, 20)},
                 "lunar": {"Isp": (400, 480), "vehicle_cost": (100e6, 400e6), "vehicle_lifetime_trips": (25, 100)}}
ARCHIVED = dict(inputs="code", payload="exp", transit="code", production="code", trips="lifetime", fleet="both", thrust=1.0)


def baseline(source, inputs="code"):
    return {**BASE[source], **(PRINTED_BASE[source] if inputs == "printed" else {})}


def draw(source, u, inputs="code"):
    """Parameters for unit draws u of shape (n, k); the same u is used under every setting."""
    ranges = {**CODE_RANGE[source], **(PRINTED_RANGE[source] if inputs == "printed" else {})}
    p = baseline(source, inputs)
    for i, (k, (a, b)) in enumerate(ranges.items()):
        p[k] = a + u[:, i] * (b - a)
    return p


def trip_years(p, thrust=1.0):
    return 1.5 * p["vehicle_capacity_kg"] * p["delta_v_to_L4L5"] * 1e3 / (p["thrust_N"] * thrust) / YEAR


def cost_per_kg(p, *, payload="exp", transit="code", production="code", trips="lifetime", fleet="both", thrust=1.0,
                inputs=None):
    """Discounted programme cost over undiscounted kg, the paper's metric. p may hold arrays."""
    yr = np.arange(p["program_years"], dtype=float)[:, None]
    ramp = p["target_annual_kg"] / (1 + np.exp(-2.0 * (yr - p["ramp_years"] / 2)))
    cap = p["extraction_rate_kg_per_hr"] * p["availability"] * 8760 * p["extraction_yield"]
    prod = np.minimum(ramp, cap) if production == "code" else ramp + 0 * np.asarray(cap)
    q = np.cumsum(prod, axis=0)
    e = np.exp(-p["delta_v_to_L4L5"] * 1e3 / (p["Isp"] * G0))
    f = e if payload == "exp" else 1 - e
    load = p["vehicle_capacity_kg"] * f
    tau = trip_years(p, thrust if p["thrust_N"] < 1000 else 1.0)
    n = p["vehicle_lifetime_trips"]
    if trips == "in_program":
        n = np.minimum(n, np.maximum(p["program_years"] / (2 * tau), 1))
    haul = (p["vehicle_cost"] / n + load * (1 / f - 1) * p["propellant_cost_per_kg"] + p["ops_cost_per_trip"]) / load
    if transit == "code":
        haul = haul * (1 + p["r"] * np.minimum(2 * tau, 1.0))
    ops = p["C_ops_per_kg"] * np.maximum(q / 1000, 1) ** (np.log(p["LR_ops"]) / np.log(2))
    capital = p["K_extraction"] + p["K_anchoring"] + p["K_processing"] + p.get("K_surface_base", 0)
    if fleet == "both":
        capital = capital + p["K_transport"]
    c = (capital + ((ops + haul) * prod * (1 + p["r"]) ** -yr).sum(0)) / q[-1]
    return c * (1 + p["r"]) ** tau if transit == "printed" else c


def compare(uA, uL, **setting):
    s = {**ARCHIVED, **setting}
    a = cost_per_kg(draw("nea", uA, s["inputs"]), **s)
    l = cost_per_kg(draw("lunar", uL, s["inputs"]), **s)
    return a, l


def draws(n, seed=42):
    rng = np.random.default_rng(seed)
    return rng.random((n, len(CODE_RANGE["nea"]))), rng.random((n, len(CODE_RANGE["lunar"])))
