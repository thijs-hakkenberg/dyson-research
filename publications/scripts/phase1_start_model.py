"""When can Phase 1 start, and what does each start date cost per year? (A-012; rq-1-52, rq-0-63)

A schedule network of the Phase 0A gates, the optional 0B and Phase 1, with uncertain durations, failed gates and
rework. Each activity has a cost spread evenly over its duration. All options see the same draws.

Screening model. INPUT holds triangular ranges (low, mode, high) with their source; "assumed" means judgement.
Years are programme years: there are no funds and no legal entity, so year 0 has no calendar date (D-07).
Phase 0 costs come from phase0_cost_risk.py (consensus envelopes, cost growth median 1.3, P90 2.0).
Money is billions of constant dollars.
"""
from __future__ import annotations

import numpy as np
from scipy.stats import norm

from phase0_cost_risk import Settings, load_bom, sample_lines

GRAPH = "content.ts PHASE_1_TIMELINE"
INPUT = {
    # Phase 0A durations, years
    "desk": (1.0, 1.5, 2.5, "assumed: demand, cost and target studies (rq-0-58, 0-57, 0-61)"),
    "scout_pdr": (1.0, 1.5, 2.0, "gate 0a-scout-pdr, months 12-24"),
    "scout_build": (2.5, 3.5, 5.0, "g-scout-flight, months 48-108, less the PDR date; shape assumed"),
    "scout_flight": (1.5, 2.0, 3.0, "assumed: cruise and sampling"),
    "scout_again": (1.5, 2.5, 3.0, "g-target: one further wave, at most 36 months"),
    "rd1": (2.0, 3.0, 4.0, "0a-mtr, months 24-60; TRL 4"),
    "pf_build": (3.0, 4.0, 5.5, "pf-results, months 84-144, less cruise and review; shape assumed"),
    "window": (0.0, 0.5, 1.0, "assumed: wait for a launch window"),
    "pf_cruise": (1.0, 1.75, 3.0, "bom-0-12: 1.5-2 yr, GPT 1-3"),
    "pf_work": (0.5, 0.6, 1.0, "bom-0-12: KDP-0B on about 6 months of surface data"),
    "pf_again": (2.0, 2.5, 3.5, "assumed: rebuild of the pathfinder"),
    "ep_rig": (1.5, 2.0, 3.0, "bom-0-11: start wear tests in year 1-2, own cells built meanwhile"),
    "ep_wear": (1.4, 2.0, 2.9, "bom-0-11: 10-20 thousand hours before KDP-0B, at 80% running time"),
    "robot_demo": (2.5, 3.5, 5.0, "assumed: mating and robotics shown in Earth orbit after rd1"),
    "review": (0.25, 0.5, 1.0, "assumed: gate review"),
    "licence_again": (1.0, 1.5, 2.0, "ruling G-1.3: one bounded reapplication; length assumed"),
    "ob": (3.0, 5.0, 6.5, "bom-0-11: 3-5 yr; bom-0-10: 6-6.5 yr"),
    # chances
    "p_target": (0.15, 0.35, 0.55, "assumed: a scout wave finds no usable target (D-01 A3)"),
    "p_pf": (0.10, 0.20, 0.35, "pathfinder lost: NASA TM-2018-220034 small satellites 24%; a review of Mars missions has 26 setbacks in 44"),
    "p_licence": (0.10, 0.25, 0.40, "assumed: first licence request refused"),
    "p_econ": (0.10, 0.30, 0.50, "assumed: 0B passes demand and economics; rq-0-61 has it at 2-6 times Earth supply and ruling G-1.7 then needs the owner"),
    "p_ep": (0.10, 0.25, 0.50, "assumed: the first wear test fails and is repeated"),
    "desk_catch": (0.5, 0.7, 0.9, "assumed: desk studies see a 'no' that the gate would give"),
    "desk_false": (0.02, 0.05, 0.15, "assumed: desk studies stop a 0B that would have passed"),
    # Phase 1 durations, years
    "collector": (2.5, 3.0, 4.0, GRAPH + " 36 months; spread assumed"),
    "blanket": (3.0, 4.0, 5.0, GRAPH + " 48 months; spread assumed"),
    "pilot": (1.0, 1.5, 3.0, GRAPH + " 12 months; bom-1-1 wants 3-10 pathfinder flights"),
    "node_design": (2.5, 3.0, 4.0, GRAPH + " 36 months"),
    "node_build": (1.5, 2.0, 3.0, GRAPH + " 24 months"),
    "robots": (3.0, 4.0, 5.0, GRAPH + " 48 months"),
    "control": (3.0, 4.0, 5.0, GRAPH + " 48 months, after collector design"),
    "tugs": (2.5, 3.0, 4.0, GRAPH + " 36 months"),
    "tug_fleet": (1.5, 2.0, 3.0, GRAPH + " 24 months"),
    "driver_design": (4.0, 5.0, 6.0, GRAPH + " 60 months"),
    "driver_install": (2.5, 3.0, 4.0, GRAPH + " 36 months"),
    "batch": (0.75, 1.0, 1.5, GRAPH + " 12 months"),
    "first100": (3.0, 4.0, 5.0, GRAPH + " months 108-156"),
    "to1000": (7.0, 9.5, 12.0, GRAPH + " month 156 to months 240-300"),
    # shares of an item's cost that are development
    "d_collector": (0.03, 0.05, 0.08, "assumed: design plus pilot of 3-10 units and the pilot line"),
    "d_blanket": (0.05, 0.08, 0.12, "assumed"),
    "d_node": (0.15, 0.20, 0.30, "assumed"),
    "d_robots": (0.30, 0.40, 0.50, "assumed"),
    "d_control": (0.50, 0.60, 0.75, "assumed"),
    "d_tugs": (0.30, 0.40, 0.50, "assumed"),
    "d_lunar": (0.10, 0.15, 0.25, "assumed: drivers, plant and catcher"),
    "node_ops": (0.20, 0.30, 0.40, "assumed: share of the node's cost after launch; bom-1-4 totals cover 5-10 yr of use"),
    "nre_p1": (0.25, 0.35, 0.50, "assumed: share of bom-0-11 that Phase 1 needs too (tug propulsion, mating, autonomy, comms)"),
    "nre_r1": (0.30, 0.40, 0.50, "assumed: share of the 0B-only part spent before the mid-term review"),
    "core": (0.05, 0.10, 0.20, "assumed: $B a year for programme management; no BOM line owns it (rq-0-87)"),
    "hold": (0.10, 0.20, 0.32, "share of the yearly rate kept while waiting for the gate; top from bom-0-10, 40 of 125 people"),
    # rework
    "p_node": (0.20, 0.35, 0.60, "assumed: KDP-0B changes the node; D-04 re-decides its place there"),
    "f_node": (0.10, 0.30, 0.60, "assumed: share of the node design done again"),
    "p_route": (0.30, 0.50, 0.70, "assumed: the first power goes by geostationary arrays (rq-2-37)"),
    "t_route": (1.0, 3.0, 8.0, "assumed: year in which that is settled"),
    "f_route": (0.20, 0.40, 0.70, "assumed: share of collector design and pilot done again"),
}
# development activities that slip as past missions did; flights, waits, reviews and serial production do not
SLIPS = ("desk", "scout_pdr", "scout_build", "rd1", "pf_build", "pf_again", "ep_rig", "robot_demo", "ob", "collector", "blanket",
         "pilot", "node_design", "node_build", "robots", "control", "tugs", "tug_fleet", "driver_design", "driver_install", "batch", "first100")
