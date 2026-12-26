"""Who gains from a beam of the swarm in space, and where? (A-040; rq-1-11, rq-2-37)

Five ways to give a user electricity, per kW delivered all year: the swarm with its beam (S), the same film beside the
user (A), thin mirrors on a small array (M), a reactor (N), and, for a user in the dark, arrays close by with a short
beam (B). Physics, masses and draws come from earth_power_options.py, the wear law and the trip from swarm_orbit_model.py.

Everything is priced per kg at one price in orbit, so results are in "kg-equivalents": the price itself drops out.
`k` is the price of a kilogram at the user against one in the swarm's orbit.
Screening model. Sources: publications/data/space-power-users/SOURCES.md.
"""
from __future__ import annotations
import numpy as np
import earth_power_options as E
import swarm_orbit_model as O
from power_link_model import AU, SIGMA, optical_spot

S0, HOME, AREA, EMIT_D = E.S0, 0.81, E.UNIT_AREA, E.EMITTER
SHEET = np.pi / 4 * EMIT_D**2
CAP_LIFE, T_MAX = 30.0, 360.0          # years, K; both assumed
MOON_HOP = 6.0e7                       # m, from the Earth-Moon point L1 to the Moon (Turyshev 2026: ~58,000 km)

INPUT = {
    "emitter_kg": (1.5, 3.0, 6.0, "kg/m2; as earth_power_prices.py, no built sheet"),
    "mirror_kg": (0.03, 0.10, 0.30, "kg/m2 deployed; ACS3 sail system, booms and all, is about 0.1; ends assumed"),
    "mirror_eff": (0.75, 0.85, 0.92, "assumed: reflection, pointing and spill"),
    "reactor_kg": (8.0, 16.0, 35.0, "kg/kW at 2 MW and above; 13 (Mason 2021, 1.9 MWe, power system), 20 assumed in NASA's Mars studies (IAC-19 C4.6.8); ends assumed"),
    "reactor_usd": (1.0, 2.0, 5.0, "assumed: price of a kg of reactor against a kg of film or laser"),
    "reactor_life": (7.0, 12.0, 20.0, "yr, assumed"),
    "battery": (0.15, 0.20, 0.30, "kWh/kg usable; 0.15-0.265 cell to system in Turyshev 2026 (ODC); high end assumed"),
    "jitter": (0.1, 1.0, 5.0, "nrad, assumed; 1 in the relay model"),
}
LOG = {"emitter_kg", "mirror_kg", "reactor_kg", "reactor_usd", "jitter"}


def draw(n=20_000, seed=1, **fixed):
    p = O.draw(n, seed, **{k: v for k, v in fixed.items() if k not in INPUT})
    rng = np.random.default_rng(seed + 4040)
    for k, v in INPUT.items():
        u = rng.random(n)
        a, b, c = np.log(v[:3]) if k in LOG else v[:3]
        f = (b - a) / (c - a)
        x = np.where(u < f, a + np.sqrt(u * (c - a) * (b - a)), c - np.sqrt((1 - u) * (c - a) * (c - b)))
        p[k] = np.exp(x) if k in LOG else x
        if k in fixed:
            p[k] = np.full(n, float(fixed[k]))
    return p


_MEMO = {}


def _once(name, p, r, make):
    """Film and wear depend on the draw and the distance only; computing them once makes the maps quick."""
    key = (name, id(p), float(r))
    if key not in _MEMO or _MEMO[key][0] is not p:
        _MEMO[key] = (p, make())
    return _MEMO[key][1]


def film(p, r):
    return _once("film", p, r, lambda: O.film(p, r)[0])


def crf(y, i=0.05):
    return i / (1 - (1 + i) ** -np.asarray(y, float))


def life(p, d):
    """Years the film lasts at d AU: the wear law of A-037, capped for all options alike."""
    return _once("life", p, d, lambda: np.minimum(p["film_life"] / O.wear(p, d), CAP_LIFE))


def yearly(kg, years, p):
    return kg * (crf(years) + p["om_space"])


# --- the swarm ---------------------------------------------------------------------------------------------------------

