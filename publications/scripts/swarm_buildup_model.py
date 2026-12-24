"""How fast can Phase 2 be built, and what holds it back? (rq-2-35, rq-2-34, rq-2-20)

Quarterly steps. Seed factories copy themselves until a target count is reached, then make collectors.
Delivered power is the least of: collectors in place x link efficiency, relays, ground stations.
Ranges come from the Phase 2 consensus documents; those marked `assumed` have no source.
"""
from __future__ import annotations
import numpy as np
from power_link_model import EMITTER

UNIT_W = 48.6e6
GOALS = (100, 1000)
RANGES = {
    "t_copy": (1.0, 1.75, 2.0),        # yr, BOM 12 months; consensus 18-24
    "film": (2000, 2900, 5000),        # m2/day per node, consensus
    "uptime": (0.5, 0.7, 0.85),        # assumed
    "fail": (0.02, 0.05, 0.10),        # factories lost per year, assumed
    "eff": (0.0162, 0.0283, 0.0554),   # UNIT_W to the grid: triangle with the P10/50/90 of power_link_model direct_relay
                                       # times film_heat (2.3/3.2/4.5%, sourced inputs of 2026-12-24; before 8.1/10.0/12.3%)
    "st_peak": (15, 40, 80),           # ground stations finished per year at full pace, assumed
    "st_ramp": (8, 12, 20),            # yr from first station to full pace, assumed
    "relay_peak": (20, 60, 120),       # GW of relay per year at full pace, assumed
    "life": (10, 20, 25),              # yr, collector life (consensus 10-25)
}


def draw(rng, n=1):
    return {k: rng.triangular(*v, n) for k, v in RANGES.items()}


def run(p, seed_nodes=5, target_nodes=320, station_lead=0.0, copies=True, years=150, dt=0.25, first_station=10.0):
    """One or many draws at once. station_lead: years before Phase 2 that ground building starts.

    Returns, per goal (GW), the year each draw first delivers it (inf = never) and what limited it last
    (0 collectors, 1 stations, 2 relays).
    """
    z = np.zeros_like(p["film"])
    n, col, st, rl = z + seed_nodes, z.copy(), z.copy(), z.copy()
    hit = {g: z + np.inf for g in GOALS}
    last = {g: z - 1 for g in GOALS}
    per_node = p["film"] * 365 * p["uptime"] / 5e4
    for i in range(int(years / dt)):
        t = i * dt
        grow = (n < target_nodes) & copies
        n = np.where(grow, np.minimum(target_nodes, n * 2 ** (dt / p["t_copy"])), n)
        share = np.where(grow, 0.1, 1 - p["fail"] * p["t_copy"] if copies else 1.0)
        col = col + dt * (per_node * n * share - col / p["life"])
        s = t + station_lead - first_station
        if s > 0:
            st = st + dt * p["st_peak"] * np.minimum(1, s / p["st_ramp"])
        if t > 5:
            rl = rl + dt * p["relay_peak"] * min(1, (t - 5) / 10)
        lim = np.stack([col * UNIT_W * p["eff"] / 1e9, st, rl])
        got = lim.min(0)
        for g in GOALS:
            todo = np.isinf(hit[g])
            last[g] = np.where(todo & (got < g), lim.argmin(0), last[g])
            hit[g] = np.where(todo & (got >= g), t, hit[g])
    return hit, last, dict(collectors=col, nodes=n)


def study(n=1500, seed=3, eff=None, extra_area=0.0, **kw):
    """extra_area: m2 of further sheet (the emitter) each collector needs, if factories make it as fast as film."""
    p = draw(np.random.default_rng(seed), n)
    p["film"] = p["film"] / (1 + extra_area / 5e4)
    if eff:
        p["eff"] = np.full(n, eff)
    hit, last, _ = run(p, **kw)
    q = lambda x: [None if np.isinf(v) else round(float(v), 1) for v in np.percentile(x, [10, 50, 90], method="nearest")]
    return {f"{g}GW": dict(years_p10_p50_p90=q(hit[g]), never=float(np.isinf(hit[g]).mean()),
                           last_limit={k: round(float((last[g] == i).mean()), 3) for i, k in enumerate(("collectors", "stations", "relays"))}) for g in GOALS}


def steady_replacement(p, units):
    """Nodes needed only to replace collectors that wear out."""
    return units / p["life"] / (p["film"] * 365 * p["uptime"] / 5e4)


def phase_overlap(n=20_000, seed=5):
    """Phase 1 start and end if it waits for a gate instead of for all of Phase 0 (content.ts lengths, D-02 gate window)."""
    rng = np.random.default_rng(seed)
    p0, p1 = rng.uniform(10, 15, n), rng.uniform(20, 30, n)
    kdp = rng.triangular(72, 108, 180, n) / 12
    start = {"after_all_of_phase_0": np.maximum(p0, kdp), "at_kdp_0b": kdp, "at_year_4": np.full(n, 4.0)}
    return {k: dict(phase1_start_p50=float(np.median(s)), phase1_end_p50=float(np.median(s + p1))) for k, s in start.items()}


def summary():
    s = {f"factories_{n}": study(target_nodes=n, station_lead=20) for n in (40, 80, 160, 320, 640, 1280, 2560, 5120)}
    s["factories_1280_stations_start_with_phase_2"] = study(target_nodes=1280)
    for n in (1280, 2560):
        s[f"factories_{n}_emitter_sheet_included"] = study(target_nodes=n, station_lead=20, extra_area=np.pi / 4 * EMITTER**2)
    s["factories_1280_link_20pct"] = study(target_nodes=1280, station_lead=20, eff=0.206)
    s["no_copying"] = study(copies=False, station_lead=20)
    s["overlap"] = phase_overlap()
    mode = {k: v[1] for k, v in RANGES.items()}
    s["units_for_1TW"] = 1e12 / UNIT_W / mode["eff"]
    s["factories_to_replace_worn_units_at_1TW"] = steady_replacement(mode, s["units_for_1TW"])
    p = draw(np.random.default_rng(3), 20_000)
    s["factories_to_replace_p10_p50_p90"] = np.percentile(steady_replacement(p, 1e12 / UNIT_W / p["eff"]), [10, 50, 90]).tolist()
    return s