SLIP_FIT = "40 NASA missions: schedule growth median 16.1%, mean 21.5%, largest 84.2%, least 0 (Bitten, Emmons, Freaner)"
RHO_SLIP = 0.3          # assumed: common part of the slips, as for cost
CHANCES = ("target", "target2", "pf", "pf2", "licence", "licence2", "econ", "ep", "desk", "node", "route")
SUNSET = 15.0           # KDP-0B at month 180, automatic (ruling G-1.5/1.6)
P2_LICENCE = 0.3        # assumed: the second licence request also fails

# low and high end of each Phase 1 item, $B (content.ts, provisional-bom.ts)
P1_COST = {"collectors": (60, 160), "blankets": (15, 40), "robots": (1.8, 4.8), "node": (9, 24), "drivers": (4.8, 12.8),
           "tugs": (1.2, 3.2), "control": (3, 8), "plant": (3, 50), "catcher": (2, 15)}

START0 = "after Phase 0"
KDP = "at KDP-0B"
TARGET = "at the target gate"
OPTIONS = {
    "A sequential": dict(start=START0, early="none"),
    "C at KDP-0B": dict(start=KDP, early="none"),
    "M1 year 8, design and pilot": dict(start=8.0, early="safe"),
    "M2 year 8, all development": dict(start=8.0, early="all"),
    "D1 target gate, design and pilot": dict(start=TARGET, early="safe"),
    "D2 target gate, all development": dict(start=TARGET, early="all"),
    "B1 year 4, design and pilot": dict(start=4.0, early="safe"),
    "B2 year 4, all development": dict(start=4.0, early="all"),
}
YEARS = 110


