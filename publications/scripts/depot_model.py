"""How many repair depots a ring of collectors needs (A-024; rq-2-7), and what L4/L5 costs to reach (rq-1-19).

A servicer flies along the ring from the nearest depot to a failed unit, works, and flies back. Range follows from its
tank and thrust. Two ways to cover distance s along the orbit in time T, both ending at rest:
  straight  accelerate half-way, brake half-way (short trips): velocity change 4 s / T, less with a coast
  drift     go to a slightly lower or higher orbit, drift, come back (long trips): 2 s / (3 T) with short burns
Real low-thrust trips lie between; least_dv() finds the best one by linear programming and is used for the table.
"""
from __future__ import annotations
import numpy as np
from scipy.optimize import linprog

MU, AU, YEAR, DAY, G0 = 1.32712440018e20, 1.495978707e11, 3.15576e7, 86400.0, 9.80665

INPUT = {
    "units": (100_000.0, 100_000.0, 100_000.0, "bom-2-1"),
    "fail_rate": (0.01, 0.02, 0.05, "per unit per year that needs a visit; rq-2-7 1-5%"),
    "isp": (1500.0, 1800.0, 2000.0, "s; bom-2-2"),
    "dry_kg": (180.0, 210.0, 250.0, "servicer; bom-2-2"),
    "gas_kg": (20.0, 28.0, 50.0, "electric propellant; GPT 20, Claude 28, simulator 50"),
    "cargo_kg": (20.0, 50.0, 150.0, "spare parts carried out, assumed"),
    "thrust_n": (0.10, 0.16, 0.24, "N; Claude 0.16, two 1-1.5 kW Hall thrusters"),
    "margin": (0.10, 0.20, 0.30, "propellant kept back for approach and chasing, assumed"),
    "work_days": (1.0, 3.0, 10.0, "at the unit, assumed"),
    "wait_days": (0.5, 2.0, 7.0, "finding the fault and loading the drone, assumed"),
    "unit_usd": (1.2e6, 2.0e6, 3.5e6, "bom-2-1: 120-350 G$ over 100,000 units"),
    "relay_usd": (5e6, 2.0e7, 4.5e7, "cost of the rest of the chain that idles with a unit: relays and receivers, ~6 T$ over 100,000 units is 60 M$; share that really idles assumed"),
    "life": (10.0, 20.0, 25.0, "years a unit earns its price"),
    "depot_usd": (5e7, 2e8, 1e9, "price of one depot over its life, assumed; no specification has one"),
    "drone_usd": (5e6, 5e6, 5e6, "bom-2-2"),
}
LOG = {"depot_usd", "relay_usd", "gas_kg", "cargo_kg"}


def draw(n, seed=1, **fixed):
    rng = np.random.default_rng(seed); p = {}
    for k, (lo, mo, hi, _) in INPUT.items():
        u = rng.random(n)
        if hi == lo:
            p[k] = np.full(n, lo); continue
        a, b, c = np.log([lo, mo, hi]) if k in LOG else (lo, mo, hi)
        f = (b - a) / (c - a)
        x = np.where(u < f, a + np.sqrt(u * (c - a) * (b - a)), c - np.sqrt((1 - u) * (c - a) * (c - b)))
        p[k] = np.exp(x) if k in LOG else x
    for k, v in fixed.items():
        p[k] = np.full(n, float(v))
    return p


def ring_length(r=0.7):
    return 2 * np.pi * r * AU


def period(r=0.7):
    return 2 * np.pi * np.sqrt((r * AU) ** 3 / MU)


def least_dv(T, s=1.0, r=0.7, accel=None, steps=160, dirs=16):
    """Least velocity change (m/s) to move `s` metres along the orbit in T seconds, rest to rest, in Hill's frame.
    `accel` caps the thrust; without it the burns may be short. Linear programme over thrust directions."""
    n = np.sqrt(MU / (r * AU) ** 3)
    h = T / steps
    tau = T - (np.arange(steps) + 0.5) * h                                # time from burn to arrival
    S, C = np.sin(n * tau), np.cos(n * tau)
    # x, y, vx, vy at the end per unit velocity change in x and in y
    Mx = np.stack([S / n, -2 / n * (1 - C), C, -2 * S])
    My = np.stack([2 / n * (1 - C), (4 * S - 3 * n * tau) / n, 2 * S, 4 * C - 3])
    a = np.arange(dirs) * 2 * np.pi / dirs
    A = (Mx[:, :, None] * np.cos(a) + My[:, :, None] * np.sin(a)).reshape(4, -1)
    scale = np.array([T, T, 1.0, 1.0])[:, None]
    v0 = s / T
    cap = None if accel is None else accel * h / v0
    kw = {} if cap is None else dict(A_ub=np.kron(np.eye(steps), np.ones(dirs)), b_ub=np.full(steps, cap))
    q = linprog(np.ones(A.shape[1]), A_eq=A / scale, b_eq=np.array([0, 1.0, 0, 0]), bounds=(0, None), method="highs", **kw)
    return q.fun * v0 if q.status == 0 else np.inf


_K = {}


