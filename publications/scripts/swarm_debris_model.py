"""What one hit does to a steering swarm (A-038; rq-2-30, rq-1-6): pieces, further hits, allowed rate, cluster faults.

Uses the unit, the inputs and the drift paths of steering_swarm_model.py (A-024). Frame: x away from the Sun, y along the
orbit, z out of the plane. Screening model. "assumed" means judgement. SI units, years where the name says so.
"""
from __future__ import annotations
import numpy as np
import steering_swarm_model as S

AREA, SIDE = 50_000.0, np.sqrt(50_000.0)
RING = 2 * np.pi * 0.7 * S.AU
ORBIT_YR = 0.7**1.5
CLASSES = ("whole unit", "10 m", "1 m", "0.1 m", "loose layer 1 m")
SIZE = np.array([SIDE, 10.0, 1.0, 0.1, 1.0])
BREAKUP = 40_000.0                       # J/kg, complete breakup in the NASA model (arXiv 2111.12196, eq. 8, full text)

INPUT = {
    "tear_J_m": (0.15, 1.0, 10.0, "J per m of tear. Kapton HN, Elmendorf: 0.07 N at 25 um, 0.58 N at 125 um (datasheet values, search summary); work per m taken as 2 x force; high end for ripstops, assumed"),
    "tear_share": (0.003, 0.05, 0.3, "share of the contact energy that ends in tears, assumed"),
    "lost": (0.5, 0.8, 1.0, "chance that a unit struck by a whole unit stops steering, assumed"),
    "kick": (0.3, 1.0, 3.0, "speed of a loose piece / contact speed, assumed"),
    "tumble": (0.4, 0.7, 0.95, "share of pieces that tumble; the others keep one attitude, assumed"),
    "layer_kg": (0.007, 0.02, 0.05, "kg/m2 of a layer that comes off: 5 um polyimide (bom-2-1, Gemini) to 35 um, assumed"),
    "layer_share": (0.001, 0.01, 0.1, "share of the freed film area that is such a layer, assumed"),
    "height_km": (300.0, 2000.0, 50_000.0, "km, half height out of the plane over which objects spread: 0.1 m/s gives 300 km, Venus more; assumed"),
    "weak_m": (3.0, 10.0, 30.0, "m, side of the part of a unit that must not be struck (bus, laser drive), assumed"),
    "harm_J": (30.0, 300.0, 3000.0, "J needed to stop a unit if that part is struck, assumed"),
    "life": (10.0, 20.0, 25.0, "yr, collector life; swarm_buildup_model.py, consensus"),
}
LOG = {"tear_J_m", "tear_share", "kick", "layer_kg", "layer_share", "height_km", "weak_m", "harm_J"}


def tri(u, lo, mo, hi, log):
    a, b, c = np.log([lo, mo, hi]) if log else (lo, mo, hi)
    f = (b - a) / (c - a)
    x = np.where(u < f, a + np.sqrt(u * (c - a) * (b - a)), c - np.sqrt((1 - u) * (c - a) * (c - b)))
    return np.exp(x) if log else x


def draw(n, seed=38, **fixed):
    rng = np.random.default_rng(seed)
    p = {k: tri(rng.random(n), *v[:3], k in LOG) for k, v in INPUT.items()}
    for k, v in fixed.items():
        if k not in INPUT:
            raise KeyError(k)
        p[k] = np.full(n, float(v))
    return p


# --- one hit ----------------------------------------------------------------------------------------------------------

def tear_pieces(energy, tear_share, tear_J_m, size, area=2 * AREA):
    """Most square pieces of `size` that the energy can cut free: 2 x size of cut per piece, and no more than there is film."""
    return np.minimum(energy * tear_share / (tear_J_m * 2 * size), area / size**2)


def energy_into_film(m1, m2, v, area1=None, film=None):
    """J that can go into damage. Whole units: energy in the centre-of-mass frame. Small object through film: at most the
    energy needed to bring the film in its path up to speed (it leaves with the rest)."""
    e = 0.5 * m1 * m2 / (m1 + m2) * v**2
    return e if area1 is None else np.minimum(e, film * area1 * v**2)


def grun(m_gram):
    """Meteoroids heavier than m on one side of a plate at 1 AU, per m2 per s (Gruen 1985; coefficients: arXiv 2511.04740, eq. 12-15)."""
    m = np.asarray(m_gram, float)
    return (2.2e3 * m**0.306 + 15) ** -4.38 + 1.3e-9 * (m + 1e11 * m**2 + 1e27 * m**4) ** -0.36 + 1.3e-16 * (m + 1e6 * m**2) ** -0.85