def _tri(u, lo, mo, hi):
    f = (mo - lo) / (hi - lo)
    return np.where(u < f, lo + np.sqrt(u * (hi - lo) * (mo - lo)), hi - np.sqrt((1 - u) * (hi - lo) * (hi - mo)))


def draw(n=20_000, seed=1, growth=(1.3, 2.0), slips=True, **fixed):
    rng = np.random.default_rng(seed)
    p = {k: _tri(rng.random(n), *v[:3]) for k, v in INPUT.items()}
    u = {k: rng.random(n) for k in CHANCES}
    z0 = rng.standard_normal(n)
    s = np.log(21.5 / 16.1) * 2
    for k in SLIPS:
        z = np.sqrt(RHO_SLIP) * z0 + np.sqrt(1 - RHO_SLIP) * rng.standard_normal(n)
        if slips:
            p[k] = p[k] * (1 + np.minimum(0.161 * np.exp(np.sqrt(s) * z), 0.842))
    c0, z90 = rng.standard_normal(n), norm.ppf(0.9)
    g = lambda: np.sqrt(0.3) * c0 + np.sqrt(0.7) * rng.standard_normal(n)
    cost = {}
    for k, (lo, hi) in P1_COST.items():
        a, b = g(), g()
        x = np.exp(0.5 * np.log(lo * hi) + np.log(hi / lo) / (2 * z90) * a)
        cost[k] = x * np.exp(np.log(growth[0]) + np.log(growth[1] / growth[0]) / z90 * b) if growth else x
    lines = sample_lines(load_bom(), Settings(n=n, seed=seed + 100, growth=growth))
    p0 = {k: (a / 1e9, b / 1e9) for k, (a, b) in lines.items()}
    for k, v in fixed.items():
        if k not in INPUT:
            raise KeyError(k)
        p[k] = np.full(n, float(v))
    return dict(p=p, u=u, p1=cost, p0=p0, n=n)


