"""Collectors that steer (A-024; rq-1-6, rq-1-2, rq-1-37): spacing, steering effort and Venus.

Three separate questions, each with its own small model:
  hold()      two healthy neighbours: how well do they keep their distance, and what does it cost?
  failures()  a unit stops steering: does it hit a neighbour, and can the neighbour get out of the way?
  ring()      what do the planets do to a ring of units near 0.7 AU?

Frame: x away from the Sun, y along the orbit, z out of the orbit plane; Hill's equations for relative motion.
Screening model. INPUT holds triangular ranges (low, mode, high) with a source; "assumed" means judgement.
"""
from __future__ import annotations
import numpy as np

MU = 1.32712440018e20
AU = 1.495978707e11
C = 299792458.0
S0 = 1361.0
YEAR = 3.15576e7
DAY = 86400.0
G0 = 9.80665

INPUT = {
    "film_kg": (0.085, 0.20, 0.50, "kg/m2, as in earth_power_options.py (rq-2-33 range, mode assumed)"),
    "emitter_kg": (0.8, 1.5, 4.0, "kg/m2 of the 120 m laser sheet, assumed in rq-2-36"),
    "bus_kg": (500.0, 1500.0, 4000.0, "kg for control, power electronics and thrusters, assumed"),
    "mirror": (0.03, 0.10, 0.25, "share of sunlight reflected like a mirror, assumed for solar film"),
    "laser_eff": (0.10, 0.14, 0.20, "sunlight to laser light: cells 25-42% less 12-23% heat loss, times laser 40-65% (rq-2-37)"),
    "thrust": (0.02, 0.10, 0.40, "N of electric thrust per unit, assumed; 25-60 mN per Hall thruster in the specs"),
    "unequal": (0.003, 0.01, 0.03, "difference in light pressure between sister units, assumed"),
    "unequal_beam": (0.01, 0.05, 0.20, "difference in laser power between sister units, assumed"),
    "tilt_max": (5.0, 10.0, 20.0, "degrees a collector may lean in normal work, assumed; 10 degrees costs 1.5% of the power"),
    "nav": (1.0, 5.0, 50.0, "m, relative position error at each control step; bom-1-7: 1 m ranging (Claude)"),
    "lag": (0.5, 2.0, 8.0, "h for the collector to follow a commanded lean, assumed; see slew_hours()"),
    # failures
    "fail_rate": (0.005, 0.02, 0.05, "per unit per year that ends steering; bom-1-7 2-3%, rq-2-7 1-5%"),
    "detect": (0.2, 1.0, 6.0, "h until neighbours know that a unit is adrift, assumed; reports come every 10 s"),
    "turn": (0.5, 2.0, 8.0, "h for a neighbour to turn 70 degrees away from the Sun, assumed; see slew_hours()"),
    "cannot": (0.001, 0.01, 0.05, "chance that the neighbour cannot respond at that moment, assumed"),
    "offset": (0.0005, 0.002, 0.01, "distance between centre of light pressure and of mass, share of the width, assumed"),
    "share_still": (0.1, 0.3, 0.6, "share of failures that keep facing the Sun (spinning or balanced), assumed"),
    "share_stuck": (0.0, 0.03, 0.10, "share of failures with a thruster stuck on, assumed"),
}
LOG = {"film_kg", "emitter_kg", "bus_kg", "thrust", "unequal", "unequal_beam", "nav", "lag", "detect", "turn", "cannot", "offset"}

UNITS = {
    "reference": dict(area=50_000.0, emitter=np.pi / 4 * 120**2, r=0.7, reach=380.0),   # film 252 m + sheet 120 m beside it
    "rq-1-6": dict(area=10_000.0, emitter=0.0, r=0.7, reach=113.0, mass=1850.0),        # the unit in the published table
}


