"""How many factories, how fast do they copy, and what limits them? (A-015; rq-2-34, rq-1-44, rq-0-45)

Extends swarm_buildup_model.py, which stays as it was so that archived results reproduce. New here:
  work()       factory time per collector, from ground lines: film, laser sheet (coating, laser chips, placing parts)
  build_time() years one factory needs for a copy of itself, from mass flow alone
  imports()    tonnes from Earth per collector and per factory
  run()        build-up year by year, with factory life, spares, own power use, and an optional cap on launches
  quality()    loss of quality per copying generation, with and without inspection

Screening model. INPUT holds triangular ranges (low, mode, high) with a source; "assumed" means judgement. Tonnes, years.
Sources are listed in publications/data/factory-fleet/SUMMARY.md.
"""
from __future__ import annotations
import numpy as np
import material_demand_model as M
import swarm_buildup_model as B
from power_link_model import EMITTER

AREA, SHEET, NODE = 5e4, np.pi / 4 * EMITTER**2, 2400.0
YEAR_H = 8766.0
UNIT_081 = B.UNIT_W / 1.17                       # W per collector at 0.81 AU (swarm-orbit: 1.17 times as many units)
GOALS = (100, 1000)
IEA = "IEA PVPS T12-33:2026, site of 5 GW a year"
PV_SITE = dict(ingot=(6960.0, 9500.0), wafer=2700.0, cell=2480.0, panel=3010.0, facilities=6550.0,      # t of machines, tables 56-59
               modules_m2=25_500_741.0, cells_m2=23_678_425.0, ingot_t=25_902.0, steel=11_800.0)         # ingot: from 0.0367 kg per kg over the life of the plant

INPUT = {
    # output per tonne of machine and year
    "line": (700.0, 1100.0, 2500.0, "m2 of finished cell per t of machines a year. Mode: whole silicon site, " + IEA + "; low: with the steel of its buildings; high: cell, panel and half the facilities, as if film needs no ingot or wafer"),
    "line_share": (0.20, 0.32, 0.45, "share of factory mass that is process machinery and robots: 760 of 2,400 t (Claude, bom-2-3); ends assumed"),
    "ground_up": (0.75, 0.85, 0.92, "uptime behind the ground figures, assumed"),
    "r": (0.3, 1.0, 3.0, "kg of machinery per kg of factory a year, running all the time. Design studies 0.4-2.2, consensus 1.5-6 for metal; no machine has shown any of it; assumed"),
    # laser sheet
    "coat": (0.5, 1.0, 3.0, "passes over the tile area, each as heavy as the whole cell route, assumed"),
    "chip_mm2": (0.5, 2.1, 10.0, "mm2 of laser wafer per tile. 2.1: one chip of 30 W, 4.2 mm long, about 0.5 mm wide (Coherent SES30; width of chip assumed)"),
    "chip_yield": (0.3, 0.5, 0.8, "assumed"),
    "wafer_line": (1.0, 3.0, 8.0, "m2 of laser wafer per t of machines a year: 36,000 six-inch wafers a month at WIN Semiconductors in 2019 (Taipei Times), over an assumed 1,000-8,000 t of tools"),
    "parts": (3.0, 10.0, 40.0, "parts placed per tile, assumed"),
    "place": (1.5e7, 5e7, 1e8, "parts per t of placing machine a year: 60,000 an hour from 3.5 t (Siemens HS60, theoretical), a third to all of it real; assumed"),
    # factory
    "closure": (0.90, 0.94, 0.98, "share of a factory's mass made in space: consensus 90-94%, Claude 4.6 98%"),
    "fac_life": (15.0, 20.0, 25.0, "yr: 25 in the consensus, 20 in Claude 4.6; low end assumed"),
    "spares": (0.03, 0.06, 0.15, "share of factory mass a year, as in material_demand_model"),
    "mw": (20.0, 35.0, 50.0, "MW a factory uses, consensus 20-50"),
    # life of film at 0.81 AU over 0.70: lognormal in draw()
}
LOG = {"line", "r", "coat", "chip_mm2", "wafer_line", "parts", "place"}
TILE = 0.05**2 / 0.85                            # m2 of sheet per tile: 5 cm tiles, 85% filled