def phase0(d, small=False):
    """Gates and Phase 0 activities. Returns dates, and activities as (name, start, end, cost)."""
    p, u, c = d["p"], d["u"], d["p0"]
    econ = u["econ"] < p["p_econ"]
    stop = np.where(econ, u["desk"] < p["desk_false"], u["desk"] < p["desk_catch"]) if small else np.zeros(d["n"], bool)
    # the part Phase 1 needs as well: tug propulsion, mating and robotics
    ep = p["ep_rig"] + p["ep_wear"] * np.where(u["ep"] < p["p_ep"], 2, 1)
    mating = p["rd1"] + p["robot_demo"]
    ready = np.maximum(ep, mating)
    # scouts and target gate
    pdr = p["scout_pdr"]
    fly = pdr + p["scout_build"]
    t1 = fly + p["scout_flight"]
    bad1, bad2 = u["target"] < p["p_target"], u["target2"] < p["p_target"]
    target = np.where(bad1, t1 + p["scout_again"], t1)
    no_target = bad1 & bad2
    # 0B-only ground work and pathfinder
    r0 = p["desk"] if small else np.zeros(d["n"])
    mtr = r0 + p["rd1"]
    pfb = mtr + p["pf_build"]
    trip = p["window"] + p["pf_cruise"] + p["pf_work"]
    res1 = np.maximum(pfb, target) + trip
    lost, lost2 = u["pf"] < p["p_pf"], u["pf2"] < p["p_pf"]
    res = np.where(lost, res1 + p["pf_again"] + trip, res1)
    refused = u["licence"] < p["p_licence"]
    lic = res + refused * p["licence_again"]
    no_lic = refused & (u["licence2"] < P2_LICENCE)
    full = np.maximum(lic, ready) + p["review"]
    short = stop | no_target
    raw = np.where(stop, ready + p["review"], np.where(no_target, np.maximum(target, ready) + p["review"], full))
    late = raw > SUNSET
    kdp = np.minimum(raw, SUNSET)
    go = econ & ~short & ~late & ~(lost & lost2) & ~no_lic
    end0 = np.where(go, kdp + p["ob"], np.maximum(kdp, np.where(stop, target, 0)))
    gate = np.maximum(kdp, ready + p["review"])
    acts = []

    def add(name, s, e, x, on=True, cut=None):
        s, e = np.broadcast_to(s, d["n"]).astype(float), np.broadcast_to(e, d["n"]).astype(float)
        x = np.where(on, x, 0.0)
        if cut is not None:                              # stopped early: pay for the part done
            done = np.clip((cut - s) / np.maximum(e - s, 1e-9), 0, 1)
            x, e = x * done, np.where(cut < e, np.maximum(cut, s + 1e-9), e)
        acts.append((name, s, e, x))

    a = {k: v[0] for k, v in c.items()}
    nre = a["bom-0-11"] * (0.7 + 0.3 * kdp / 7.0)        # 30% is staff paid by the year (rq-0-84), priced on 7 yr (bom-0-11)
    own = 1 - p["nre_p1"]
    small_0b = sum(a[k] for k in ("bom-0-2", "bom-0-3", "bom-0-5", "bom-0-6", "bom-0-13", "bom-0-14", "bom-0-15"))
    add("0A shared R&D", 0, ready, nre * p["nre_p1"] + a["bom-0-4"] + a["bom-0-16"])
    add("0A 0B-only R&D, to mid-term", r0, mtr, nre * own * p["nre_r1"], ~stop, kdp)
    add("0A 0B-only R&D, after mid-term", mtr, np.maximum(res, mtr + 1), nre * own * (1 - p["nre_r1"]) + small_0b, ~stop, kdp)
    add("scouts", 0, fly, a["bom-0-1"])
    add("scout launch", fly - 0.5, fly, 0.45 * a["bom-0-8"])
    add("second scout wave", t1, t1 + p["scout_again"], 0.4 * a["bom-0-1"] + 0.2 * a["bom-0-8"], bad1)
    add("pathfinder", mtr, pfb, a["bom-0-12"], ~stop, kdp)
    L = res1 - trip + p["window"]
    add("pathfinder launch", L - 0.5, L, 0.55 * a["bom-0-8"], ~short, kdp)
    add("second pathfinder", res1, res1 + p["pf_again"], 0.7 * a["bom-0-12"] + 0.55 * a["bom-0-8"], ~short & lost, kdp)
    add("0A operations, ground, office", 0, kdp, (a["bom-0-7"] + a["bom-0-9"] + a["bom-0-10"]) * kdp / 5.0)
    add("0B", kdp, kdp + p["ob"], sum(v[1] for v in c.values()), go)
    return dict(ready=ready, target=target, mtr=mtr, pathfinder=res, kdp=kdp, gate=gate, end0=end0, go=go, late=late, stop=stop,
                no_target=no_target, econ=econ, acts=acts)