def draw(n, seed=1, **fixed):
    rng = np.random.default_rng(seed)
    p = {}
    for k, (lo, mo, hi, _) in INPUT.items():
        u = rng.random(n)
        a, b, c = np.log([lo, mo, hi]) if k in LOG else (lo, mo, hi)
        f = (b - a) / (c - a)
        x = np.where(u < f, a + np.sqrt(u * (c - a) * (b - a)), c - np.sqrt((1 - u) * (c - a) * (c - b)))
        p[k] = np.exp(x) if k in LOG else x
    for k, v in fixed.items():
        if k not in INPUT:
            raise KeyError(k)
        p[k] = np.full(n, float(v))
    return p


def mean_motion(r):
    return np.sqrt(MU / (r * AU) ** 3)


def mass(p, unit):
    if "mass" in unit:
        return np.full_like(p["film_kg"], unit["mass"])
    return p["film_kg"] * unit["area"] + p["emitter_kg"] * unit["emitter"] + p["bus_kg"]


def push(tilt, mirror):
    """Light force on a flat sheet, as a share of (sunlight x area / c): away from the Sun, and sideways."""
    c, s = np.cos(tilt), np.sin(tilt)
    away = np.abs(c) * ((1 - mirror) + 2 * mirror * c * c)
    side = 2 * mirror * np.abs(c) * c * s
    return away, side


def accelerations(p, unit):
    """m/s2: light pressure per unit force share, laser recoil, thruster, and what a lean of tilt_max can do."""
    m = mass(p, unit)
    light = S0 / unit["r"] ** 2 / C * unit["area"] / m
    beam = S0 / unit["r"] ** 2 * unit["area"] * p["laser_eff"] / C / m if unit["emitter"] else np.zeros_like(m)
    t = np.radians(p["tilt_max"])
    a0, _ = push(0.0, p["mirror"])
    a1, s1 = push(t, p["mirror"])
    return dict(mass=m, light=light, beam=beam, thrust=p["thrust"] / m, lean_side=light * s1, lean_away=light * (a0 - a1))


def slew_hours(m, width, angle_deg, tip_force):
    """Bang-bang turn of a disc by a force at its rim."""
    inertia = m * (width / 2) ** 2 / 4
    return 2 * np.sqrt(np.radians(angle_deg) * inertia / (tip_force * width / 2)) / 3600


# --- healthy units ----------------------------------------------------------------------------------------------------

def hold(p, unit, spacing=2000.0, days=60.0, dt=600.0, actuator="light", seed=2, band=4e-5):
    """Hold a unit at `spacing` along the orbit from its neighbour. Returns error (m) and effort (m/s per year)."""
    k = accelerations(p, unit)
    n = mean_motion(unit["r"])
    N = len(k["mass"])
    rng = np.random.default_rng(seed)
    d1 = k["light"] * p["unequal"] * rng.standard_normal(N)
    d2 = k["beam"] * p["unequal_beam"] * rng.standard_normal(N)
    psi = rng.uniform(0, 2 * np.pi, N)
    bias = np.stack([d1 - d2 * np.cos(psi), -d2 * np.sin(psi), 0.1 * d1 * rng.standard_normal(N)])
    wander = 0.3 * np.stack([np.abs(d1) + np.abs(d2)] * 3)                  # share that changes from day to day, assumed
    limit = np.stack([k["lean_away"] / 2, k["lean_side"], k["lean_side"]]) if actuator == "light" else np.stack([k["thrust"]] * 3)
    lag = p["lag"] * 3600 if actuator == "light" else np.full(N, 60.0)
    w = np.minimum(1 / (5 * np.maximum(lag, dt)), band)                       # control band
    o = 3 * w                                                            # observer band
    home = np.array([0.0, spacing, 0.0])[:, None]
    x, v = np.zeros((3, N)) + p["nav"] * rng.standard_normal((3, N)), np.zeros((3, N))
    xe, ve, be = x.copy(), np.zeros((3, N)), np.zeros((3, N))
    u, g = np.zeros((3, N)), np.zeros((3, N))
    steps, skip = int(days * DAY / dt), int(days * DAY / dt / 3)
    decay = np.exp(-dt / DAY)
    err2, vel2, eff, full = 0.0, 0.0, 0.0, 0.0
    for i in range(steps):
        g = g * decay + wander * np.sqrt(1 - decay**2) * rng.standard_normal((3, N))
        r = x + home
        tide = np.stack([3 * n * n * r[0] + 2 * n * v[1], -2 * n * v[0], -n * n * r[2]])
        a = tide + bias + g + u
        x, v = x + v * dt + 0.5 * a * dt * dt, v + a * dt
        # observer: position, velocity and the steady push, from noisy relative position
        xp, vp = xe + ve * dt + 0.5 * (be + u) * dt * dt, ve + (be + u) * dt
        q = np.exp(-o * dt)
        res = x + p["nav"] * rng.standard_normal((3, N)) - xp
        xe, ve, be = xp + (1 - q**3) * res, vp + 1.5 * (1 - q) ** 2 * (1 + q) / dt * res, be + (1 - q) ** 3 / dt**2 * res
        want = -(w * w * xe + 1.8 * w * ve + be)
        want = np.clip(want, -limit, limit)
        u = u + (want - u) * (1 - np.exp(-dt / lag))
        if i >= skip:
            err2 += (x**2).sum(0); vel2 += (v**2).sum(0); eff += np.sqrt((u**2).sum(0)); full += (np.abs(want) >= limit).any(0)
    m = steps - skip
    need = np.sqrt((bias**2).sum(0))
    return dict(error=np.sqrt(err2 / m), speed=np.sqrt(vel2 / m), effort=eff / m * YEAR, need=need * YEAR,
                saturated=full / m, margin=(limit / np.maximum(np.abs(bias) + 2 * wander, 1e-30)).min(0), accel=k)