def collector(p, r=HOME):
    """kg per m2 of film for film, emitter sheet, bus and the trip; W of electricity per m2."""
    out = film(p, r)
    sheet = p["emitter_kg"] * SHEET / AREA * out / film(p, O.REF)       # sized to the electricity it sends, as in A-037, for every option
    unit = p["film_kg"] + sheet + p["bus_kg"] / AREA
    trip = np.exp(O.spiral(r) / (O.G0 * p["isp"])) if r != 1.0 else 1.0
    return unit * trip, out


def beam(p, d, watts, k=1.0, emitter=EMIT_D, r=HOME, far=None, rx_kg=None, share=None, laser=None):
    """Swarm (or, with r and far given, arrays nearby) with a beam to one user. Returns yearly kg-equivalents, kg and
    receiver width per W. share: part of the spot that the receiver covers; None picks the cheapest of a grid.
    emitter: diameter of the sheet that acts as one source; larger than 120 m means several sheets in phase."""
    far = (d + r) * AU if far is None else far
    unit, out = collector(p, r)
    spot = np.pi / 4 * optical_spot(far, emitter, p["jitter"] * 1e-9) ** 2
    rx_panel = p["film_kg"] * p["track_kg"] if rx_kg is None else rx_kg
    hot = np.maximum(2 * p["emit"] * SIGMA * T_MAX**4 - 0.5 * p["absorb"] * S0 / d**2, 300.0) / (1 - 0.45)   # most light per m2
    sent = p["dc_to_laser"] * p["optical_path"] if laser is None else laser
    y_unit, y_rx = crf(life(p, r)) + p["om_space"], crf(life(p, max(d, 0.4))) + p["om_space"]
    best = None
    for x in ((0.01, 0.03, 0.1, 0.3, 0.6, 1.0) if share is None else (share,)):
        caught = (1 - 0.16**x) / 0.84                       # optical_path already counts what a full-size receiver misses
        pv = p["laser_pv"] * p["rx_fill"] * p["dc_dc"]
        light = watts / pv                                  # needed on the receiver; first guess
        for _ in range(4):
            area = np.maximum(x * spot, light / hot)
            weak = np.clip(1 - p["light_slope"] * np.log(E.LIGHT_REF / (light / area)), 0.2, 1.0)
            temp = np.clip(((light / area * 0.55 + 0.5 * p["absorb"] * S0 / d**2) / (2 * p["emit"] * SIGMA)) ** 0.25, 150, 400)
            light = watts / (pv * weak * np.clip(1 - p["laser_beta"] * (temp - 298), 0.6, 1.15))
        made = light / (sent * caught)                      # W of electricity at the collectors
        film = np.maximum(made / out, emitter**2 / EMIT_D**2 * AREA)      # at least one full source
        swarm_kg, rx = film * unit, area * rx_panel
        cost = (swarm_kg * y_unit + k * rx * y_rx) / watts
        now = dict(cost=cost, kg=(swarm_kg + rx) / watts, at_user=rx / watts, units=film / AREA, width=np.sqrt(4 * area / np.pi), step=watts / made)
        if best is None:
            best = now
        else:
            better = cost < best["cost"]
            best = {m: np.where(better, now[m], best[m]) for m in now}
    return best


def beam_free(p, d, watts, k=1.0, sizes=(120.0, 250.0, 500.0, 1000.0), **kw):
    """The same with the size of the source left free: sheets that work in phase over up to a kilometre. Nobody has shown that."""
    best = None
    for e in sizes:
        now = beam(p, d, watts, k, emitter=e, **kw)
        if best is None:
            best = now
        else:
            better = now["cost"] < best["cost"]
            best = {m: np.where(better, now[m], best[m]) for m in now}
    return best


# --- beside the user ----------------------------------------------------------------------------------------------------

def array(p, d, k=1.0, dark_h=0.0, cycle_h=0.0):
    """The same film with structure at the user. dark_h of every cycle_h without sunlight: bigger array and a battery."""
    out = film(p, d)
    out = out * p["track_sun"]
    kg = p["film_kg"] * p["track_kg"] / out
    bat = 0.0
    if dark_h:
        kg = kg * (1 + dark_h / (cycle_h - dark_h) / 0.9)
        bat = dark_h / 1e3 / p["battery"]
    return dict(cost=k * (yearly(kg, life(p, d), p) + yearly(bat, 12.0, p)), kg=kg + bat, at_user=kg + bat)


