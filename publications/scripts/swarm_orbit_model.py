"""How far from the Sun should the swarm fly? (A-037; rq-1-19, rq-1-13, CI-61)

Three parts, each usable alone:
  fly()        free units on rings at any distance: planets, light pressure and laser recoil, for a century
  film, wear   temperature, output and life of the film
  compare()    collectors, mass and cost per delivered watt, on top of earth_power_options.py

Screening model. INPUT holds triangular ranges (low, mode, high) with a source; "assumed" means judgement.
"seen in a search summary only" means that the page itself could not be opened.
"""
from __future__ import annotations
import numpy as np
import earth_power_options as E
import steering_swarm_model as S
from steering_swarm_model import AU, C, DAY, G0, MU, S0, YEAR

RADII = (0.55, 0.60, 0.65, 0.675, 0.70, 0.75, 0.81, 0.85, 0.90)
REF = 0.70
K_B = 8.617e-5            # eV/K
AREA = E.UNIT_AREA
R_SUN, R_VENUS, R_EARTH = 6.957e8, 6.0518e6, 6.371e6
V_EARTH = np.sqrt(MU / AU)
S.PLANETS.setdefault("mercury", (0.38709927, 0.20563593, 7.00497902, 48.33076593, 77.45779628, 252.25032350, 1 / 6023600.0))    # only for a check

INPUT = {
    "front": (0.35, 0.72, 0.88, "heat emission of the Sun side: 0.30 bare and 0.72 coated CIGS (DLR 2020, abstract, elib.dlr.de/135668); 0.35 bare perovskite in the Phase 1 Claude 4.6 specification; high end assumed"),
    "back": (0.80, 0.86, 0.92, "assumed: heat emission of the shaded side with a coating"),
    "bus_kg": S.INPUT["bus_kg"],
    "ea": (0.30, 0.60, 1.06, "eV, how wear speeds up with heat. Perovskite: 0.27-0.50 and 0.61 and 1.06, all seen in a search summary only"),
    "light_order": (0.5, 0.72, 1.0, "wear goes with light to this power: 0.72 for perovskite film in nitrogen, seen in a search summary only; ends assumed"),
    "proton_order": (1.4, 2.0, 2.7, "solar proton fluence with distance to minus this power: average exponents 1.4-2.7 (ESA Solar Orbiter science nugget, page opened); solar wind 2; mode assumed"),
    "share_heat": (0.15, 0.40, 0.75, "share of the wear at 0.70 AU that comes from heat with light and ultraviolet, assumed"),
    "share_proton": (0.10, 0.50, 0.80, "of the rest, the share that comes from protons; what remains does not depend on distance, assumed"),
    "isp": (1600.0, 2500.0, 3000.0, "s, electric thrusters: 1,600-3,000 in the bom-2-1 specifications; mode a judgement"),
    "hold": (2.5, 6.2, 15.0, "m/s a year at 0.70 AU to stay with neighbours by thruster only (A-024)"),
    "propellant_usd_kg": (3.0, 30.0, 1000.0, "assumed: argon to xenon, delivered"),
}
LOG = {"bus_kg", "propellant_usd_kg", "hold"}
CELLS = {   # relative loss per K; highest temperature the maker or the test allows is a separate question
    "perovskite": (0.0012, "0.0008-0.0015 at 75-217 C, FACs triple halide (ACS Energy Lett. 2023, 8, 2408, full text)"),
    "GaAs type": (0.0020, "~0.002 under space sunlight (NASA NTRS 19950014125, as in earth_power_options.py)"),
    "CdTe": (0.0032, "First Solar Series 7 datasheet, 25-75 C (opened)"),
}


def draw(n=20_000, seed=1, **fixed):
    """Inputs of earth_power_options.py (same streams) plus those above."""
    p = E.draw(n, seed, **{k: v for k, v in fixed.items() if k in E.INPUT})
    rng = np.random.default_rng(seed + 1000)
    for k, (lo, mo, hi, _) in INPUT.items():
        u = rng.random(n)
        a, b, c = np.log([lo, mo, hi]) if k in LOG else (lo, mo, hi)
        f = (b - a) / (c - a)
        x = np.where(u < f, a + np.sqrt(u * (c - a) * (b - a)), c - np.sqrt((1 - u) * (c - a) * (c - b)))
        p[k] = np.exp(x) if k in LOG else x
    for k, v in fixed.items():
        if k not in p:
            raise KeyError(k)
        p[k] = np.full(n, float(v))
    if "emit" not in fixed:                                # the mean of both faces replaces the single value of the older model
        p["emit"] = (p["front"] + p["back"]) / 2
    return p


