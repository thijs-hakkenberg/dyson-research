"""One flat ring, a rope of orbits that never cross, or crossing orbits? (A-045; rq-2-30, rq-1-19)

The rope: every unit has the same orbit time, an ellipse of size A = e, a tilt i = A, with the point nearest the Sun and the line of nodes tied together
(argument of perihelion the same for all). In the linear theory of close orbits the cross-section of all these orbits then turns as one stiff disc,
one turn per revolution, so no two orbits touch. All orbits are fixed curves in space: a unit that drifts along its own orbit meets nobody either.
Lengths in units of the orbit radius unless noted; angles in radians.
"""
from __future__ import annotations
import numpy as np
import one_percent_model as P
import swarm_orbit_model as O

R = 0.81
KM = O.AU / 1e3
RING_KM = 2 * np.pi * R * KM
YEAR = O.YEAR


def orbit_radius_height(u, w, theta, tilt_over_ecc=1.0):
    """Where the orbit with centre-line offset (u, w) stands at azimuth theta: distance from the axis and height, exact Kepler ellipse.
    (u, w) = A (cos c, sin c) names the orbit. Same period for all: half axis 1."""
    A = np.hypot(u, w)
    c = np.arctan2(w, u)
    peri, node, inc = np.pi - c, -c, A * tilt_over_ecc                # x = A cos(theta + c), z = A sin(theta + c) to first order
    t = theta - node
    arg = np.arctan2(np.sin(t), np.cos(t) * np.cos(inc))             # angle from the node inside the orbit plane, for this azimuth
    r = (1 - A**2) / (1 + A * np.cos(arg - (peri - node)))
    z = r * np.sin(arg) * np.sin(inc)
    return np.sqrt(np.maximum(r**2 - z**2, 0)), z


def squeeze(A, n=721, rings=12, tilt_over_ecc=1.0):
    """Smallest distance between neighbouring orbits anywhere, over the distance they have in the centre of the rope. 0 means they touch.
    From the derivative of the map (u, w) -> (distance, height), smallest singular value, over the whole rope up to size A."""
    th = np.linspace(0, 2 * np.pi, n)[:, None, None]
    a = np.linspace(A / rings, A, rings)[None, :, None]
    c = np.linspace(0, 2 * np.pi, 72, endpoint=False)[None, None, :]
    u, w, h = a * np.cos(c), a * np.sin(c), 1e-6
    f = lambda du, dw: np.stack(orbit_radius_height(u + du, w + dw, th, tilt_over_ecc))
    J = np.stack([(f(h, 0) - f(-h, 0)) / (2 * h), (f(0, h) - f(0, -h)) / (2 * h)], 1)     # 2 x 2 x ...
    a_, b_, c_, d_ = J[0, 0], J[0, 1], J[1, 0], J[1, 1]
    s = a_**2 + b_**2 + c_**2 + d_**2
    det = a_ * d_ - b_ * c_
    low = np.sqrt(np.maximum((s - np.sqrt(np.maximum(s**2 - 4 * det**2, 0))) / 2, 0))
    return float(low.min()), float(det.min())


def closest_pair(A, orbits=400, n=360, seed=4):
    """Second method, no derivative: orbits spread over the rope as evenly as sunflower seeds; smallest distance at equal azimuth, over the smallest at the start."""
    k = np.arange(orbits) + 0.5
    rad, ang = A * np.sqrt(k / orbits), k * np.pi * (3 - np.sqrt(5))
    u, w = rad * np.cos(ang), rad * np.sin(ang)
    pair = lambda x, z: np.sqrt((x[:, None] - x[None]) ** 2 + (z[:, None] - z[None]) ** 2)[np.triu_indices(orbits, 1)]
    start = pair(u, w)
    near = start < 3 * start.min()                                   # pairs that begin far apart are checked too, below
    worst, any_ = np.inf, np.inf
    for t in np.linspace(0, 2 * np.pi, n, endpoint=False):
        d = pair(*orbit_radius_height(u, w, t))
        worst, any_ = min(worst, (d[near] / start[near]).min()), min(any_, d.min())
    return float(worst), float(any_ / start.min())


def share_caught(A, depth):
    """Share of the Sun's light a rope of half thickness A catches. depth: covering of its middle, seen from the Sun (units in the way of a ray)."""
    b = np.linspace(-1, 1, 4001)
    return float(np.sin(A) * np.trapezoid(1 - np.exp(-depth * np.sqrt(1 - b**2)), b) / 2)


def rope_for(share, depth=2.0, unit_m2=P.UNIT):
    """Half thickness, units and mean distance for this share of the Sun."""
    A = share / share_caught(1e-4, depth) * 1e-4
    area = 4 * np.pi * (R * O.AU) ** 2 * np.sin(A) * depth * np.pi / 4          # covering averaged over the band
    units = area / unit_m2
    vol = np.pi * (A * R * KM) ** 2 * RING_KM
    return dict(half_thickness_km=A * R * KM, A=A, units=units, distance_km=(vol / units) ** (1 / 3), light_wasted=1 - share * 4 * np.pi * (R * O.AU) ** 2 / area)