def meteoroid_hits(m_gram, r=0.7):
    """Hits per unit per year, both sides. Dust density r^-1.3 (Helios, search summary), speed r^-0.5."""
    return 2 * AREA * grun(m_gram) * r**-1.8 * S.YEAR


def contact_speed(sets=16, n=4000, spacings=(2e3, 25e3), seed=3, layout="sheet"):
    """Speed at which a drifting unit comes within reach of a neighbour, for all contacts (nobody reacts)."""
    U = S.UNITS["reference"]; p = S.draw(sets, seed); k = S.accelerations(p, U); ny, nz, nx = S.LAYOUTS[layout]
    out = {d: [] for d in spacings}
    for s in range(sets):
        one, ks = {a: b[s] for a, b in p.items()}, {a: b[s] for a, b in k.items()}
        rng = np.random.default_rng([seed, s])
        t, path, _ = S.paths(one, ks, U, n, rng)
        place = np.stack([rng.integers(0, ny, n), rng.integers(0, nz, n), rng.integers(0, nx, n)])
        for d in spacings:
            for j, lx, iy, iz in S.near_misses(path, d, U["reach"], layout, place):
                rel = np.linalg.norm(path[:, :, j] - np.array([lx, iy, iz]) * d, axis=1)
                i = max(1, int(np.argmax(rel < U["reach"])) or int(np.argmin(rel)))
                out[d].append(np.linalg.norm(path[i, :, j] - path[i - 1, :, j]) / (t[i] - t[i - 1]))
    return {d: np.array(v) for d, v in out.items()}


def second_hit(d, speed, sets=16, n=3000, seed=11, layout="sheet"):
    """Neighbours struck by a unit that comes out of a contact with `speed`: nobody reacts, and best dodge. Mean over draws."""
    U = S.UNITS["reference"]; p = S.draw(sets, 3); k = S.accelerations(p, U); ny, nz, nx = S.LAYOUTS[layout]
    none, best = np.zeros(sets), np.zeros(sets)
    for s in range(sets):
        one, ks = {a: b[s] for a, b in p.items()}, {a: b[s] for a, b in k.items()}
        rng = np.random.default_rng([seed, s])
        t, path, _ = S.paths(one, ks, U, n, rng, start_speed=speed / np.sqrt(3))
        place = np.stack([rng.integers(0, ny, n), rng.integers(0, nz, n), rng.integers(0, nx, n)])
        pr = S.near_misses(path, d, U["reach"], layout, place)
        none[s] = len(pr) / n
        best[s] = S.dodge(t, path, pr, d, U["reach"], one, ks, "best").sum() / n
    c = p["cannot"]
    return none, best * (1 - c) + none * c


# --- where the pieces go ------------------------------------------------------------------------------------------------

