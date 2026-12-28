"""Which launcher and which catcher fit together? (A-089). Earth and Moon as point masses on circles, frame turning with them; units: 384,400 km, 1/turning rate. Mirror image for the other pole."""
from __future__ import annotations
import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import least_squares
import lunar_catch_model as C

MU = C.MU_M / (C.MU_E + C.MU_M)
LU, TU = C.A_M, 1 / C.W_M                       # km, s
VU = LU / TU                                    # km/s
R0 = (C.R_M + 0.01) / LU
MOON = np.array([1 - MU, 0.0, 0.0])
DAY = C.DAY / TU


def rhs(t, y):
    x, yy, z, u, v, w = y
    a = ((x + MU) ** 2 + yy * yy + z * z) ** 1.5
    b = ((x - 1 + MU) ** 2 + yy * yy + z * z) ** 1.5
    return (u, v, w, 2 * v + x - (1 - MU) * (x + MU) / a - MU * (x - 1 + MU) / b, -2 * u + yy - (1 - MU) * yy / a - MU * yy / b, -(1 - MU) * z / a - MU * z / b)


def fly(y0, t, rtol=1e-9, **k):
    return solve_ivp(rhs, (0, t), y0, rtol=rtol, atol=rtol / 10, method="DOP853", **k)


def halo(z0=-0.1821, x0=1.022, v0=-0.1033, half=0.755):
    """Orbit high over the south pole, about the one planned for the Gateway: starts at its top, crosses the plane y = 0 at right angles twice. Returns state at the top and period."""
    f = lambda q: fly([q[0], 0, z0, 0, q[1], 0], q[2], 1e-11).y[[1, 3, 5], -1]
    r = least_squares(f, [x0, v0, half], x_scale=[0.01, 0.01, 0.1], xtol=1e-14, ftol=1e-14, gtol=1e-14)
    return np.array([r.x[0], 0, z0, 0, r.x[1], 0]), 2 * r.x[2], float(np.abs(r.fun).max())


def level_from_north(v, head, rise=0.0):
    """State after a throw from the north pole: v km/s, heading and rise in rad."""
    d = np.array([np.cos(rise) * np.cos(head), np.cos(rise) * np.sin(head), np.sin(rise)])
    return np.concatenate([MOON + [0, 0, R0], v / VU * d])


def meet(target, rise=0.0):
    """Level throw that meets the point `target` (state, turning frame). Slowest arrival of the solutions found, or None."""
    best = None
    for h in np.radians((-150, -90, -30, 30, 90, 150)):
        for days in (1.0, 2.0):
            f = lambda q: (fly(level_from_north(q[0], q[1], rise), q[2] * DAY, 1e-8).y[:3, -1] - target[:3]) * 100
            r = least_squares(f, [2.39, h, days], x_scale=[0.02, 0.3, 0.5], bounds=([2.3, -9, 0.3], [3.0, 9, 8]), max_nfev=25)
            if np.linalg.norm(r.fun) / 100 * LU > 5:
                continue
            y = fly(level_from_north(r.x[0], r.x[1], rise), r.x[2] * DAY).y[:, -1]
            s = dict(v=float(r.x[0]), heading=float(np.degrees(r.x[1]) % 360), days=float(r.x[2]), arrive_ms=float(np.linalg.norm(y[3:] - target[3:]) * VU * 1e3))
            if best is None or s["arrive_ms"] < best["arrive_ms"]:
                best = s
    return best


def orbit(points=40):
    y0, T, err = halo()
    s = fly(y0, T, t_eval=np.linspace(0, T, points, endpoint=False))
    d = np.linalg.norm(s.y[:3].T - MOON, axis=1) * LU
    return s.y.T, T / DAY, d, err


def open_share(rows, days, limit=50.0):
    """rows: per point of the orbit (evenly spaced in time) a throw or None. One heading for the track, speed free: a heading off by a costs the package v x a.
    Best share of the time over all headings, and hours per turn."""
    n = len(rows)
    best = 0.0
    fine = np.radians(np.arange(0, 360, 0.25))
    H, V = [], []                                                   # between neighbouring points the heading runs evenly: 50 steps
    for i in range(n):
        a, b = rows[i], rows[(i + 1) % n]
        if a and b:
            da = (np.radians(b["heading"] - a["heading"]) + np.pi) % (2 * np.pi) - np.pi
            H.append(np.radians(a["heading"]) + da * np.linspace(0, 1, 50)); V.append(np.full(50, a["v"] * 1e3))
    if not H:
        return 0.0, 0.0
    H, V = np.concatenate(H), np.concatenate(V)
    for h in fine:
        off = np.abs((H - h + np.pi) % (2 * np.pi) - np.pi)
        best = max(best, float((V * off <= limit).sum()) / (50 * n))
    return best, best * days * 24


# ---------- hauling (way 1) ----------
def haul(n=20_000, seed=89, cargo=17_500.0):
    """Trucks, their mass (t) and the power for `cargo` t a year from the pole to a launcher near the equator. All assumed."""
    rng = np.random.default_rng(seed)
    tri = lambda *v: rng.triangular(*v, n)
    km = tri(1800, 2000, 2700) * tri(1.1, 1.3, 1.6)                 # over the surface, with detours
    speed, load = tri(5, 10, 20), tri(5, 15, 30)                    # km/h, t
    own = tri(0.4, 0.7, 1.2)                                        # t of truck per t of load
    up = tri(0.4, 0.6, 0.8)                                         # share of the time on the road: nights, repair
    trips = 8766 * up * speed / (2 * km)
    trucks = cargo / (load * trips)
    mj = tri(0.05, 0.1, 0.2) * 1.62 * km * 1e3 * (1 + 2 * own) / 1e6     # MJ per kg of cargo, there and back
    return dict(trucks=trucks, truck_t=trucks * load * own, kw=mj * cargo * 1e3 / 3.156e7 * 1e3, km=km)