# --- orbit ------------------------------------------------------------------------------------------------------------

def light_share(p):
    """p: a draw of steering_swarm_model. Light pressure against the Sun's pull, the same at any distance; laser recoil at 1 AU (m/s2)."""
    m = S.mass(p, S.UNITS["reference"])
    return S0 * AU**2 / C * AREA / m * (1 + p["mirror"]) / MU, S0 * AREA * p["laser_eff"] / C / m 


def pulls(x, where):
    """Pull of the planets as seen from the Sun. where: {planet: position (m)}."""
    g = np.zeros_like(x)
    for b, q in where.items():
        q = q[:, None]; m = MU * S.PLANETS[b][6]
        d = q - x
        g += m * (d / (d * d).sum(0) ** 1.5 - q / (q * q).sum(0) ** 1.5)
    return g


def recoil(x, earth, rec):
    """The beam goes to the Earth, so the unit is pushed away from it."""
    d = x - earth[:, None]
    return rec * AU**2 / (x * x).sum(0) * d / np.linalg.norm(d, axis=0)


def fly(r, angle, beta, rec, years=100.0, dt=0.5 * DAY, every=10, tilt=0.0, node=0.0, ecc=0.0, peri=0.0, bodies=("venus", "earth", "jupiter"), t0=0.0, ease=0.0):
    """ease: years before the start in which planets and recoil grow from nothing to full strength. It stands for units that were
    each put in place with the right speed; a sudden start gives every unit its own drift along the ring.
    Free units. All arguments may be arrays, one value per unit. Leapfrog. Returns times and positions (AU) and velocities."""
    r, angle, beta, rec, tilt, node, ecc, peri = [np.atleast_1d(np.asarray(v, float)) for v in np.broadcast_arrays(r, angle, beta, rec, tilt, node, ecc, peri)]
    mu = MU * (1 - beta)
    nu = angle - peri                                      # true anomaly, about evenly spread for a small eccentricity
    R = r * AU * (1 - ecc**2) / (1 + ecc * np.cos(nu))
    k = np.sqrt(mu / (r * AU * (1 - ecc**2)))
    f = lambda a, b: np.stack([a * np.cos(angle) - b * np.sin(angle), a * np.sin(angle) + b * np.cos(angle), 0 * a])
    x, v = f(R, 0 * R), f(k * ecc * np.sin(nu), k * (1 + ecc * np.cos(nu)))

    def lean(q):                                           # turn about the line of nodes
        e = np.stack([np.cos(node), np.sin(node), 0 * node]); w = np.cross(e.T, q.T).T
        return q * np.cos(tilt) + w * np.sin(tilt) + e * (e * q).sum(0) * (1 - np.cos(tilt))
    x, v = lean(x), lean(v)
    early = int(round(ease * YEAR / dt)); steps = int(round(years * YEAR / dt)) + early
    t0 = t0 - early * dt
    grow = np.ones(steps + 1); grow[:early] = np.sin(np.pi / 2 * np.arange(early) / max(early, 1)) ** 2
    table = {b: S.planet(b, t0 + np.arange(steps + 1) * dt).T for b in set(bodies) | {"earth"}}
    acc = lambda x, i: -mu * x / (x * x).sum(0) ** 1.5 + grow[i] * (pulls(x, {b: table[b][i] for b in bodies}) + recoil(x, table["earth"][i], rec))
    X, V, T = ([x / AU], [v], [0.0]) if not early else ([], [], [])
    a = acc(x, 0)
    for i in range(1, steps + 1):
        v = v + 0.5 * dt * a; x = x + dt * v; a = acc(x, i); v = v + 0.5 * dt * a
        if i >= early and (i - early) % every == 0:
            X.append(x / AU); V.append(v); T.append((i - early) * dt)
    return np.array(T), np.array(X), np.array(V), mu