def piece_near(one, q, ks, d, size, layer=False, speed=None, n=2000, steps=400, days=60.0, half_depth=None, seed=5, rng=None, lattice=False):
    """Neighbours struck by one loose piece during its first `days`, in a flat sheet of 10 x 10 units.

    The sheet is thin, so a neighbour can only be struck while the piece is within `half_depth` of its plane. Expected
    hits = area swept inside the sheet / area per unit; lattice=True counts real neighbours instead (slow, for the test).
    """
    rng = rng or np.random.default_rng(seed)
    w = S.mean_motion(0.7)
    areal = q["layer_kg"] if layer else one["film_kg"]
    push = S.S0 / 0.49 / S.C / areal
    m = one["mirror"]
    c = rng.random(n); s = np.sqrt(1 - c * c)
    spin = rng.random(n) < q["tumble"]
    away = np.where(spin, 0.5, c * ((1 - m) + 2 * m * c * c)); side = np.where(spin, 0.0, 2 * m * c * c * s)
    clock, psi = rng.uniform(0, 2 * np.pi, (2, n))
    a = np.stack([push * away - ks["light"] * S.push(0.0, m)[0] + ks["beam"] * np.cos(psi), push * side * np.cos(clock) + ks["beam"] * np.sin(psi), push * side * np.sin(clock)])
    v = rng.standard_normal((3, n)); v *= speed * q["kick"] / np.linalg.norm(v, axis=0)
    x = np.zeros((3, n))
    start = (rng.integers(0, 10, (2, n)) + 0.0) * d
    h0 = half_depth if half_depth is not None else SIDE / 2 * np.sin(np.radians(one["tilt_max"]))
    h, wide = h0 + size / 2, SIDE + size
    t = days * S.DAY * (np.arange(steps + 1) / steps) ** 3
    hits = np.zeros(n); seen = set()
    for i in range(steps):
        dt = t[i + 1] - t[i]
        f = lambda x, v: a + np.stack([3 * w * w * x[0] + 2 * w * v[1], -2 * w * v[0], -w * w * x[2]])
        vm = v + 0.5 * dt * f(x, v)
        xn = x + dt * vm; v = v + dt * f(x + 0.5 * dt * v, vm)
        lo, hi = np.minimum(x[0], xn[0]), np.maximum(x[0], xn[0])
        part = np.clip((np.minimum(hi, h) - np.maximum(lo, -h)) / np.maximum(hi - lo, 1e-9), 0, 1)       # share of the step inside the sheet
        mid = (x + xn) / 2
        there = start + mid[1:]
        inside = ((there > -d / 2) & (there < 9.5 * d)).all(0) & (np.hypot(mid[1], mid[2]) > d - wide)
        if lattice:
            for j in np.nonzero(inside & (part > 0))[0]:
                for g in np.linspace(0, 1, 60):
                    p = x[:, j] + g * (xn[:, j] - x[:, j])
                    cell = np.round(p[1:] / d).astype(int)
                    if abs(p[0]) < h and (np.abs(p[1:] - cell * d) < wide / 2).all() and cell.any() and (start[:, j] / d + cell >= 0).all() and (start[:, j] / d + cell < 10).all():
                        seen.add((j, *cell))
        else:
            hits += inside * (part * np.hypot(xn[1] - x[1], xn[2] - x[2]) * wide + (lo < -h) * (hi > h) * wide**2) / d**2
            hits += inside * ((np.abs(x[0]) >= h) & (part > 0) & ~((lo < -h) & (hi > h))) * wide**2 / d**2      # enters through the face
        x = xn
    return len(seen) / n if lattice else hits.mean()


def far_rate(units, height_km, size, d):
    """Hits per object per year once it circles near the ring: two passes per orbit x share of the band that is covered.
    The size of the detour cancels: a wider orbit is faster but spends less time at the ring."""
    half = np.maximum(height_km * 1e3, 5 * d)
    return 2 / ORBIT_YR * units * (SIDE + size) ** 2 / (RING * 2 * half)


def far_rate_flown(units, half, size, d, orbits=1, n=40000, seed=1, blow=100.0):
    """Second method: free orbits (Hill) of n objects against units at random places in a band 10 d high; real distances.
    `blow` widens unit and object so that there is something to count; the result is scaled back."""
    rng = np.random.default_rng(seed)
    w = S.mean_motion(0.7)
    order = np.sort(rng.uniform(0, RING, units)); zu = rng.uniform(-5 * d, 5 * d, units)
    X = 10 ** rng.uniform(7.5, 8.5, n); phase = rng.uniform(0, 2 * np.pi, n); y0 = rng.uniform(0, RING, n)
    ring_x = rng.uniform(0, 2, n) * X                                 # where the ring lies inside the object's detour
    reach = (SIDE + size) / 2 * blow
    hits = 0
    for o in range(orbits):
        ph = np.arccos(1 - ring_x / X)
        for a in (ph + 2 * np.pi * o, 2 * np.pi * (o + 1) - ph):       # x(t) = X (1 - cos wt)
            y = np.mod(y0 - 2 * X * (a - np.sin(a)), RING); z = half * np.cos(a + phase)
            lo, hi = np.searchsorted(order, y - reach), np.searchsorted(order, y + reach)
            for i in np.nonzero(hi > lo)[0]:
                hits += (np.abs(zu[lo[i]:hi[i]] - z[i]) < reach).sum()
    return hits / n / blow**2 / (orbits * ORBIT_YR)


def far_speed(one, q, ks, layer=False, whole=False):
    """Speed against the ring after the orbits have turned out of step (Venus): share of light pressure x orbital speed."""
    sun = S.MU / (0.7 * S.AU) ** 2
    v = np.sqrt(S.MU / (0.7 * S.AU))
    a = ks["light"] if whole else 0.5 * S.S0 / 0.49 / S.C / (q["layer_kg"] if layer else one["film_kg"]) - ks["light"]
    return np.abs(a) / sun * v


# --- objects made per object --------------------------------------------------------------------------------------------