def draw(n=10_000, seed=3, **fixed):
    """Inputs of the old build-up model, of material_demand_model and of this one, for the same draws."""
    p = B.draw(np.random.default_rng(seed), n)
    rng = np.random.default_rng(seed + 100)
    p.update({k: M.tri(rng.random(n), *v[:3], k in LOG) for k, v in INPUT.items()})
    p["life"] = p["life"] * np.exp(np.log(1.48) + 0.22 * rng.standard_normal(n))      # film-ageing: 1.48 (1.19-2.08)
    m = M.draw(n, seed + 200)
    both, film = M.unit(m, True), M.unit(m, False)
    for name, beam in (("beam", both), ("load", film)):
        p["t_" + name] = beam.sum(0)
        for rock in ("rock_new", "moon_now"):
            p[f"local_{name}_{rock}"] = M.closure(beam, m[rock])
    p.update({k: m[k] for k in ("launch", "to_high", "insurance", "hw", "import_usd")})
    for k, v in fixed.items():
        if k not in p:
            raise KeyError(k)
        p[k] = np.full(n, float(v))
    return p


# ---------- output ----------
def work(p, beam=True):
    """Machine-years (t of process machinery x years, running as on the ground) per collector, by part."""
    tiles = SHEET / TILE
    out = dict(film=AREA / p["line"])
    if beam:
        out.update(coating=SHEET * p["coat"] / p["line"], chips=tiles * p["chip_mm2"] * 1e-6 / p["chip_yield"] / p["wafer_line"],
                   placing=tiles * p["parts"] / p["place"])
    return out


def per_factory(p, beam=True):
    """Collectors a year from one factory that makes nothing else."""
    return NODE * p["line_share"] / p["ground_up"] * p["uptime"] / sum(work(p, beam).values())


def film_rate(p):
    """m2 of film a day from one factory running all the time, to compare with the consensus 2,000-5,000."""
    return NODE * p["line_share"] * p["line"] / p["ground_up"] / 365


def build_time(p, share=1.0):
    """Years for one factory to make the local part of a copy, with this share of its time."""
    return p["closure"] / (p["r"] * p["uptime"] * share)


def stages(p_u=None, n=10_000, seed=8):
    """Second method for r: t of machinery needed per t of parts a year, added over the steps. Ranges assumed unless noted."""
    rng = np.random.default_rng(seed)
    t = lambda *v: M.tri(rng.random(n), *v, True)
    refine = t(0.10, 0.25, 0.80)                                       # material_demand_model, one sourced point 0.23
    chips_kg_h = 22.4 * t(0.05, 0.15, 0.40) * 1e3 / t(3.0, 4.0, 5.0) * 7.85e-6 * 3600   # Haas VF-2: 22.4 kW, 3.54 t; J/mm3 assumed
    form = 3.54 / (chips_kg_h * YEAR_H / 1e3) * t(0.3, 1.0, 3.0) * t(2.0, 5.0, 15.0)     # kg of chips per kg of part; machines per spindle
    robots = t(0.03, 0.077, 0.3)                                       # 280 t for 3,650 t a year (Claude, bom-2-3)
    power = t(40.0, 80.0, 200.0) * 1e6 / (YEAR_H * 3600) * t(8.0, 16.0, 30.0) / 1e3      # MJ/kg; kg per kW with radiators, 810 t for 50 MW
    return 1 / ((refine + form + robots + power) * t(1.2, 1.5, 2.2))   # frame, tanks, control: 28% of mass and more


# ---------- imports ----------
def imports(p, beam=True, made="rock_new"):
    """t from Earth per collector and per factory."""
    k = "beam" if beam else "load"
    return p["t_" + k] * (1 - p[f"local_{k}_{made}"]), NODE * (1 - p["closure"])


def import_cost(p, tonnes):
    return tonnes * 1e3 * (p["hw"] * p["import_usd"] + p["launch"] * p["to_high"]) * (1 + p["insurance"])


LEO = 1.44                                       # t to low orbit per t at work, material-demand: 44,600 / 31,000


# ---------- fleet ----------
def need_for_wear(p, units, beam=True):
    """Factories that only hold `units` collectors: collectors that wear out, spares, and factories that end or fail."""
    f = units / p["life"] / per_factory(p, beam)
    return f / np.maximum(1 - overhead(p), 1e-9), f


def overhead(p):
    """Share of factory time spent on holding the fleet itself."""
    lost = p["fail"] + 1 / p["fac_life"]
    return np.minimum((lost + p["spares"]) * build_time(p), 1)