def track(T, X, V, mu, t0=0.0):
    """What the units of one ring did: wander in and out, along the ring, closest approach to Venus, neighbours."""
    n = X.shape[2]
    rad = np.linalg.norm(X, axis=1)
    lon = np.unwrap(np.arctan2(X[:, 1], X[:, 0]), axis=0); lon = lon - lon[0]
    rate = np.polyfit(T, lon, 1)[0]
    free = lon - np.outer(T, np.median(rate))              # against a frame that turns with the ring
    ven = np.array([S.planet("venus", t0 + t) for t in T]) / AU
    km = AU / 1e3
    apart = np.linalg.norm(X[:, :, : n // 2] - X[:, :, n // 2:], axis=1) * km      # first half and second half are neighbours
    gap = np.linalg.norm(X - ven[:, :, None], axis=1)
    r0 = np.median(rad)
    return dict(in_out_Mkm=np.ptp(rad, axis=0)[: n // 2] / 2 * km / 1e6, along_Mkm=np.ptp(free, axis=0)[: n // 2] / 2 * r0 * km / 1e6,
                venus_Mkm=gap.min(0)[: n // 2] * km / 1e6, venus_min_Mkm=float(gap.min() * km / 1e6),
                apart_min_km=apart.min(0), apart_max_km=apart.max(0), sweep_km=apart, off_plane_Mkm=np.abs(X[:, 2]).max(0)[: n // 2] * km / 1e6)


def fixed_place(r, beta=1.37e-3, rec=1.04e-6, units=24, years=24.4, dt=1.0 * DAY, limit=3.3e-6, with_recoil=False, tilt=0.0):
    """m/s a year to cancel every pull on a unit that keeps an exact place in a ring that turns evenly.
    limit: what the thruster can do (0.1 N on 31 t). Returns yearly effort, the highest pull and the share of time above the limit."""
    a = np.arange(units) / units * 2 * np.pi
    w = np.sqrt(MU * (1 - beta) / (r * AU) ** 3)
    out, top, above, n = np.zeros(units), np.zeros(units), np.zeros(units), int(years * YEAR / dt)
    for i in range(n):
        t = i * dt; q = a + w * t
        x = r * AU * np.stack([np.cos(q), np.sin(q) * np.cos(tilt), np.sin(q) * np.sin(tilt)])
        where = {b: S.planet(b, t) for b in ("venus", "earth", "jupiter")}
        g = pulls(x, where)
        if with_recoil:
            g = g + recoil(x, where["earth"], rec)
        g = np.linalg.norm(g, axis=0)
        out += g * dt; top = np.maximum(top, g); above += g > limit
    return out / years, top, above / n


def neighbours(r, gap, beta=1.37e-3, rec=1.04e-6, units=24, years=24.4, dt=1.0 * DAY):
    """m/s a year that planets and recoil pull two equal units apart, `gap` metres from each other along the ring."""
    a = np.arange(units) / units * 2 * np.pi
    w = np.sqrt(MU * (1 - beta) / (r * AU) ** 3)
    out = np.zeros(units)
    for i in range(int(years * YEAR / dt)):
        t = i * dt; q = np.concatenate([a, a + gap / (r * AU)]) + w * t
        x = r * AU * np.stack([np.cos(q), np.sin(q), 0 * q])
        where = {b: S.planet(b, t) for b in ("venus", "earth", "jupiter")}
        g = pulls(x, where) + recoil(x, where["earth"], rec)
        out += np.linalg.norm(g[:, :units] - g[:, units:], axis=0) * dt
    return out / years


# --- film -------------------------------------------------------------------------------------------------------------

def film(p, r, cap=None):
    """Electricity per m2 (W) and temperature (K). cap: highest temperature allowed; a unit that would run hotter leans
    away from the Sun until it does not."""
    flux = S0 / r**2
    t, e = E.cell(flux, p["cell_eff"], p["cell_beta"], p["absorb"], p["emit"])
    out = flux * e
    if cap is not None:
        ec = p["cell_eff"] * np.clip(1 - p["cell_beta"] * (cap - E.T_REF), 1e-3, 1.15)
        allowed = 2 * p["emit"] * E.SIGMA * cap**4 / (p["absorb"] - ec)
        hot = t > cap
        out, t = np.where(hot, ec * allowed, out), np.where(hot, cap, t)
    return out, t


def faces_differ(p, r, thick=25e-6, k=0.12):
    """Kelvin between the two faces: heat to the back goes through the polyimide (0.12 W/m/K, assumed)."""
    _, t = film(p, r)
    return p["back"] * E.SIGMA * t**4 * thick / k


def wear(p, r, cap=None):
    """How fast the film wears against the same film at 0.70 AU. Heat with light, protons, and a part that ignores distance."""
    t0, t = film(p, REF, cap)[1], film(p, r, cap)[1]
    near = REF / r
    heat = near ** (2 * p["light_order"]) * np.exp(p["ea"] / K_B * (1 / t0 - 1 / t))
    other = p["share_proton"] * near ** p["proton_order"] + 1 - p["share_proton"]
    return p["share_heat"] * heat + (1 - p["share_heat"]) * other


# --- geometry and transfer --------------------------------------------------------------------------------------------

def spiral(r, r0=1.0, tilt_deg=0.0):
    """Speed change (m/s) of a slow electric spiral between two circles round the Sun, with a change of plane (Edelbaum)."""
    a, b = V_EARTH / np.sqrt(r0), V_EARTH / np.sqrt(r)
    return float(np.sqrt(a * a + b * b - 2 * a * b * np.cos(np.pi / 2 * np.radians(tilt_deg))))


def two_burns(r, r0=1.0):
    """Hohmann transfer from one circle to another, m/s, without the escape from the Earth."""
    a = (r + r0) / 2
    v = lambda q: V_EARTH * np.sqrt(2 / q - 1 / a)
    return float(abs(v(r0) - V_EARTH / np.sqrt(r0)) + abs(V_EARTH / np.sqrt(r) - v(r)))


def visit(distance_m, days):
    """Speed change (m/s, one way) to move along the ring by changing the period a little and changing it back."""
    return 2 * distance_m / (3 * days * DAY)


def view(r, exclusion_deg=0.0, n=2_000_000):
    """Shares of the ring: Sun in the way; Sun within `exclusion_deg` of its edge behind the unit or beside it; Earth on the shaded side."""
    q = (np.arange(n) + 0.5) / n * 2 * np.pi
    x, y = r * np.cos(q), r * np.sin(q)
    d = np.hypot(1 - x, y)
    angle = np.arcsin(np.clip(np.abs(y) / d, 0, 1))        # between unit and Sun, seen from the Earth
    size = np.arcsin(R_SUN / AU)
    behind = x < 0
    return dict(blocked=float((behind & (angle < size)).mean()), near_sun=float((angle < size + np.radians(exclusion_deg)).mean()),
                shaded_side=float((x > r * r).mean()))


def venus_blocks(r):
    """Largest share of the ring that Venus can hide from the Earth, planets in one plane, averaged over Venus's place."""
    a = S.PLANETS["venus"][0]
    q = (np.arange(20_000) + 0.5) / 20_000 * 2 * np.pi
    vx, vy = a * np.cos(q), a * np.sin(q)
    dx, dy = vx - 1, vy
    d = np.hypot(dx, dy); ux, uy = dx / d, dy / d
    b = ux + 0 * uy; c = 1 - r * r                         # Earth (1, 0) + s u meets the circle r
    disc = b * b - c
    share = np.zeros_like(q)
    for sign in (-1, 1):
        s = -b + sign * np.sqrt(np.maximum(disc, 0))
        px, py = 1 + s * ux, s * uy
        cosine = np.abs((px * ux + py * uy) / r)           # angle between the line of sight and the radius
        behind = (disc > 0) & (s > d)
        across = np.sqrt(np.maximum(1 - cosine**2, 0))
        width = 2 * R_VENUS * s / d / np.maximum(cosine, 1e-3)      # along the ring
        share += np.where(behind, width / (2 * np.pi * r * AU), 0)
    return float(share.mean())


def sheet(r, spacing=25e3, effort=1.0):
    """Units at `spacing` in one Sun-facing sheet that follows the ring. Units above or below the plane are pulled back with n2 z;
    `effort` is what the outermost row may spend on that (m/s a year)."""
    n = np.sqrt(MU / (r * AU) ** 3)
    row = int(2 * np.pi * r * AU / spacing)
    high = effort / YEAR / n**2
    return dict(one_row=row, half_height_km=float(high / 1e3), rows=2 * int(high / spacing) + 1, units=row * (2 * int(high / spacing) + 1))


# --- comparison -------------------------------------------------------------------------------------------------------

def compare(p, r, cap=None, life=None, longest=None, keep_emitter=False, tilt_deg=0.0, extra_hold=0.0, power_gw=E.RELAY_GW):
    """One distance. Per delivered watt: m2, kg, $; $ per MWh over the life; collectors for 1 TW and collectors built a year.
    life: relative life to use instead of the wear model. longest: no film lasts longer than this (years). extra_hold: more steering, m/s a year. keep_emitter: laser sheet and
    bus outlive the film."""
    out, t = film(p, r, cap)
    ref, _ = film(p, REF, cap)
    down = E.downlink(p); step, _ = E.laser_step(p, r, True, power_gw)
    w = out * step * down                                  # W on the grid per m2
    pw = power_gw * 1e9
    years = p["film_life"] * (1 / wear(p, r, cap) if life is None else life)
    if longest is not None:
        years = np.minimum(years, longest)
    sheet_kg = p["emitter_kg"] * np.pi / 4 * E.EMITTER**2 / AREA * out / ref
    bus = p["bus_kg"] / AREA
    unit = p["film_kg"] + sheet_kg + bus                   # kg per m2 of film
    jet = G0 * p["isp"]
    arrive = unit * (np.exp(spiral(r, tilt_deg=tilt_deg) / jet) - 1)
    hold = unit * (p["hold"] * (REF / r) ** 2 + extra_hold) / jet      # a year
    tx = power_gw * np.pi / 4 * E.microwave_pair(1e9)[1] ** 2 * p["tx_kg"]
    rad = pw / down * (1 - p["dc_dc"] * p["dc_to_rf"] * p["antenna"]) / (2 * p["emit"] * E.SIGMA * 360.0**4) * p["rad_kg"]
    rx = p["rx_kg"] * (1 + p["relay_joint"] * (p["track_kg"] - 1)) * np.pi / 4 * E.receiver(r) ** 2
    hub = (tx + rad + rx) / pw
    film_usd = (p["film_usd"] + arrive * p["propellant_usd_kg"]) / w
    laser_usd = (sheet_kg + bus) * p["space_usd_kg"] / w
    plant_usd = hub * p["space_usd_kg"] + p["rectenna_usd_w"]
    crf = lambda y, i=0.05: i / (1 - (1 + i) ** -y)
    yearly = (film_usd * (crf(years) + p["om_space"]) + laser_usd * (crf(p["plant_life"] if keep_emitter else years) + p["om_space"])
              + hold * p["propellant_usd_kg"] / w + plant_usd * (crf(p["plant_life"]) + p["om_space"]))
    collectors = 1e12 / (w * AREA)
    own = ((p["film_usd"] + arrive * p["propellant_usd_kg"] + (sheet_kg + bus) * p["space_usd_kg"]) * (crf(years) + p["om_space"]) + hold * p["propellant_usd_kg"]) / out / 8.766e-3
    return dict(usd_per_mwh_made=own, film_K=t, w_m2=w, made_m2=out, collectors=collectors, life=years, built_a_year=collectors / years,
                kg_per_w=(unit + arrive) / w + hub, unit_kg_per_w=(unit + arrive) / w, usd_per_w=film_usd + laser_usd + plant_usd, usd_per_mwh=yearly / 8.766e-3,
                w_per_kg_made=out / unit, propellant_share=arrive / unit)


KEYS = ("collectors", "built_a_year", "kg_per_w", "usd_per_w", "usd_per_mwh", "usd_per_mwh_made")


def against(p, radii=RADII, **kw):
    """Every distance against 0.70 AU: P10, P50, P90 of the ratio, and the share of draws in which it is better than 0.70 AU."""
    base = compare(p, REF, **kw)
    out = {}
    for r in radii:
        c = compare(p, r, **kw)
        out[f"{r:g}"] = {k: dict(ratio=E.q(c[k] / base[k]), better=float((c[k] < base[k]).mean()), better_by_5pct=float((c[k] < 0.95 * base[k]).mean())) for k in KEYS}
    return out


def wins(p, radii=RADII, **kw):
    """How often each distance is the best of all."""
    all_ = [compare(p, r, **kw) for r in radii]
    return {k: {f"{r:g}": float(s) for r, s in zip(radii, np.bincount(np.argmin([c[k] for c in all_], 0), minlength=len(radii)) / len(p["emit"]))} for k in KEYS}


def life_to_tie(p, r, key="usd_per_mwh"):
    """Life at r against life at 0.70 AU at which both cost the same (median draw by draw, by bisection)."""
    base = compare(p, REF)[key]
    lo, hi = np.full(len(base), 0.05), np.full(len(base), 5.0)
    for _ in range(40):
        mid = np.sqrt(lo * hi)
        worse = compare(p, r, life=mid)[key] > base
        lo, hi = np.where(worse, mid, lo), np.where(worse, hi, mid)
    return np.sqrt(lo * hi)