def touch_rate(gap, sd, speed_sd):
    """Expected contacts a year of two healthy units with Gaussian error (Rice's crossing formula)."""
    return YEAR / (2 * np.pi) * speed_sd / sd * np.exp(-0.5 * (gap / sd) ** 2)


# --- failed units -----------------------------------------------------------------------------------------------------

def paths(one, k, unit, n, rng, days=20.0, steps=800, still_error=2.0, start_speed=1e-3):
    """Paths of `n` units that stop steering, relative to the formation. `one` holds one value per input."""
    t = days * DAY * (np.arange(steps + 1) / steps) ** 2
    w = mean_motion(unit["r"])
    kind = rng.choice(3, n, p=[1 - one["share_still"] - one["share_stuck"], one["share_still"], one["share_stuck"]])   # 0 turns, 1 keeps facing the Sun, 2 stuck thruster
    tilt0 = np.radians(still_error) * np.abs(rng.standard_normal(n))
    rate = np.where(kind == 1, 0.0, 10 ** rng.uniform(-7, -4, n)) * rng.choice([-1, 1], n)
    width = 2 * np.sqrt(unit["area"] / np.pi)
    # torque of the light on an off-centre disc: force x offset / inertia
    alpha = np.where(kind == 1, 0.0, k["light"] * one["offset"] * width / ((width / 2) ** 2 / 4)) * rng.normal(0, 1, n)
    clock = rng.uniform(0, 2 * np.pi, n)
    psi = rng.uniform(0, 2 * np.pi, n)
    d = rng.standard_normal((3, n)); d /= np.linalg.norm(d, axis=0)
    fixed = np.stack([k["beam"] * np.cos(psi), k["beam"] * np.sin(psi), np.zeros(n)]) + d * np.where(kind == 2, k["thrust"], 0.0)
    a0 = push(0.0, one["mirror"])[0]
    x = one["nav"] * rng.standard_normal((3, n)); v = start_speed * rng.standard_normal((3, n))
    out = np.empty((steps + 1, 3, n)); out[0] = x
    for i in range(steps):
        h = t[i + 1] - t[i]; tm = t[i] + h / 2
        away, side = push(tilt0 + rate * tm + 0.5 * alpha * tm * tm, one["mirror"])
        a = fixed + k["light"] * np.stack([away - a0, side * np.cos(clock), side * np.sin(clock)])
        vm = v + 0.5 * a * h
        a = a + np.stack([3 * w * w * x[0] + 2 * w * vm[1], -2 * w * vm[0], -w * w * x[2]])
        x = x + v * h + 0.5 * a * h * h; v = v + a * h
        out[i + 1] = x
    return t, out, kind