def freed(energy, q, scale=1.0):
    """Objects set free by a hit: a third of the tearing goes to each size; a share of the 1 m pieces is a thin layer."""
    n = np.zeros(5)
    for j in (1, 2, 3):
        n[j] = tear_pieces(energy, q["tear_share"], q["tear_J_m"], SIZE[j]) / 3 * scale
    n[4] = n[2] * q["layer_share"]
    return n


def table(one, q, ks, d, units, years, near, v_near, scale=1.0):
    """K[j, k]: objects of class j made by one object of class k during `years`. near[k]: neighbours struck in the first weeks."""
    K, hits, r = np.zeros((5, 5)), np.zeros(5), np.zeros(5)
    film = one["film_kg"]
    for k in range(5):
        r[k] = far_rate(units, q["height_km"], SIZE[k], d)
        layer = k == 4
        m = ks["mass"] if k == 0 else SIZE[k] ** 2 * (q["layer_kg"] if layer else film)
        for count, v in ((near[k], v_near), (r[k] * years, far_speed(one, q, ks, layer, k == 0))):
            if k == 0:
                e = energy_into_film(m, ks["mass"], v)
                made = freed(e, q, scale); made[0] = 1 + q["lost"]               # both drift on: itself, and the one it struck
            else:
                e = energy_into_film(m, ks["mass"], v, SIZE[k] ** 2, film)
                made = freed(e, q, scale); made[k] += 1 + 1                        # itself, and a piece as large as its hole
                stop = (e > q["harm_J"]) * min(1.0, (SIZE[k] + q["weak_m"]) ** 2 / AREA)
                made[0] += stop
            K[:, k] += count * made
            hits[k] += count
    return K, hits, r


def first_products(one, q, ks, v, scale=1.0):
    """Objects after the first hit: two units adrift (the failed one was adrift already) and the pieces."""
    n = freed(energy_into_film(ks["mass"], ks["mass"], v), q, scale)
    n[0] = 1 + q["lost"]
    return n


def factor(K):
    return float(np.max(np.abs(np.linalg.eigvals(K))))


def balance(one, q, ks, d, units, first, v_near, remove_yr=np.inf, years=300, dt=0.5, dump_retired=False):
    """Working units are kept at `units`; derelicts and pieces build up and never break down. Per working unit, by step:
    hits a year by derelicts, by pieces of 10 m, by smaller pieces, units stopped by any of them, derelicts in stock."""
    K1, _, r = table(one, q, ks, d, units, 1.0, np.zeros(5), v_near)          # made per object per year
    K1 = K1 - np.diag(r)                                                    # the object itself is already in the stock
    fp = first_products(one, q, ks, v_near)
    born = units * first * fp; born[0] = units * (first * q["lost"] + one["fail_rate"] + dump_retired / q["life"])
    x, out = np.zeros(5), []
    keep = np.exp(-dt / remove_yr)
    for _ in range(int(years / dt)):
        grow = 1 + x[0] / units                                             # derelicts are targets too
        x = x + dt * (K1 @ x * grow + born)
        x[0] = x[0] * keep
        hit = r * x
        out.append([hit[0] / units, hit[1] / units, hit[2:].sum() / units, K1[0] @ x / units, x[0] / units])
    return np.array(out)


# --- a whole cluster without control --------------------------------------------------------------------------------------

STATES = ("tumbling", "facing the Sun, laser on", "facing the Sun, laser off", "edge-on to the Sun, laser off")


def group_paths(one, ks, state, n, rng, days=30.0, steps=300, pointing=2.0, speed=1e-3):
    """Paths of n units that lose control together, relative to their places. Same kind of forces as S.paths."""
    if state == "tumbling":
        o = dict(one, share_still=0.0, share_stuck=0.0)
        return S.paths(o, dict(ks, beam=0.0), S.UNITS["reference"], n, rng, days, steps, start_speed=speed)[:2]
    t = days * S.DAY * (np.arange(steps + 1) / steps) ** 2
    w = S.mean_motion(0.7)
    th = np.radians(pointing) * np.linalg.norm(rng.standard_normal((2, n)), axis=0); clock = rng.uniform(0, 2 * np.pi, n)
    if state.startswith("edge"):
        lean = np.radians(pointing) * rng.standard_normal(n)
        away, side = S.push(np.pi / 2 - np.abs(lean), one["mirror"])
        side = side * np.sign(lean)
    else:
        away, side = S.push(th, one["mirror"])
    each = 1 + one["unequal"] * rng.standard_normal(n)
    a = ks["light"] * each * np.stack([away, side * np.cos(clock), side * np.sin(clock)])
    if state.endswith("on"):
        b = ks["beam"] * (1 + one["unequal_beam"] * rng.standard_normal(n)); p = rng.uniform(0, 2 * np.pi)
        a = a + b * np.array([np.cos(p), np.sin(p), 0])[:, None]
    a = a - a.mean(1, keepdims=True)
    x = one["nav"] * rng.standard_normal((3, n)); v = speed * rng.standard_normal((3, n)); out = [x]
    for i in range(steps):
        h = t[i + 1] - t[i]
        vm = v + 0.5 * h * a
        f = a + np.stack([3 * w * w * x[0] + 2 * w * vm[1], -2 * w * vm[0], -w * w * x[2]])
        x = x + v * h + 0.5 * f * h * h; v = v + f * h; out.append(x)
    return t, np.array(out)