def phase1(d, z, start, early="none", node_gate="kdp"):
    p, u, c = d["p"], d["u"], d["p1"]
    gate = z["gate"] if node_gate == "kdp" else z["ready"] + p["review"]
    if isinstance(start, str):
        S = {START0: z["end0"], KDP: z["gate"], TARGET: np.minimum(z["target"], z["gate"])}[start]
    else:
        S = np.broadcast_to(start, d["n"]).astype(float)          # a year, or one per draw
    late = S if early == "all" else np.maximum(S, gate)   # start of work that is not design or pilot
    A = []
    add = lambda name, s, e, x: A.append((name, s, e, x))
    # collector, blanket and pilot, with rework if the route to Earth changes after the start
    ce, be = S + p["collector"], S + p["blanket"]
    ps = np.maximum(ce, be)
    pe = ps + p["pilot"]
    xc, xp = c["collectors"] * p["d_collector"] * 0.4, c["collectors"] * p["d_collector"] * 0.6
    done = 0.4 * np.clip((p["t_route"] - S) / p["collector"], 0, 1) + 0.6 * np.clip((p["t_route"] - ps) / p["pilot"], 0, 1)
    hit = (u["route"] < p["p_route"]) * p["f_route"] * done
    x_route, t_route = hit * (xc + xp), hit * (p["collector"] + p["pilot"])
    add("collector design", S, ce, xc)
    add("blanket development", S, be, c["blankets"] * p["d_blanket"])
    add("collector pilot", ps, pe, xp)
    pilot = pe + t_route
    add("rework: route", pe, pilot + 1e-6, x_route)
    # node design, with rework if the gate changes it
    ns = S + 1
    ne = ns + p["node_design"]
    xn = c["node"] * p["d_node"]
    hit = (u["node"] < p["p_node"]) * p["f_node"] * np.clip((gate - ns) / p["node_design"], 0, 1)
    x_node = hit * xn
    add("node design", ns, ne, xn)
    go = np.maximum(ne, gate)
    nd = go + hit * p["node_design"]
    add("rework: node", go, nd + 1e-6, x_node)
    # teams held while they wait for the gate
    wait = np.maximum(gate - ne, 0) * p["hold"] * xn / p["node_design"]
    wait_c = np.maximum(gate - pilot, 0) * p["hold"] * xc / p["collector"]
    add("held teams", np.minimum(ne, gate), np.maximum(gate, ne + 1e-6), wait)
    add("held teams", np.minimum(pilot, gate), np.maximum(gate, pilot + 1e-6), wait_c)
    node = nd + p["node_build"]
    rs, cs = np.maximum(S + 1, late), np.maximum(ce, late)
    rob, ctl = rs + p["robots"], cs + p["control"]
    ts = np.maximum(np.maximum(S + 2, late), z["ready"])
    te = ts + p["tugs"]
    fleet = np.maximum(te, gate) + p["tug_fleet"]
    de = late + p["driver_design"]
    di = np.maximum(de, gate)
    drv = di + p["driver_install"]
    add("robot development", rs, rob, c["robots"] * p["d_robots"])
    add("control system", cs, ctl, c["control"] * p["d_control"])
    add("tug development", ts, te, c["tugs"] * p["d_tugs"])
    lunar = c["drivers"] + c["plant"] + c["catcher"]
    add("lunar design", late, de, lunar * p["d_lunar"])
    # hardware: only after the gate
    add("node build", nd, node, c["node"] * (1 - p["d_node"] - p["node_ops"]))
    add("tug fleet", fleet - p["tug_fleet"], fleet, c["tugs"] * (1 - p["d_tugs"]))
    add("lunar build", di, drv + 4, lunar * (1 - p["d_lunar"]))
    bat = np.maximum.reduce([node, rob, ctl, pilot]) + p["batch"]
    first = np.maximum(bat, fleet) + p["first100"]
    full = np.maximum(first, np.maximum(node, drv) + 1) + p["to1000"]
    rest = c["collectors"] * (1 - p["d_collector"]) + c["blankets"] * (1 - p["d_blanket"])
    kit = c["robots"] * (1 - p["d_robots"]) + c["control"] * (1 - p["d_control"])
    add("first 100 collectors", bat - p["batch"], first, 0.1 * rest + 0.5 * kit)
    add("900 more collectors", first, full, 0.9 * rest + 0.5 * kit)
    add("node use", node, full, c["node"] * p["node_ops"])
    add("programme core", np.zeros(d["n"]), full, p["core"] * full)
    return dict(start=S, node=node, first=first, end=full, rework=x_route + x_node, wait=wait + wait_c, acts=A, gate=gate)