def dv_factor(T, r=0.7):
    """least_dv x T / s without a thrust cap: 2 for a short trip with a coast, falling to 2/3 for long ones."""
    grid = _K.setdefault(r, None)
    if grid is None:
        x = np.concatenate([np.geomspace(0.01, 0.2, 6), np.linspace(0.25, 6, 70)])                                       # trip time in orbits
        _K[r] = grid = (np.log(x), np.array([least_dv(q * period(r), q * period(r), r) for q in x]))
    return np.interp(np.log(np.asarray(T) / period(r)), *grid)


def tank(p):
    """Velocity change for the way out (with cargo) and back, m/s."""
    end = p["dry_kg"]
    full = end + p["gas_kg"] + p["cargo_kg"]
    return p["isp"] * G0 * np.log(full / (end + p["cargo_kg"])) * (1 - p["margin"])


def reach(T, p, r=0.7):
    """Farthest unit (m) that can be reached in T seconds with half the tank, and with the thrust there is."""
    dv = tank(p) / 2
    m = p["dry_kg"] + p["gas_kg"] + p["cargo_kg"]
    a = p["thrust_n"] / m
    by_tank = dv * T / dv_factor(T, r)
    # a low thruster needs time to spend dv: burn time dv/a out of T; on a straight trip that costs part of the distance
    burn = np.minimum(dv / a, T)
    straight = np.where(dv / a >= T, a * T * T / 4, dv / 2 * (T - burn / 2))
    return np.where(T < 0.1 * period(r), straight, by_tank * np.clip(1 - burn / (2 * T), 0.5, 1))


def depots_for(days, p, r=0.7):
    """Depots round the ring so that the farthest unit is reached in `days`."""
    return np.maximum(np.ceil(ring_length(r) / (2 * reach(days * DAY, p, r))), 1)


def bill(days, p, r=0.7):
    """Yearly cost ($) of depots, drones and lost output when the farthest unit is reached in `days`; and its parts."""
    N = ring_length(r) / (2 * reach(days * DAY, p, r))
    faults = p["units"] * p["fail_rate"]
    down = days / 2 + p["wait_days"] + p["work_days"]                        # mean trip is half the longest
    lost = faults * down * DAY / YEAR * (p["unit_usd"] + p["relay_usd"]) / p["life"]
    drones = faults * (days + p["wait_days"] + p["work_days"]) * DAY / YEAR / 0.7        # half the longest trip, both ways; 70% busy
    cost = (np.maximum(N, 1) * p["depot_usd"] + np.maximum(drones, 2 * np.maximum(N, 1)) * p["drone_usd"]) / 15 + lost
    return dict(total=cost, depots=np.maximum(np.ceil(N), 1), drones=np.maximum(drones, 2 * np.maximum(N, 1)), down_days=down, lost_share=faults * down * DAY / YEAR / p["units"],
                gas_t=faults * p["gas_kg"] / 1e3)


def cheapest(p, r=0.7, days=np.geomspace(2, 700, 60)):
    b = [bill(d, p, r) for d in days]
    i = np.argmin([q["total"] for q in b], 0)
    j = np.arange(len(i))
    return dict(days=days[i], **{k: np.array([q[k] for q in b])[i, j] for k in b[0]})


def old_formula(spacing_km, inner=0.95, outer=1.05):
    """Depot count in the website's simulator: a filled disc of depots, not a ring."""
    km = AU / 1e3
    w = (outer - inner) * km
    around = int(2 * np.pi * (inner * km + w / 2) / spacing_km)
    return around, int(w / spacing_km), around * int(w / spacing_km)


# --- L4 and L5 --------------------------------------------------------------------------------------------------------

MU_E, R_E = 3.986004418e14, 6.3781e6
LEO = R_E + 300e3


def from_leo(v_inf):
    return np.sqrt(2 * MU_E / LEO + v_inf**2) - np.sqrt(MU_E / LEO)


def to_l45(point, orbits):
    """m/s and years from a 300 km orbit to rest at L4 (60 degrees ahead) or L5 (behind) after whole orbits."""
    T = 1 - 1 / (6 * orbits) if point == "L4" else 1 + 1 / (6 * orbits)     # period in years
    a = T ** (2 / 3)
    v = np.sqrt(MU / AU)
    dv = abs(np.sqrt(2 - 1 / a) - 1) * v
    return dict(point=point, orbits=orbits, years=T * orbits, after_escape=dv, at_arrival=dv, from_leo=from_leo(dv) + dv, from_escape=from_leo(dv) - from_leo(0) + dv)


def to_circle(r):
    """m/s from a 300 km orbit to a circular solar orbit at r AU, two burns."""
    v, a = np.sqrt(MU / AU), (1 + r) / 2
    dep = abs(np.sqrt(2 - 1 / a) - 1) * v
    arr = abs(np.sqrt(2 / r - 1 / a) - np.sqrt(1 / r)) * v
    return from_leo(dep) + arr


def orbit_table():
    return dict(l45=[to_l45(p, k) for p in ("L4", "L5") for k in (1, 2, 3, 4)], escape=from_leo(0.0),
                circles={str(r): to_circle(r) for r in (0.7, 0.5, 0.387)})
