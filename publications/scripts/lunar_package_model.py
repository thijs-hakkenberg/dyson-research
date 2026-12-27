"""Seventeenth batch: package strength and a throw from any latitude (A-014), Phase 0A on one basis (A-009). SI unless said; ranges low, middle, high, assumed unless a source is named."""
from __future__ import annotations
import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import least_squares
import lunar_catch_model as C

G = 9.81
MASS, SIZE = 100.0, (0.66, 0.62)              # kg; diameter and length in the plan
SOLID = (2.9e3, 3.0e3, 3.1e3)
PORE = {"as drawn (foam)": None, "dense": (0.05, 0.15, 0.30)}
SIGMA0 = (150.0, 200.0, 260.0)                # MPa compression without pores; 219 at 1.4%, 85 at 12% (Indyk and Benaroya 2017, search result)
PORE_B = (4.0, 6.0, 9.0)                      # strength falls as exp(-b x porosity)
TENSION = (0.08, 0.12, 0.25)                  # tension over compression; brittle ceramics
WEIBULL = (5.0, 8.0, 15.0)
SPECIMEN = 1e-5                               # m3, a test piece
E0 = (20.0, 40.0, 80.0)                       # GPa without pores; 13-31 GPa measured (search results)
ALPHA = (5e-6, 7e-6, 9e-6)                    # per K, basalt
FLUX = (200.0, 450.0, 900.0)                  # W/m2 into or out of the skin on going into sun or shade: 1,361 x 0.85 less radiation; 460 radiated at 300 K
COND = (0.8, 1.5, 2.5)                        # W/m K of dense basalt; falls with pores as (1 - pore)^1.5; assumed
SF = 1.5


def tri(rng, v, n):
    return rng.triangular(*v, n)


def package(kind, n=20_000, seed=17):
    """Stress over allowed stress, per load."""
    rng = np.random.default_rng(seed)
    solid = tri(rng, SOLID, n)
    d, l = SIZE
    rho0 = MASS / (np.pi / 4 * d * d * l)
    pore = 1 - rho0 / solid if PORE[kind] is None else tri(rng, PORE[kind], n)
    rho = solid * (1 - pore)
    shrink = (MASS / (rho * np.pi / 4 * d * d * l)) ** (1 / 3)
    d, l = d * shrink, l * shrink
    b = tri(rng, PORE_B, n)
    comp = tri(rng, SIGMA0, n) * np.exp(-b * pore)                                     # MPa
    vol = MASS / rho
    m = tri(rng, WEIBULL, n)
    tens = comp * tri(rng, TENSION, n) * (SPECIMEN / vol) ** (1 / m)
    e = tri(rng, E0, n) * (1 - pore) ** 2 * 1e3                                        # MPa, open-cell rule
    out = dict(diameter=d, length=l, tension=tens)
    for g in (100, 500):
        a = g * G
        out[f"{g} g, pushed at the base"] = rho * a * l / 1e6 / comp * SF
        out[f"{g} g, held at the sides"] = 0.3 * rho * a * d / 1e6 / tens * SF              # splitting across the diameter: some 0.2-0.4 rho a d
        out[f"{g} g, held at the ends"] = rho * a * l * l / d / 1e6 / tens * SF              # beam: w l2/8 over pi d3/32 with w = rho a pi d2/4
    step = np.minimum(tri(rng, FLUX, n) * d / 2 / (2 * tri(rng, COND, n) * (1 - pore) ** 1.5), 250.0)     # K between skin and core: q R / 2k, at most the whole swing
    out["skin to core, K"] = step
    out["heat in flight"] = e * tri(rng, ALPHA, n) * step / (2 * (1 - 0.25)) / tens * SF
    return out


def stop(v=(150.0, 430.0), g=100.0):
    """m to stop a package at the catch, and the pressure (MPa) if it hits a wall at 2,500 kg/m3 instead."""
    return [x * x / (2 * g * G) for x in v], [2500 * x * x / 1e6 for x in v]