LAYOUTS = {"line": (100, 1, 1), "sheet": (10, 10, 1), "block": (5, 5, 4)}     # along the orbit, out of plane, towards the Sun


def near_misses(path, d, reach, layout, place):
    """Pairs (draw, neighbour) whose distance falls below `reach` when nobody reacts."""
    ny, nz, nx = LAYOUTS[layout]
    K, _, n = path.shape
    pairs = []
    for lx in range(-(nx - 1), nx):
        xl = lx * d
        p0, p1 = path[:-1], path[1:]
        ok = (np.minimum(p0[:, 0], p1[:, 0]) < xl + reach) & (np.maximum(p0[:, 0], p1[:, 0]) > xl - reach)
        ok &= (np.minimum(np.abs(p0[:, 1]), np.abs(p1[:, 1])) < (ny - 1) * d + reach) & (np.minimum(np.abs(p0[:, 2]), np.abs(p1[:, 2])) < (nz - 1) * d + reach)
        s, j = np.nonzero(ok)
        if not len(s):
            continue
        a, b = path[s, :, j], path[s + 1, :, j]
        m = np.minimum(np.ceil(np.hypot(b[:, 1] - a[:, 1], b[:, 2] - a[:, 2]) / d).astype(int) + 1, 4 * max(ny, nz))
        rep = np.repeat(np.arange(len(s)), m)
        q = np.arange(m.sum()) - np.repeat(np.cumsum(m) - m, m)
        f0, f1 = (q / m[rep])[:, None], ((q + 1) / m[rep])[:, None]
        A, B = a[rep] + (b - a)[rep] * f0, a[rep] + (b - a)[rep] * f1
        mid = (A + B) / 2
        for oy in (0, 1):
            for oz in ((0, 1) if nz > 1 else (0,)):
                iy = np.floor(mid[:, 1] / d).astype(int) + oy
                iz = np.floor(mid[:, 2] / d).astype(int) + oz if nz > 1 else np.zeros(len(mid), int)
                P, jj = place[:, j[rep]], j[rep]
                ok2 = (P[0] + iy >= 0) & (P[0] + iy < ny) & (P[1] + iz >= 0) & (P[1] + iz < nz) & (P[2] + lx >= 0) & (P[2] + lx < nx) & ((iy != 0) | (iz != 0) | (lx != 0))
                if not ok2.any():
                    continue
                c = np.stack([np.full(ok2.sum(), xl), iy[ok2] * d, iz[ok2] * d], 1)
                AA, BB = A[ok2] - c, B[ok2] - c
                hit = segment(AA, BB) < reach
                pairs.append(np.stack([jj[ok2][hit], np.full(hit.sum(), lx), iy[ok2][hit], iz[ok2][hit]], 1))
    return np.unique(np.concatenate(pairs), axis=0) if pairs else np.empty((0, 4), int)


def segment(a, b):
    """Smallest distance from the origin to the segment a-b (last axis is space)."""
    e = b - a
    f = np.clip(-(a * e).sum(-1) / np.maximum((e * e).sum(-1), 1e-30), 0, 1)
    return np.linalg.norm(a + f[..., None] * e, axis=-1)


def shift(t, start, ramp, a):
    """Distance covered with acceleration rising evenly to `a` between start and start+ramp."""
    s = np.maximum(t - start, 0.0)
    r = max(ramp, 1.0)
    return np.where(s < r, a * s**3 / (6 * r), a * (r * r / 6 + r / 2 * (s - r) + (s - r) ** 2 / 2))


def dodge(t, path, pairs, d, reach, one, k, how):
    """Which of `pairs` still collide when the neighbour reacts. how: turn (edge-on to the Sun) or thrust."""
    if not len(pairs):
        return np.zeros(0, bool)
    a_turn = k["light"] * (push(0.0, one["mirror"])[0] - push(np.radians(70), one["mirror"])[0])
    s_turn = shift(t, one["detect"] * 3600, one["turn"] * 3600, a_turn)
    s_thr = shift(t, one["detect"] * 3600, 60.0, k["thrust"])
    options = {"turn": [-s_turn], "thrust": [s_thr, -s_thr], "best": [-s_turn, s_thr, -s_thr]}[how]
    out = np.empty(len(pairs), bool)
    for i in range(0, len(pairs), 2000):
        q = pairs[i:i + 2000]
        rel = path[:, :, q[:, 0]].transpose(2, 0, 1) - (q[:, 1:] * d)[:, None, :]
        best = np.zeros(len(q))
        for s in options:
            r = rel.copy(); r[:, :, 0] -= s
            best = np.maximum(best, segment(r[:, :-1], r[:, 1:]).min(1))
        out[i:i + 2000] = best < reach
    return out


