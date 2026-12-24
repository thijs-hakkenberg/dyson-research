"""Does the assembly node have to wait for KDP-0B? (A-036; rq-1-52, rq-0-63)

Extends phase1_start_model.py (same draws, same Phase 0). Node build, node launch, tug fleet and lunar equipment each
have their own release: "kdp" (the KDP-0B decision), "evidence" (tug propulsion and robotic mating at TRL 6, reviewed)
or "free". Development shares come from development_shares.py. Screening model; money is billions of constant dollars.
"""
from __future__ import annotations

import numpy as np

import phase1_start_model as P

# replaces the assumed shares of phase1_start_model.INPUT
SHARES = {
    "to_cdr": (0.30, 0.41, 0.57, "share of the cost before launch that is spent by critical design review, 11 NASA projects (GAO-20-405): least, median, most"),
    "node_ops": (0.17, 0.32, 0.44, "share after launch: NASA P90; space station without and with shuttle flights (GAO/NSIAD-98-147)"),
    "d_collector": (0.01, 0.03, 0.06, "6 military satellite programmes scaled to 1,000 units (GAO-06-391); cost relations with 3-10 pilot units give 0.02-0.045"),
    "d_blanket": (0.003, 0.01, 0.02, "same, 5,000 units; cost relations 0.003-0.021"),
    "d_robots": (0.10, 0.20, 0.36, "same, 50 units; cost relations 0.12-0.20"),
    "d_tugs": (0.17, 0.30, 0.53, "same, 20 units; cost relations 0.17-0.27"),
    "d_lunar": (0.30, 0.41, 0.57, "as to_cdr: few units"),
}
NEW = {
    "p_change": (0.20, 0.35, 0.60, "assumed: if 0B goes ahead, KDP-0B changes the node (D-04); same range as before"),
    "f_change": (0.10, 0.30, 0.60, "assumed: share of the node work that is then done again"),
    "f_scar": (0.0, 0.02, 0.05, "assumed: share of the node that only serves 0B metal, lost if 0B is cancelled"),
    "immature": (0.0, 0.26, 1.7, "extra cost and time of a build that starts before its technology is ready: unit cost growth 27% against under 1% (GAO-06-391); OSAM-1 grew from at most $753M to $2.05B (NASA OIG IG-24-002)"),
    "p_wrong": (0.05, 0.15, 0.30, "assumed: a node flown without KDP-0B's evidence has a design fault that this evidence would have shown"),
    "f_wrong": (0.10, 0.40, 1.00, "assumed: share of the node build then done again"),
    "small_cost": (0.20, 0.38, 0.50, "cost of a one-fifth node against the full one: linear, and cost relations (0.35-0.41); top assumed"),
}
# years from the start to TRL 6, panel range over three models (phase-0-readiness.json, yearsToTarget)
PANEL = {"T01": (6, 12), "T02": (4, 10), "T03": (3, 10), "T10": (4, 12), "T12": (3, 12), "T21": (4, 12), "T25": (4, 9), "T26": (1, 5)}
SMALL = 0.2

W = dict(build="kdp", launch="kdp", tugs="kdp", lunar="kdp")
OPTIONS = {
    "W node waits": W,
    "H built on evidence, launched after KDP-0B": dict(W, build="evidence"),
    "H2 node and tugs built on evidence, launched after KDP-0B": dict(W, build="evidence", tugs="evidence", tug_launch="kdp"),
    "E1 node on evidence, tugs wait": dict(W, build="evidence", launch="evidence"),
    "E2 node and tugs on evidence": dict(W, build="evidence", launch="evidence", tugs="evidence"),
    "E3 node, tugs and lunar on evidence": dict(build="evidence", launch="evidence", tugs="evidence", lunar="evidence"),
    "F node built at once, node and tugs fly on evidence": dict(W, build="free", launch="evidence", tugs="evidence"),
    "S small node and tugs on evidence, full node after KDP-0B": dict(W, tugs="evidence", small=True),
    "T only the tug fleet on evidence": dict(W, tugs="evidence"),
}
NAMES = list(OPTIONS)


