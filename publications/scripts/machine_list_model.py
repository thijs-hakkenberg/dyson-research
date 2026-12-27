"""A self-copying factory as a list of steps, t of machine standing per t of finished machinery a year (A-056; rq-2-34), and dollars of robot per dollar
of pay (A-055; rq-2-38). Ranges are low, middle, high of a log-triangular draw. S: from a source. P: a source and an assumption. A: assumed."""
from __future__ import annotations
import numpy as np
import material_demand_model as M

MAZAK = dict(machines=60, robots=30, made=250 * 12, people=300, engineers=60)     # Kemelhor 1987, visit of February 1986, p. 274-275
# t of plant per t of finished machinery a year
STEPS = {
    "refining rock to metal and glass": ("P", (0.16, 0.40, 1.30), "0.40 t for 1 t of oxygen a year, 0.16 at 10 t (Schreiner 2015, molten regolith). Metal per t of oxygen 0.3-1, assumed"),
    "melting and casting": ("A", (0.02, 0.05, 0.15), "one green sand line of 5.6 t handles 18 t of sand an hour (DISA D1); furnaces, sand plant, cleaning assumed"),
    "rolling, forging, sheet, wire": ("A", (0.03, 0.08, 0.20), "no weight of a mill found with its output"),
    "machining and assembly": ("P", None, "60 machine tools and 30 robots make 3,000 machine tools a year; weights assumed"),
    "motors, cables, controls": ("A", (0.02, 0.06, 0.20), "about 4% of a machine is copper and electronics (EuP Lot 5); plant for it assumed"),
    "robots in place of people": ("P", None, "240 people without engineers, 3.3 jobs per robot, 1-4 t per robot with its cell"),
    "mining and hauling": ("A", (0.01, 0.03, 0.10), "assumed"),
    "power and radiators": ("P", None, "40-200 MJ per kg and 8-30 kg per kW, as in factory_fleet_model.stages"),
}
FRAME = (1.2, 1.5, 2.2)                         # building, tanks, spares and control on top; assumed
ROBOT = dict(price=(44e3, 66e3, 88e3), system=(2.5, 3.5, 5.0), jobs=(2.0, 3.3, 6.0), pay=(60e3, 80e3, 95e3))
# price per robot: Acemoglu & Restrepo 2020; total over price: 3-4 (NIST study), 2.5-5 across sources; jobs per robot: 3.3 for the country, about 6 near the plant (A&R), 2 in another study; pay with extras assumed


def draws(n=20_000, seed=14, busy=1.0):
    rng = np.random.default_rng(seed)
    t = lambda *v: M.tri(rng.random(n), *v, True)
    out = {k: t(*v[1]) for k, v in STEPS.items() if v[1]}
    own, made = t(6.0, 12.0, 25.0), t(3.0, 5.0, 8.0)                    # t per machine in the plant (25 t: average of EuP Lot 5; 6.6 t: 60 machines on sale), t per lathe sold; assumed
    ton = MAZAK["made"] * made
    out["machining and assembly"] = (MAZAK["machines"] * own + MAZAK["robots"] * 1.5) / ton * t(1.0, 1.5, 3.0)     # parts it buys machined elsewhere: assumed
    out["robots in place of people"] = 240 / t(*ROBOT["jobs"]) * t(1.0, 2.0, 4.0) / ton * t(1.5, 3.0, 6.0)           # people in the steps before it: assumed
    out["power and radiators"] = t(40.0, 80.0, 200.0) * 1e6 / (8766 * 3600) * t(8.0, 16.0, 30.0) / 1e3
    raw = sum(out.values())
    return out, 1 / (raw * t(*FRAME)) * busy, raw


def robot_dollars(n=20_000, seed=15):
    rng = np.random.default_rng(seed)
    t = lambda v: M.tri(rng.random(n), *v, True)
    return t(ROBOT["price"]) * t(ROBOT["system"]) / t(ROBOT["jobs"]) / t(ROBOT["pay"])