def group_hits(d, state, sets=16, tries=2, marks=(0.25, 1, 3, 6, 10, 30), side=10, disc=None, seed=21, **kw):
    """Units struck per unit of the cluster by day `marks` (rows: draws). A pair counts once and strikes two units.
    disc: (sideways, depth) reach of flat units instead of a 380 m ball."""
    p = S.draw(64, 3); k = S.accelerations(p, S.UNITS["reference"]); n = side * side
    home = np.stack([np.zeros(n), np.repeat(np.arange(side), side) * d, np.tile(np.arange(side), side) * d])
    A, B = np.triu_indices(n, 1)
    out = np.zeros((sets, len(marks)))
    for s in range(sets):
        one, ks = {a: b[s] for a, b in p.items()}, {a: b[s] for a, b in k.items()}
        for j in range(tries):
            t, path = group_paths(one, ks, state, n, np.random.default_rng([seed, s, j]), **kw)
            X = (path + home).transpose(2, 0, 1).astype(np.float32)
            first = np.full(len(A), np.inf)
            for c in range(0, len(A), 1000):
                R = X[A[c:c + 1000]] - X[B[c:c + 1000]]
                if disc:
                    R = R / np.array([disc[1], disc[0], disc[0]], np.float32); reach = 1.0
                else:
                    reach = S.UNITS["reference"]["reach"]
                hit = S.segment(R[:, :-1], R[:, 1:]) < reach
                first[c:c + 1000] = np.where(hit.any(1), t[1:][np.argmax(hit, 1)], np.inf)
            out[s] += [2 * (first <= m * S.DAY).sum() / n / tries for m in marks]
    return out


def group_struck(spacings, state, one, ks, n=3000, marks=(0.25, 1, 2, 3, 6, 10, 30), layout="sheet", seed=21, reach=None, mix=0.0, **kw):
    """Same quantity, many more samples: the path of one unit seen from another, against a grid of places (as in A-024).
    Rows: spacing, columns: day. mix: share of the units that tumble instead of reaching the safe state."""
    rng = np.random.default_rng(seed); ny, nz, nx = S.LAYOUTS[layout]
    t, path = group_paths(one, ks, state, 2 * n, rng, **kw)
    if mix:
        lost = rng.random(2 * n) < mix
        path[:, :, lost] = group_paths(one, ks, "tumbling", 2 * n, rng, **kw)[1][:, :, lost]
    rel = path[:, :, :n] - path[:, :, n:]
    place = np.stack([rng.integers(0, ny, n), rng.integers(0, nz, n), rng.integers(0, nx, n)])
    return np.array([[len(S.near_misses(rel[:np.searchsorted(t, m * S.DAY) + 1], d, reach or S.UNITS["reference"]["reach"], layout, place)) / n for m in marks] for d in spacings])


FAULTS = {   # events per cluster per year; hours without control (low, mode, high). Rates are assumed, lengths partly sourced.
    "bad software update": ((0.003, 0.02, 0.1), (2, 24, 144), "rate assumed; hours up to the six-day Galileo outage of July 2019"),
    "lost time signal": ((0.01, 0.05, 0.2), (2, 12, 144), "rate assumed; hours: GPS January 2016 (hours) to Galileo 2019 (days)"),
    "solar storm": ((0.05, 0.2, 0.5), (12, 36, 72), "Venus Express star trackers: two storms (2006, 2012) in 8 years, 32 h to 3 days"),
    "loss of the coordinator": ((0.005, 0.02, 0.05), (0.1, 1, 24), "rate = failure rate of a unit; hours until another takes over assumed"),
}
SHARED = (0.03, 0.10, 0.30, "chance that the fault also takes the separate watchdog; ~0.1 is the generic share of common causes (NASA slide, search summary)")