def draw(n=20_000, seed=1, sourced=True, **fixed):
    old = {k: v for k, v in fixed.items() if k in P.INPUT and k not in SHARES}
    d = P.draw(n, seed, **{k: v for k, v in old.items()})
    rng = np.random.default_rng(seed + 5000)
    p = d["p"]
    for k, v in {**SHARES, **NEW}.items():
        x = P._tri(rng.random(n), *v[:3])
        if k in NEW or sourced:
            p[k] = x
    if sourced:
        p["d_node"] = p["to_cdr"] * (1 - p["node_ops"])
    for k in ("change", "wrong"):
        d["u"][k] = rng.random(n)
    d["panel"] = np.max([rng.uniform(*v, n) for v in PANEL.values()], axis=0)
    for k, v in fixed.items():
        if k in old:
            continue
        if k not in {**SHARES, **NEW, "d_node": 0}:
            raise KeyError(k)
        p[k] = np.full(n, float(v))
    return d


def phase0(d, small=False, sunset=P.SUNSET, evidence="model"):
    keep = P.SUNSET
    P.SUNSET = sunset
    try:
        z = P.phase0(d, small)
    finally:
        P.SUNSET = keep
    if evidence == "panel":
        z["ready"] = np.maximum(z["ready"], d["panel"])
        z["gate"] = np.maximum(z["kdp"], z["ready"] + d["p"]["review"])
    return z