def spend_by(t, acts):
    """Money spent up to time t (scalar or one per draw)."""
    return sum(x * np.clip((t - s) / np.maximum(e - s, 1e-9), 0, 1) for _, s, e, x in acts)


def yearly(acts, years=YEARS):
    cum = np.stack([spend_by(float(t), acts) for t in range(years + 1)])
    return np.diff(cum, axis=0)                           # [year, draw]


def run(d, start, early="none", small=False, node_gate="kdp"):
    z = phase0(d, small)
    o = phase1(d, z, start, early, node_gate)
    y0, y1 = yearly(z["acts"]), yearly(o["acts"])
    return dict(z=z, o=o, y0=y0, y1=y1, y=y0 + y1)


def pv(y, r):
    return (y * (1 + r) ** -(np.arange(len(y)) + 0.5)[:, None]).sum(0)


def capped_end(y, cap, end):
    """End of Phase 1 if no year may cost more than cap and the rest moves on. A lower bound: work is assumed divisible."""
    left = np.zeros(y.shape[1])
    out = np.array(end, float)
    for t in range(400):
        want = left + (y[t] if t < len(y) else 0)
        paid = np.minimum(want, cap)
        left = want - paid
        out = np.where(paid > 1e-9, np.maximum(out, t + paid / cap), out)
        if t >= len(y) and not left.any():
            break
    return out


def q(x, dp=1):
    return [round(float(v), dp) for v in np.percentile(x, [10, 50, 90])]


def measures(r, d):
    z, o, y = r["z"], r["o"], r["y"]
    work = [a for a in o["acts"] if a[0] != "programme core"]
    risk = spend_by(o["gate"], work)
    n, gi = d["n"], np.arange(YEARS)[:, None]
    before = gi < np.ceil(o["gate"])[None, :]
    mid = gi < 20
    return dict(start=o["start"], kdp=z["kdp"], end0=z["end0"], node=o["node"], first=o["first"], end=o["end"],
                total=y.sum(0), pv2=pv(y, 0.02), pv7=pv(y, 0.07), peak=y.max(0), peak_year=y.argmax(0) + 0.5,
                peak_before_gate=np.where(before, y, 0).max(0), mean_y4_10=y[4:10].mean(0), mean_y10_15=y[10:15].mean(0),
                peak_20=np.where(mid, y, 0).max(0),
                phase0=r["y0"].sum(0), p1_at_risk=risk, rework=o["rework"], held=o["wait"], go=z["go"].astype(float))


def years_worth(a, b, r=0.02):
    """Yearly value ($B) an earlier end must have to pay for the money that a spends earlier or more than b."""
    ann = lambda e: (1 + r) ** -e / np.log(1 + r) if r else -e
    return float((pv(a["y"], r) - pv(b["y"], r)).mean() / (ann(a["o"]["end"]) - ann(b["o"]["end"])).mean())


def table(d, small=(False, True), options=OPTIONS, **kw):
    M = {}
    for s in small:
        for k, v in options.items():
            M[k + (" + small 0A" if s else "")] = measures(run(d, small=s, **v, **kw), d)
    return M