# ---------- the throw ----------
def rhs(t, y):
    x = y[:3]
    m = np.append(C.moon(t)[0], 0.0)
    s = np.append(C.sun(t, 0.0), 0.0)
    dm, ds = x - m, x - s
    a = -C.MU_E * x / (x @ x) ** 1.5 - C.MU_M * dm / (dm @ dm) ** 1.5 - C.MU_M / C.A_M ** 3 * m - C.MU_S * ds / (ds @ ds) ** 1.5 - C.MU_S / C.A_S ** 3 * s
    return np.concatenate([y[3:], a])


def start(lat, lon, v, elev, head):
    """lat, lon (0 = far side), elevation and heading (0 = north, 90 = east) in rad; km, km/s."""
    m, vm = C.moon(0.0)
    up = np.array([np.cos(lat) * np.cos(lon), np.cos(lat) * np.sin(lon), np.sin(lat)])
    north = np.array([-np.sin(lat) * np.cos(lon), -np.sin(lat) * np.sin(lon), np.cos(lat)])
    east = np.cross(north, up)
    u = np.cos(elev) * (np.cos(head) * north + np.sin(head) * east) + np.sin(elev) * up
    return np.concatenate([np.append(m, 0) + (C.R_M + 0.01) * up, np.append(vm, 0) + v * u])


def goal(tof):
    p, v = C.target("EML2", tof, 0.0)
    return np.append(p, 0.0), np.append(v, 0.0)


def end(lat, lon, v, elev, head, tof, rtol=1e-9):
    return solve_ivp(rhs, (0, tof), start(lat, lon, v, elev, head), rtol=rtol, atol=rtol * 10, method="DOP853").y[:, -1]


def throw(lat_deg, days, elev_deg=0.0):
    """Slowest throw at this elevation that reaches L2 after `days`, free in longitude, speed and heading. None if there is none."""
    lat, tof, el = np.radians(lat_deg), days * C.DAY, np.radians(elev_deg)
    tp, tv = goal(tof)
    best = None
    for lon in np.radians((-120, 0, 120) if abs(lat_deg) > 80 else (-120, -60, 0, 60, 120, 180)):
        for h in np.radians((0, 90, 180, 270)):
            f = lambda x: (end(lat, x[0], x[1], el, x[2], tof, 1e-7)[:3] - tp) / 1e3
            try:
                r = least_squares(f, [lon, 2.38, h], x_scale=[0.3, 0.02, 0.3], bounds=([-9, 2.2, -9], [9, 2.9, 9]), max_nfev=25)
            except np.linalg.LinAlgError:
                continue
            if r.cost < 1e-2 and (best is None or r.x[1] < best["v"] - 1e-6):
                y = end(lat, *r.x[:2], el, r.x[2], tof)
                a, b = (end(lat, r.x[0], r.x[1] + s * 1e-5, el, r.x[2], tof)[:3] for s in (1, -1))
                best = dict(v=float(r.x[1]), lon=float(np.degrees(r.x[0]) % 360), heading=float(np.degrees(r.x[2]) % 360), arrive_ms=float(np.linalg.norm(y[3:] - tv) * 1e3), km_per_cm_s=float(np.linalg.norm(a - b) / 2))
    return best


def level_from_pole(v, hours=200):
    """A level throw from the north pole: angle from the launch pole and speed against the turning Earth-Moon frame when it is as far from the Moon as L2 (64,500 km), and after how many days."""
    e = lambda t, y: np.linalg.norm(y[:3] - np.append(C.moon(t)[0], 0)) - C.EML2
    e.terminal = True
    s = solve_ivp(rhs, (0, hours * 3600), start(np.radians(90), 0.0, v, 0.0, 0.0), rtol=1e-9, atol=1e-8, events=e, method="DOP853")
    if not len(s.t_events[0]):
        return None
    t, y = s.t_events[0][0], s.y_events[0][0]
    m, vm = C.moon(t)
    d = y[:3] - np.append(m, 0)
    u = y[3:] - np.append(vm, 0) - np.cross([0, 0, C.W_M], d)
    return dict(days=float(t / C.DAY), angle=float(np.degrees(np.arccos(d[2] / np.linalg.norm(d)))), ms=float(np.linalg.norm(u) * 1e3))