def phase1(d, z, start=4.0, dev="free", build="kdp", launch="kdp", tugs="kdp", lunar="kdp", small=False, old_rework=False,
           tug_launch=None, dev_lunar=None, need_lunar=True):
    """dev: release of robots, control and tug development (and lunar, unless dev_lunar says otherwise). tug_launch: a later
    release for the flight of a fleet already built. need_lunar=False: the first 1,000 collectors are made on Earth.
    old_rework reproduces phase1_start_model."""
    p, u, c, n = d["p"], d["u"], d["p1"], d["n"]
    gate = z["gate"]
    S = np.broadcast_to(start, n).astype(float)
    T = dict(kdp=gate, evidence=z["ready"] + p["review"], free=S)
    late = np.maximum(S, T[dev])
    A = []
    add = lambda name, s, e, x: A.append((name, s, np.maximum(e, s + 1e-6), x))
    # collector, blanket, pilot: as before
    ce, be = S + p["collector"], S + p["blanket"]
    ps = np.maximum(ce, be)
    pe = ps + p["pilot"]
    xc, xp = c["collectors"] * p["d_collector"] * 0.4, c["collectors"] * p["d_collector"] * 0.6
    done = 0.4 * np.clip((p["t_route"] - S) / p["collector"], 0, 1) + 0.6 * np.clip((p["t_route"] - ps) / p["pilot"], 0, 1)
    hit = (u["route"] < p["p_route"]) * p["f_route"] * done
    x_route = hit * (xc + xp)
    pilot = pe + hit * (p["collector"] + p["pilot"])
    add("collector design", S, ce, xc)
    add("blanket development", S, be, c["blankets"] * p["d_blanket"])
    add("collector pilot", ps, pe, xp)
    add("rework: route", pe, pilot, x_route)
    # node
    ns = S + 1
    ne = ns + p["node_design"]
    xn, xb = c["node"] * p["d_node"], c["node"] * (1 - p["d_node"] - p["node_ops"])
    add("node design", ns, ne, xn)
    b0 = np.maximum(ne, T[build])
    fd = np.clip((gate - ns) / p["node_design"], 0, 1)
    early = build != "kdp"
    if old_rework:
        change = (u["node"] < p["p_node"]) * p["f_node"]
    else:                                                # the gate can only move the node if 0B goes ahead
        change = (u["change"] < p["p_change"]) * p["f_change"] * z["go"]
    ahead = np.clip((T["evidence"] - b0) / p["node_build"], 0, 1)
    extra = p["immature"] * ahead                        # build ahead of the evidence costs and takes more
    tb = p["node_build"] * (1 + extra)
    wrong = (u["wrong"] < p["p_wrong"]) * p["f_wrong"] * (early and not old_rework)
    if not early:
        b0 = b0 + change * fd * p["node_design"]
        node = b0 + tb
        t_fix, x_fix = np.zeros(n), change * fd * xn
        add("rework: node", b0 - change * fd * p["node_design"], b0, x_fix)
    else:
        fb = np.clip((gate - b0) / tb, 0, 1)
        node = b0 + tb
        x_fix = change * (fd * xn + fb * xb) + wrong * xb
        t_change, t_wrong = change * (fd * p["node_design"] + fb * tb), wrong * tb
        t_fix = t_change + t_wrong
    add("node build", b0, b0 + tb, xb * (1 + extra))
    up = np.maximum(node, T[launch])
    if early:                                            # found before launch: repair first; after launch: a second module
        t0 = np.maximum(gate, node)
        late_up = up >= gate - 1e-9
        repaired = np.maximum(up, t0 + t_fix)
        up, fix_from = np.where(late_up, repaired, up), np.where(late_up, 0.0, t0 + t_fix)
        add("rework: node", t0, t0 + t_fix, x_fix)
    else:
        fix_from = np.zeros(n)
    store = np.maximum(up - node - t_fix * (up >= gate), 0) * p["hold"] * xb / p["node_build"] if early else np.zeros(n)
    add("node in store", node, up, store)
    scar = c["node"] * p["f_scar"] * ~z["go"] if early and not old_rework else np.zeros(n)
    # teams held while they wait
    rel = T[build]
    wait = np.maximum(rel - ne, 0) * p["hold"] * xn / p["node_design"]
    hold_c = np.minimum(T[launch], T["evidence"]) if small else T[launch]
    wait_c = np.maximum(hold_c - pilot, 0) * p["hold"] * xc / p["collector"]
    add("held teams", np.minimum(ne, rel), np.maximum(rel, ne), wait)
    add("held teams", np.minimum(pilot, hold_c), np.maximum(hold_c, pilot), wait_c)
    # robots, control, tugs, lunar
    rs, cs = np.maximum(S + 1, late), np.maximum(ce, late)
    rob, ctl = rs + p["robots"], cs + p["control"]
    ts = np.maximum(np.maximum(S + 2, late), z["ready"])
    te = ts + p["tugs"]
    built = np.maximum(te, T[tugs]) + p["tug_fleet"]
    fleet = np.maximum(built, T[tug_launch]) if tug_launch else built
    dl = np.maximum(S, T[dev_lunar]) if dev_lunar else late
    de = dl + p["driver_design"]
    di = np.maximum(de, T[lunar])
    drv = di + p["driver_install"]
    add("robot development", rs, rob, c["robots"] * p["d_robots"])
    add("control system", cs, ctl, c["control"] * p["d_control"])
    add("tug development", ts, te, c["tugs"] * p["d_tugs"])
    moon = c["drivers"] + c["plant"] + c["catcher"]
    add("lunar design", dl, de, moon * p["d_lunar"])
    add("tug fleet", built - p["tug_fleet"], built, c["tugs"] * (1 - p["d_tugs"]))
    add("lunar build", di, drv + 4, moon * (1 - p["d_lunar"]))
    other = np.maximum.reduce([rob, ctl, pilot])
    x_small = np.zeros(n)
    if small:                                            # a one-fifth node makes the first collectors, slower
        s0 = np.maximum(ne, T["evidence"])
        sn = s0 + p["node_build"]
        x_small = p["small_cost"] * (xn + xb)
        add("small node", s0, sn, x_small)
        bat = np.maximum(sn, other) + p["batch"]
        a = np.maximum(bat, fleet)
        slow = np.minimum(1, SMALL * 900 / p["to1000"] / (100 / p["first100"]))
        alone = np.clip((up - a) * slow / p["first100"], 0, 1)      # share done before the full node arrives
        first = np.where(alone >= 1, a + p["first100"] / slow, np.maximum(a, up) + (1 - alone) * p["first100"])
        first = np.where(up <= a, a + p["first100"], first)
    else:
        bat = np.maximum(up, other) + p["batch"]
        first = np.maximum(bat, fleet) + p["first100"]
    full = np.maximum.reduce([first, up + 1, fix_from + 1 * (fix_from > 0)] + [drv + 1] * need_lunar) + p["to1000"]
    rest = c["collectors"] * (1 - p["d_collector"]) + c["blankets"] * (1 - p["d_blanket"])
    kit = c["robots"] * (1 - p["d_robots"]) + c["control"] * (1 - p["d_control"])
    add("first 100 collectors", bat - p["batch"], first, 0.1 * rest + 0.5 * kit)
    add("900 more collectors", first, full, 0.9 * rest + 0.5 * kit)
    add("node use", up, full, c["node"] * p["node_ops"])
    add("programme core", np.zeros(n), full, p["core"] * full)
    return dict(start=S, node=up, node_built=node, first=first, end=full, fleet=fleet, drv=drv, bat=bat, other=other, acts=A, gate=gate,
                evidence=T["evidence"], rework=x_route + x_fix, wait=wait + wait_c + store, overrun=xb * extra, scar=scar, small=x_small,
                wrong_cost=wrong * xb)