def mirrors(p, d, k=1.0):
    """Mirrors that bring sunlight to a panel at up to ~2 kW/m2."""
    ec = p["cell_eff"] * np.clip(1 - p["cell_beta"] * 45, 0.5, 1)
    per_m2 = S0 / d**2 * p["mirror_eff"] * ec
    kg = p["mirror_kg"] / per_m2 + p["film_kg"] * p["track_kg"] / (2000.0 * ec)
    return dict(cost=k * yearly(kg, life(p, max(d, 1.0)), p), kg=kg, at_user=kg)


def reactor(p, watts, k=1.0):
    """150 kg/kW at 100 kW (NASA's 15 t limit) falling to the drawn value at 2 MW, level beyond that."""
    kg = p["reactor_kg"] * np.maximum(1.0, (2e6 / watts) ** 0.75) / 1e3
    return dict(cost=k * p["reactor_usd"] * yearly(kg, p["reactor_life"], p), kg=kg, at_user=kg)


def options(p, d, watts, k=1.0, dark=None, free=False, hop=MOON_HOP, **kw):
    """All options for one user. dark: (hours, cycle) for a user without steady sunlight; then B counts too."""
    f = beam_free if free else beam
    out = {"S": f(p, d, watts, k, **kw), "N": reactor(p, watts, k)}
    if dark is None:
        out |= {"A": array(p, d, k), "M": mirrors(p, d, k)}
    else:
        if dark[0] < dark[1]:
            out["A"] = array(p, d, k, *dark)
        out["B"] = f(p, d, watts, k, **{**kw, "r": d, "far": hop})
    return out


def winner(o, leave=()):
    """Share of draws in which each option is cheapest."""
    keys = [k for k in o if k not in leave]
    w = np.argmin(np.array([np.broadcast_to(o[k]["cost"], o["S"]["cost"].shape) for k in keys]), axis=0)
    return {k: float((w == i).mean()) for i, k in enumerate(keys)}


def rival(o, leave=()):
    return np.min([np.broadcast_to(o[k]["cost"], o["S"]["cost"].shape) for k in o if k != "S" and k not in leave], axis=0)


# --- a user who moves to the collector ------------------------------------------------------------------------------------

def on_board(p, load_kg_kw, r=HOME):
    """Computing with its own array near the Earth, against the same machine at r AU. Yearly kg-equivalents per W.
    The load (radiator, chips, structure) is the same at both places and pays the trip."""
    a1, ar = film(p, 1.0) * p["track_sun"], film(p, r) * p["track_sun"]
    s = p["film_kg"] * p["track_kg"]
    trip = np.exp(O.spiral(r) / (O.G0 * p["isp"]))
    near = yearly(s / a1, life(p, 1.0), p) + yearly(load_kg_kw / 1e3, 7.0, p)
    there = yearly(s / ar, life(p, r), p) + yearly(load_kg_kw / 1e3, 7.0, p)
    far = trip * there
    return dict(near=near, far=far, ratio=far / near, ratio_without_trip=there / near, array_share=(s / a1) / (s / a1 + load_kg_kw / 1e3), film_ratio=a1 / ar)


# --- a user who carries its power ---------------------------------------------------------------------------------------

def carried(dv, days, isp, eff=0.6):
    """W of electricity per kg of vehicle at the start, constant thrust for `days`, and share of propellant."""
    ve = O.G0 * isp
    prop = 1 - np.exp(-dv / ve)
    return prop * ve**2 / (2 * eff * days * 86400), prop


# --- size ----------------------------------------------------------------------------------------------------------------

def swarm_power(p, units=1e5, r=HOME):
    out = film(p, r)
    made = out * AREA * units
    return made, made * E.laser_step(p, r)[0]


def growth_needed(start_gw, start_year, goal_gw, year):
    return (goal_gw / start_gw) ** (1 / (year - start_year)) - 1