def failures(spacings, sets=40, n=10_000, unit="reference", layout="sheet", seed=3, reach=None, days=20.0, steps=800, first=0, chunk=5000, **fixed):
    """Units struck per failure, for each input set (rows) and spacing (columns), without and with dodging."""
    U = UNITS[unit]
    reach = reach or U["reach"]
    p = draw(sets, seed, **fixed)
    k = accelerations(p, U)
    res = {h: np.zeros((sets, len(spacings))) for h in ("none", "turn", "thrust", "best")}
    by_kind = np.zeros((3, len(spacings))); kinds = np.zeros(3)
    for s in range(sets):
        one, ks = {a: b[s] for a, b in p.items()}, {a: b[s] for a, b in k.items()}
        rng = np.random.default_rng([seed, first + s])
        for lo in range(0, n, chunk):
            m = min(chunk, n - lo)
            t, path, kind = paths(one, ks, U, m, rng, days, steps)
            kinds += np.bincount(kind, minlength=3)
            ny, nz, nx = LAYOUTS[layout]
            place = np.stack([rng.integers(0, ny, m), rng.integers(0, nz, m), rng.integers(0, nx, m)])
            for c, d in enumerate(spacings):
                pr = near_misses(path, d, reach, layout, place)
                res["none"][s, c] += len(pr) / n
                if len(pr):
                    by_kind[:, c] += np.bincount(kind[pr[:, 0]], minlength=3)
                    for h in ("turn", "thrust", "best"):
                        res[h][s, c] += dodge(t, path, pr, d, reach, one, ks, h).sum() / n
    c = p["cannot"][:, None]
    yearly = {"none": p["fail_rate"][:, None] * res["none"]}
    for h in ("turn", "thrust", "best"):
        yearly[h] = p["fail_rate"][:, None] * (res[h] * (1 - c) + res["none"] * c)
    return dict(per_failure=res, yearly=yearly, by_kind=by_kind / np.maximum(kinds, 1)[:, None], inputs=p, accel=k)


def spacing_for(spacings, chance, target):
    """Smallest spacing from which the chance stays at or below target (log interpolation); inf if never."""
    c = np.maximum(np.asarray(chance, float), 1e-12)
    bad = np.nonzero(c > target)[0]
    if not len(bad):
        return float(spacings[0])
    i = bad[-1]
    if i == len(c) - 1:
        return float("inf")
    f = np.log(c[i] / target) / np.log(c[i] / c[i + 1])
    return float(np.exp(np.log(spacings[i]) + f * np.log(spacings[i + 1] / spacings[i])))


def derelict_return(accel, spacing, reach, r=0.7):
    """A drifting unit touches the ring once per orbit, at low speed. Upper limit on hits per orbit if nobody reacts,
    and how far along the ring it has moved by then (m)."""
    n = mean_motion(r)
    tau = np.sqrt(2 * reach / accel)
    swept = 2 * reach + 2 * accel * n * tau**3 / 3
    return np.minimum(swept / spacing, 1.0), 4 * np.pi * accel / n**2


# --- planets ----------------------------------------------------------------------------------------------------------

PLANETS = {   # a (AU), e, incl, node, longitude of perihelion, mean longitude (deg, J2000; Standish), mass share
    "venus": (0.72333566, 0.00677672, 3.39467605, 76.67984255, 131.60246718, 181.97909950, 1 / 408523.71),
    "earth": (1.00000261, 0.01671123, 0.0, 0.0, 102.93768193, 100.46457166, 1 / 328900.56),
    "jupiter": (5.20288700, 0.04838624, 1.30439695, 100.47390909, 14.72847983, 34.39644051, 1 / 1047.3486),
}