NODE = ("node design", "node build", "rework: node", "node in store", "small node", "node use")


def run(d, start=4.0, dev="free", small_0a=False, sunset=P.SUNSET, evidence="model", z=None, **o):
    z = z or phase0(d, small_0a, sunset, evidence)
    o = phase1(d, z, start, dev, **o)
    y0, y1 = P.yearly(z["acts"]), P.yearly(o["acts"])
    return dict(z=z, o=o, y0=y0, y1=y1, y=y0 + y1)


def measures(r):
    z, o, y = r["z"], r["o"], r["y"]
    work = [a for a in o["acts"] if a[0] != "programme core"]
    node = [a for a in work if a[0] in NODE]
    return dict(end=o["end"], first=o["first"], node=o["node"], gate=o["gate"], total=y.sum(0), pv2=P.pv(y, 0.02),
                y4_10=y[4:10].mean(0), y10_15=y[10:15].mean(0), peak=y.max(0), at_risk=P.spend_by(o["gate"], work),
                node_at_risk=P.spend_by(o["gate"], node), waste=o["rework"] + o["wait"] + o["overrun"] + o["small"], scar=o["scar"], go=z["go"])


def turning_chance(m, base, value):
    """Chance that all of Phase 1 stops at KDP-0B at which an option no longer beats the base, if a year sooner is worth value ($B)."""
    gain = value * (base["end"] - m["end"]).mean() - (m["total"] - base["total"]).mean() - m["scar"].mean()
    risk = (m["at_risk"] - base["at_risk"]).mean()
    return float(np.clip(gain / (gain + risk), 0, 1)) if gain > 0 else 0.0


def month_180(d, small_0a=False, limits=(12, 13, 14, 15, 16, 17, 18, 20, 22, 25, 99)):
    """What the automatic stop cuts off, and what a later stop would cost and give."""
    raw = phase0(d, small_0a, 99.0)
    base = phase0(d, small_0a, 15.0)
    paid = lambda z: sum(a[3] for a in z["acts"] if a[0] != "0B")
    could = raw["go"]                                    # would pass if there were time
    out = dict(kdp_without_stop=P.q(raw["kdp"]), P80=round(float(np.quantile(raw["kdp"], 0.8)), 1), P95=round(float(np.quantile(raw["kdp"], 0.95)), 1),
               kdp_when_0B_would_pass=P.q(raw["kdp"][could]), share_that_would_pass=round(float(could.mean()), 3), stop={})
    for s in limits:
        z = phase0(d, small_0a, float(s))
        out["stop"][str(s)] = dict(month=s * 12, share_cut_off=round(float(z["late"].mean()), 3), go=round(float(z["go"].mean()), 3),
                                   kept_of_those_that_would_pass=round(float(z["go"].sum() / could.sum()), 3),
                                   extra_0A_cost_mean=round(float((paid(z) - paid(base)).mean()), 2))
    return out


def by_path(d, small_0a=False):
    """KDP-0B without a stop, by what went wrong on the way."""
    raw = phase0(d, small_0a, 99.0)
    p, u = d["p"], d["u"]
    t2, pf = u["target"] < p["p_target"], u["pf"] < p["p_pf"]
    lic = u["licence"] < p["p_licence"]
    ok = ~raw["stop"] & ~raw["no_target"]
    r = {}
    for k, m in {"nothing fails": ok & ~t2 & ~pf & ~lic, "second scout wave only": ok & t2 & ~pf & ~lic,
                 "second pathfinder only": ok & ~t2 & pf & ~lic, "second licence request only": ok & ~t2 & ~pf & lic,
                 "two or three of these": ok & (t2 * 1 + pf + lic >= 2)}.items():
        x = raw["kdp"][m]
        r[k] = dict(share=round(float(m.mean()), 3), kdp=P.q(x), later_than_year_15=round(float((x > 15).mean()), 3))
    return r