def units_for(p, gw, beam=True):
    return gw * 1e9 / UNIT_081 / (p["eff"] if beam else 0.90)          # 0.90: DC conversion on board, power_link_model


def run(p, target, beam=True, seed_nodes=5, share=0.9, years=150, dt=0.25, station_lead=20.0, first_station=10.0, cap=None, made="rock_new", whole=True):
    """Quarterly steps, all draws at once. whole: a copy only works when it is finished, so a fleet doubles in one build time; otherwise each
    new machine works at once and it doubles in 0.69 of that. cap: launches of 100 t a year for imports; collectors then wait for their parts, factories first."""
    z = np.zeros_like(p["film"])
    n, col, st, rl, imp = z + seed_nodes, z.copy(), z.copy(), z.copy(), z.copy()
    rate, T, lost = per_factory(p, beam), build_time(p), p["fail"] + 1 / p["fac_life"]
    unit_t, fac_t = imports(p, beam, made)
    keep = np.minimum(p["spares"] * T, 1)
    hit = {g: z + np.inf for g in GOALS}
    limit = {g: z - 1 for g in GOALS}
    at = {g: z + np.nan for g in GOALS}
    peak, full = z.copy(), z + np.inf
    eff = p["eff"] if beam else 0.90
    for i in range(int(years / dt)):
        t = i * dt
        room = np.maximum(share - keep, 0) / T                          # copies per factory a year at most
        fast = room * n * (np.log(2) if whole else 1.0)
        want = np.minimum(np.maximum(target - n, 0) / dt + lost * n, fast)
        grow = want >= fast                                             # flat out: the whole share is tied up in copies under way
        if cap is not None:
            want = np.minimum(want, cap * 100 / LEO / fac_t)
        used = np.where(grow & (want >= fast), np.maximum(share, keep), want / np.maximum(n, 1e-9) * T + keep)
        made_col = rate * n * np.maximum(1 - used, 0)
        if cap is not None:
            made_col = np.minimum(made_col, np.maximum(cap * 100 / LEO - want * fac_t, 0) / unit_t)
        n = n + dt * (want - lost * n)
        col = col + dt * (made_col - col / p["life"])
        flow = want * fac_t + made_col * unit_t + n * p["spares"] * fac_t
        imp = imp + dt * flow
        peak = np.maximum(peak, flow * LEO / 100)
        full = np.where(np.isinf(full) & (n >= 0.99 * target), t, full)
        s = t + station_lead - first_station
        if s > 0:
            st = st + dt * p["st_peak"] * np.minimum(1, s / p["st_ramp"])
        if t > 5:
            rl = rl + dt * p["relay_peak"] * min(1, (t - 5) / 10)
        net = np.maximum(col * UNIT_081 - n * p["mw"] * 1e6, 0) * eff / 1e9     # factories use power of the swarm (CI-85)
        lim = np.stack([net, st, rl]) if beam else net[None]
        got = lim.min(0)
        for g in GOALS:
            todo = np.isinf(hit[g])
            limit[g] = np.where(todo, lim.argmin(0), limit[g])
            now = todo & (got >= g)
            hit[g] = np.where(now, t, hit[g]); at[g] = np.where(now, imp, at[g])
    return dict(hit=hit, limit=limit, imported_at=at, imported=imp, flow=flow, peak=peak, full=full, factories=n, collectors=col)


# ---------- copying errors ----------
def quality(eps, found=0.0, gens=40, checker_drifts=False):
    """Quality after each generation. A copy loses `eps` of what its parent had; inspection finds and repairs the share `found` of all
    faults present. If the inspection gear is copied too, what it finds falls with the quality of the factory that made it."""
    s = np.ones(gens + 1)
    for g in range(gens):
        bad = 1 - s[g] * (1 - eps)
        s[g + 1] = 1 - bad * (1 - found * (s[g] if checker_drifts else 1.0))
    return s


def inspection_needed(eps, loss=0.05):
    """Share of faults to find and repair in every generation so that the loss settles at `loss`."""
    bad = 1 - (1 - loss) * (1 - eps)
    return max(0.0, 1 - loss / bad)


def pct(x, d=None):
    v = np.percentile(x, [10, 50, 90], method="linear" if np.isfinite(x).all() else "nearest")
    return [None if not np.isfinite(i) else (float(f"{i:.3g}") if d is None else round(float(i), d)) for i in v]