def planet(name, t):
    a, e, inc, node, peri, L, _ = PLANETS[name]
    inc, node, peri, L = np.radians([inc, node, peri, L])
    M = L - peri + np.sqrt(MU / (a * AU) ** 3) * t
    E = M + e * np.sin(M)
    for _ in range(4):
        E = E - (E - e * np.sin(E) - M) / (1 - e * np.cos(E))
    X, Y, w = a * AU * (np.cos(E) - e), a * AU * np.sqrt(1 - e * e) * np.sin(E), peri - node
    x, y = X * np.cos(w) - Y * np.sin(w), X * np.sin(w) + Y * np.cos(w)
    return np.array([x * np.cos(node) - y * np.sin(node) * np.cos(inc), x * np.sin(node) + y * np.cos(node) * np.cos(inc), y * np.sin(inc)])


def ring(r=0.7, units=36, years=25.0, dt=0.5 * DAY, light_share=1.6e-3, gap=6.58e6, bodies=("venus", "earth", "jupiter")):
    """A free-flying ring: `units` pairs, the partners `gap` metres apart. Nobody steers."""
    mu = MU * (1 - light_share)
    a = np.arange(units) / units * 2 * np.pi
    a = np.concatenate([a, a + gap / (r * AU)])
    x = r * AU * np.stack([np.cos(a), np.sin(a), 0 * a]); v = np.sqrt(mu / (r * AU)) * np.stack([-np.sin(a), np.cos(a), 0 * a])

    def outside(x, t):
        g = np.zeros_like(x)
        for b in bodies:
            q = planet(b, t)[:, None]; m = MU * PLANETS[b][6]
            d = q - x
            g += m * d / (d * d).sum(0) ** 1.5 - m * q / (q * q).sum(0) ** 1.5
        return g

    acc = lambda x, t: -mu * x / (x * x).sum(0) ** 1.5 + outside(x, t)
    f = acc(x, 0.0)
    keep, sep, strain, peak = [], [], np.zeros(units), 0.0
    steps = int(years * YEAR / dt)
    drift = np.zeros(units)
    for i in range(steps):
        v = v + 0.5 * dt * f; x = x + dt * v; f = acc(x, (i + 1) * dt); v = v + 0.5 * dt * f
        if i % 10 == 0:
            o = outside(x, (i + 1) * dt)
            peak = np.maximum(peak, np.linalg.norm(o[:, :units], axis=0)); drift += np.linalg.norm(o[:, :units], axis=0) * 10 * dt
            strain += np.linalg.norm(o[:, :units] - o[:, units:], axis=0) * 10 * dt
            sep.append(np.linalg.norm(x[:, :units] - x[:, units:], axis=0))
            keep.append(np.abs(np.linalg.norm(x[:, :units], axis=0) / AU - r))
    h2 = (v * v).sum(0) / 2 - mu / np.linalg.norm(x, axis=0)
    ecc = np.linalg.norm(np.cross(v.T, np.cross(x.T, v.T)) / mu - (x / np.linalg.norm(x, axis=0)).T, axis=1)[:units]
    sep = np.array(sep)
    return dict(wander_au=np.max(keep, 0), ecc=ecc, a_au=-mu / (2 * h2[:units]) / AU, sep_min=sep.min(0), sep_max=sep.max(0),
                pull_ms_year=drift / years, pull_peak=peak, relative_ms_year=strain / years)


def venus_facts(r=0.7):
    a, _, _, _, _, _, m = PLANETS["venus"]
    T = lambda q: 365.25 * q**1.5
    return dict(gap_km=(a - r) * AU / 1e3, hill_radii=(a - r) / (a * (m / 3) ** (1 / 3)), chaotic_half_width_au=[1.3 * a * m ** (2 / 7), 1.57 * a * m ** (2 / 7)],
                years_between_passes=1 / abs(1 / T(r) - 1 / T(a)) / 365.25, venus_nearest_au=a * (1 - PLANETS["venus"][1]))