def true_from_mean(M, e):
    E = M + e * np.sin(M)
    for _ in range(20):
        E = E - (E - e * np.sin(E) - M) / (1 - e * np.cos(E))
    return 2 * np.arctan2(np.sqrt(1 + e) * np.sin(E / 2), np.sqrt(1 - e) * np.cos(E / 2))


def elements(lam, u, w):
    """Mean place along the ring and orbit name -> arguments of swarm_orbit_model.fly."""
    A, c = np.hypot(u, w), np.arctan2(w, u)
    peri, node = np.pi - c, -c
    nu = true_from_mean(lam - peri, A)
    return dict(r=np.full_like(A, R), angle=nu + peri, tilt=A.copy(), node=node, ecc=A, peri=peri)


def flown(A, places=40, gap=1e-5, years=25.0, planets=True, seed=5, dt=0.5, dead_light=None):
    """Neighbours in three directions, flown with the planets. Returns the smallest distance between paths over the design
    distance, and relative speed. gap in units of the radius; results are shares, so its size does not matter while small."""
    rng = np.random.default_rng(seed)
    lam, c, a = rng.uniform(0, 2 * np.pi, places), rng.uniform(0, 2 * np.pi, places), A * np.sqrt(rng.uniform(0.05, 1, places))
    u, w = a * np.cos(c), a * np.sin(c)
    L, U, W = [np.concatenate([x + d for d in ds]) for x, ds in ((lam, (0, gap, 0, 0)), (u, (0, 0, gap, 0)), (w, (0, 0, 0, gap)))]
    res = {}
    for name, bodies in (("with", ("venus", "earth", "jupiter")), ("without", ())):
        T, X, V, _ = O.fly(**elements(L, U, W), beta=1.37e-3, rec=0.0, years=years, dt=dt * O.DAY, every=10, bodies=bodies, ease=5.0 if bodies else 0.0)
        X, V = X.reshape(len(T), 3, 4, places), V.reshape(len(T), 3, 4, places)
        res[name] = np.linalg.norm(X[:, :, 1:] - X[:, :, :1], axis=1) / (gap * R), np.linalg.norm(V[:, :, 1:] - V[:, :, :1], axis=1) / (gap * O.AU)
        res[name + "_vec"] = (X[:, :, 1:] - X[:, :, :1]) / (gap * R)
        res[name + "_v"] = V[:, :, 0] / np.linalg.norm(V[:, :, 0], axis=1, keepdims=True)
    out = {}
    for name in ("without", "with"):
        D = np.moveaxis(res[name + "_vec"], 2, -1)                    # time, xyz, place, direction (along the ring, u, w): the map from pattern to space
        vel = res[name + "_v"]
        D = D - vel[..., None] * (vel[..., None] * D).sum(1, keepdims=True)      # only what is across the path: units may slide along their own orbit
        low = np.linalg.svd(np.moveaxis(D[..., 1:], 1, 2), compute_uv=False)[..., -1]
        out[name] = dict(paths_closest=float(low.min()), median_place=float(np.median(low.min(0))), last_year=float(low[T > (years - 1) * YEAR].min()))
        out[name]["same_path_apart"] = float(np.linalg.norm(D[..., 0], axis=1).max())     # units on one orbit: how far their paths part, per distance along it
        out[name]["slide_along"] = float(res[name][0].max())
    out["speed_m_s_per_km"] = float(np.percentile(res["with"][1], 90) * 1e3)
    return out


def dead_unit(share, depth=1.0, beta=1.37e-3):
    """A dead unit that tumbles loses the push of the light and falls into another orbit, through the rope. Years until it is struck, speed, and days
    it may stay under the plan's limit. A dead unit that keeps facing the Sun stays on its own path and is not counted here."""
    v = np.sqrt(O.MU / (R * O.AU))
    speed = np.sqrt(2) * beta * v                                    # new ellipse of size beta: 1 to 2 beta v around the orbit
    d = rope_for(share, depth)["distance_km"] * 1e3
    inside = min(1.0, share_caught(1e-4, depth) and rope_for(share, depth)["A"] / (2 * beta))      # it may swing out of a thin rope
    rate = P.UNIT / 2 * speed / d**3 * inside * YEAR
    return dict(years_to_a_hit=1 / rate, speed_m_s=speed, J_per_kg=speed**2 / 8, days_allowed=1e-4 / 0.05 / rate * 365.25)


def crossing_hits(units):
    """Free crossing orbits, nobody steers: hits per unit a year."""
    share = units * P.UNIT / (4 * np.pi * (R * O.AU) ** 2)
    return 1 / P.hit_years(share)