def steepness(lat_deg, days):
    """Flattest track (deg above level) from this latitude that reaches L2 after `days`: speed, longitude, heading and rise free, a small weight on the rise."""
    lat, tof = np.radians(lat_deg), days * C.DAY
    tp, tv = goal(tof)
    best = None
    for lon in np.radians((-120, 0, 120)):
        for h in np.radians((0, 120, 240)):
            f = lambda x: np.append((end(lat, x[0], x[1], x[2], x[3], tof, 1e-7)[:3] - tp) / 1e3, 0.02 * x[2])
            r = least_squares(f, [lon, 2.38, 0.5, h], x_scale=[0.3, 0.02, 0.2, 0.3], bounds=([-9, 2.2, 0, -9], [9, 2.9, 1.55, 9]), max_nfev=40)
            miss = float(np.linalg.norm(r.fun[:3]) * 1e3)
            if miss < 100 and (best is None or r.x[2] < best[0].x[2] - 1e-3):
                best = (r, miss)
    if best is None:
        return None, None
    x = best[0].x.copy()
    for step in np.radians((8.0, 2.0, 0.5)):                       # walk down: same aim with a flatter track, from the last solution
        while x[2] > 0:
            el = max(x[2] - step, 0.0)
            f = lambda z: (end(lat, z[0], z[1], el, z[2], tof, 1e-7)[:3] - tp) / 1e3
            r = least_squares(f, [x[0], x[1], x[3]], x_scale=[0.3, 0.02, 0.3], bounds=([-20, 2.2, -20], [20, 2.9, 20]), max_nfev=25)
            miss = float(np.linalg.norm(r.fun) * 1e3)
            if miss > 1.0:
                break
            x, best = np.array([r.x[0], r.x[1], el, r.x[2]]), (r, miss)
    lon, v, el, h = x
    y = end(lat, lon, v, el, h, tof)
    a, b = (end(lat, lon, v + s * 1e-5, el, h, tof)[:3] for s in (1, -1))
    return round(float(np.degrees(el)), 1), dict(v=float(v), lon=float(np.degrees(lon) % 360), heading=float(np.degrees(h) % 360), arrive_ms=float(np.linalg.norm(y[3:] - tv) * 1e3), km_per_cm_s=float(np.linalg.norm(a - b) / 2), miss_km=best[1])


# ---------- Phase 0A (A-009) ----------
def phase0a(growth=(1.3, 2.0), years=None, manage=(0.10, 0.125, 0.15), n=20_000, seed=9):
    """$ of 0A per draw. years: None: from the schedule model; else a number."""
    import phase0_cost_risk as R
    import phase1_start_model as S
    s = R.Settings(n=n, seed=seed, growth=growth)
    lines = {k: v[0] for k, v in R.sample_lines(R.load_bom(), s).items()}
    rng = np.random.default_rng(seed + 1)
    y = rng.permutation(np.resize(schedule_years(S), n)) if years is None else np.full(n, float(years))
    x = {k: v * (y / R.ASSUMED_0A_YEARS if k in R.RUN_RATE_0A else (0.7 + 0.3 * y / 7.0) if k == "bom-0-11" else 1.0) for k, v in lines.items()}
    dev = sum(v for k, v in x.items() if k not in R.NO_GROWTH)
    return sum(x.values()) + dev * rng.triangular(*manage, n), y


_Y = {}


def schedule_years(S):
    if "y" not in _Y:
        _Y["y"] = S.phase0(S.draw())["kdp"]
    return _Y["y"]
