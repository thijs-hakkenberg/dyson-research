"""Runs the node launch evidence study (A-036, about a minute); writes publications/data/node-launch-evidence/results.json."""
import json
import time
from pathlib import Path

import numpy as np

import development_shares as D
import node_evidence_model as N
import phase1_start_model as P

OUT = Path(__file__).parent.parent / "data" / "node-launch-evidence" / "results.json"
n_main = 20_000
PLAN = dict(start=8.0, dev="kdp", **N.W)                # design and pilot from year 8, all else after KDP-0B
O = N.OPTIONS
Wn, H, H2, E1, E2, E3, F, S, T = N.NAMES
VALUES = (1, 2, 4, 8, 15)                                # $B a year sooner


def line(r, base, d):
    m, b = N.measures(r), N.measures(base)
    dy = b["end"] - m["end"]
    dc = m["total"] - b["total"] + m["scar"]
    go = r["z"]["go"]
    return dict(end=P.q(m["end"]), node=P.q(m["node"]), first_100=P.q(m["first"]), years_saved=P.q(dy, 2), mean_years_saved=round(float(dy.mean()), 2),
                share_later_than_base=round(float((dy < -0.1).mean()), 3), years_saved_if_0B_goes=round(float(dy[go].mean()), 2),
                years_saved_if_not=round(float(dy[~go].mean()), 2),
                spend_y4_10=P.q(m["y4_10"]), spend_y10_15=P.q(m["y10_15"]), peak=P.q(m["peak"]), at_risk=P.q(m["at_risk"]), mean_at_risk=round(float(m["at_risk"].mean()), 1),
                node_at_risk=P.q(m["node_at_risk"]), mean_extra_cost=round(float(dc.mean()), 2),
                extra_cost_per_year_saved=round(float(dc.mean() / dy.mean()), 2) if dy.mean() > 0.2 else None,
                mean_loss_if_0B_cancelled=round(float(m["scar"][~go].mean()), 2),
                loss_if_design_wrong=P.q(r["o"]["wrong_cost"][r["o"]["wrong_cost"] > 0]) if (r["o"]["wrong_cost"] > 0).any() else None,
                value_a_year_needs={f"{int(100 * i)}%": round(P.years_worth(r, base, i), 1) for i in (0.0, 0.02, 0.07)} if dy.mean() > 0.2 else None,
                turning_chance={f"{v}B": round(N.turning_chance(m, b, v), 2) for v in VALUES})


def brief(d, keys=(Wn, H, H2, E1, E2), start=4.0, dev="free", **kw):
    z = N.phase0(d, kw.pop("small_0a", False), kw.pop("sunset", 15.0), kw.pop("evidence", "model"))
    b = N.run(d, z=z, start=start, dev=dev, **O[Wn], **kw)
    r = dict(KDP_0B=P.q(z["kdp"]), evidence=P.q(b["o"]["evidence"]), go=round(float(z["go"].mean()), 3), end_W=P.q(b["o"]["end"]))
    mb = N.measures(b)
    for k in keys[1:]:
        m = N.measures(N.run(d, z=z, start=start, dev=dev, **O[k], **kw))
        dy = mb["end"] - m["end"]
        r[k] = dict(end=P.q(m["end"])[1], mean_years_saved=round(float(dy.mean()), 2), share_later=round(float((dy < -0.1).mean()), 3),
                    mean_extra_cost=round(float((m["total"] - mb["total"] + m["scar"]).mean()), 2),
                    extra_at_risk=round(float((m["at_risk"] - mb["at_risk"]).mean()), 1), turning_chance_at_4B=round(N.turning_chance(m, mb, 4), 2))
    return r


def main():
    t0 = time.time()
    d = N.draw(n_main)
    z = N.phase0(d)
    res = dict(units="programme years; billions of constant dollars; lists are P10, P50, P90", draws=n_main,
               inputs={k: dict(range=v[:3], source=v[3]) for k, v in {**N.SHARES, **N.NEW}.items()}, panel_years_to_TRL6=N.PANEL,
               development_shares=D.table())
    R = {k: N.run(d, 4.0, "free", z=z, **o) for k, o in O.items()}
    plan = N.run(d, z=z, **PLAN)
    res["gate"] = dict(kdp=P.q(z["kdp"]), evidence_reviewed=P.q(z["ready"] + d["p"]["review"]), wait_for_gate_after_evidence=P.q(z["gate"] - z["ready"] - d["p"]["review"]), go=round(float(z["go"].mean()), 3))
    res["plan"] = line(plan, plan, d)
    res["against_plan"] = {k: line(r, plan, d) for k, r in R.items()}
    res["against_W_same_start"] = {k: line(r, R[Wn], d) for k, r in R.items() if k != Wn}
    # what waiting buys
    e = R[E2]["o"]
    ch = (d["u"]["change"] < d["p"]["p_change"]) & z["go"]
    res["what_waiting_buys"] = dict(share_of_draws_where_the_gate_changes_the_node=round(float(ch.mean()), 3),
        rework_when_it_does=P.q((R[E2]["o"]["rework"] - R[Wn]["o"]["rework"])[ch]), mean_over_all_draws=round(float(((R[E2]["o"]["rework"] - R[Wn]["o"]["rework"]) * ch).mean()), 2),
        design_fault_mean_over_all_draws=round(float(e["wrong_cost"].mean()), 2), node_after_gate_share=round(float((e["node"] > z["kdp"]).mean()), 3))
    # start year and what else may start
    res["grid_mean_years_saved_against_plan"] = {f"start {s:g}, other development {v}": {k: round(float((plan["o"]["end"] - N.phase1(d, z, s, v, **O[k])["end"]).mean()), 2)
        for k in (Wn, H, H2, E1, E2)} for s in (4.0, 6.0, 8.0) for v in ("free", "evidence", "kdp")}
    # lunar work kept back
    res["lunar_work"] = {}
    for name, kw in (("lunar design from year 4", {}), ("lunar design on evidence", dict(dev_lunar="evidence")), ("lunar design after KDP-0B", dict(dev_lunar="kdp")),
                     ("first 1,000 collectors need no lunar supply, design after KDP-0B", dict(dev_lunar="kdp", need_lunar=False))):
        a, b = N.run(d, z=z, **O[Wn], **kw), N.run(d, z=z, **O[E2], **kw)
        res["lunar_work"][name] = dict(W=line(a, plan, d), E2=line(b, plan, d), E2_against_W=line(b, a, d))
    # the earlier options (design and pilot early, all else after KDP-0B) with sourced shares
    res["earlier_options_with_sourced_shares"] = {f"year {s:g}, {v}": line(N.run(d, s, dv, z=z, **N.W), plan, d)
        for s in (4.0, 8.0) for dv, v in (("kdp", "design and pilot"), ("free", "all development"))}
    # candidate: node and tugs on evidence, no lunar work before KDP-0B, first 1,000 collectors supplied from Earth
    free = dict(dev_lunar="kdp", need_lunar=False)
    plan_free = N.run(d, z=z, start=8.0, dev="kdp", need_lunar=False, **N.W)
    res["candidate"] = {f"start {s:g}": {k: line(N.run(d, s, "free", z=z, **O[k], **free), plan_free, d) for k in (Wn, H2, E2, S)} for s in (4.0, 6.0, 8.0)}
    res["candidate"]["plan, first 1,000 from Earth"] = line(plan_free, plan_free, d)
    x = N.draw(6000)
    res["candidate_attacks"] = {"base": brief(x, (Wn, H2, E2, S), **free), "evidence dates from the TRL panel": brief(x, (Wn, H2, E2, S), evidence="panel", **free),
        "KDP-0B as early as it can be": brief(N.draw(6000, p_target=0, p_pf=0, p_licence=0, p_ep=0, pf_build=3, pf_cruise=1, window=0), (Wn, H2, E2, S), **free)}
    c4 = {"plan": plan_free, "W": N.run(d, 4.0, "free", z=z, **O[Wn], **free), "E2": N.run(d, 4.0, "free", z=z, **O[E2], **free)}
    q = slice(0, 4000)
    res["end_with_yearly_cap"] = {f"{c}B": {k: P.q(P.capped_end(r["y"][:, q], c, r["o"]["end"][q])) for k, r in c4.items()} for c in (3, 5, 10, 15, 20)}
    # one part of the evidence a year later
    res["one_year_later_moves_end_E2"] = {}
    for k in ("rd1", "robot_demo", "ep_wear", "node_design", "node_build", "robots", "control", "tugs", "tug_fleet", "first100", "to1000", "pf_cruise"):
        y = {**d, "p": {**d["p"], k: d["p"][k] + 1}}
        res["one_year_later_moves_end_E2"][k] = round(float((N.phase1(y, N.phase0(y), 4.0, "free", **O[E2], **free)["end"] - c4["E2"]["o"]["end"]).mean()), 2)
    # attempts to break it
    n = 6000
    longer = lambda x: {**x, "p": {**x["p"], "node_design": x["p"]["node_design"] * 1.5, "node_build": x["p"]["node_build"] * 1.5}}
    old = N.draw(n, sourced=False)
    e = N.draw(n)
    always = {**e, "p": {**e["p"], "p_change": np.ones(n), "f_change": np.full(n, 0.6), "p_econ": np.ones(n)}}
    best = N.draw(n, p_target=0, p_pf=0, p_licence=0, p_ep=0, pf_build=3, pf_cruise=1, window=0)
    res["break"] = {
        "base": brief(e), "old assumed shares": brief(old),
        "evidence dates from the TRL panel": brief(e, evidence="panel"),
        "node takes half as long again": brief(longer(e)),
        "0B worth it whenever it passes, gate then always redoes 60% of the node": brief(always),
        "design fault in every early node, 40% redone": brief(N.draw(n, p_wrong=1, f_wrong=0.4)),
        "design fault in every early node, all redone": brief(N.draw(n, p_wrong=1, f_wrong=1)),
        "KDP-0B as early as it can be": brief(best),
        "first 100 collectors take half the time": brief({**e, "p": {**e["p"], "first100": e["p"]["first100"] / 2}}),
        "robots and control take a year more": brief({**e, "p": {**e["p"], "robots": e["p"]["robots"] + 1, "control": e["p"]["control"] + 1}}),
        "start in year 8, robots and control early": brief(e, start=8.0), "start in year 8, robots and control after KDP-0B": brief(e, start=8.0, dev="kdp"),
        "smaller 0A": brief(e, small_0a=True),
    }
    res["fault_chance_sweep_E2_against_W"] = {}
    for q in (0, 0.25, 0.5, 0.75, 1):
        x = N.draw(n, p_wrong=q)
        b = brief(x, (Wn, E2))[E2]
        res["fault_chance_sweep_E2_against_W"][str(q)] = b
    x = N.draw(n)
    a, b = N.run(x, **O[F]), N.run(x, **O[E2])
    res["build_ahead_of_evidence"] = dict(share_built_ahead=round(float((x["p"]["immature"] * 0 + (a["o"]["overrun"] > 0)).mean()), 3), mean_overrun=round(float(a["o"]["overrun"].mean()), 2),
        mean_years_against_E2=round(float((b["o"]["end"] - a["o"]["end"]).mean()), 2))
    # the automatic stop
    res["month_180"] = {k: N.month_180(d, s) for k, s in (("full 0A", False), ("small 0A", True))}
    res["month_180_by_path"] = {k: N.by_path(d, s) for k, s in (("full 0A", False), ("small 0A", True))}
    res["stop_and_phase_1"] = {}
    for s in (15.0, 18.0, 20.0, 22.0):
        z2 = N.phase0(d, sunset=s)
        res["stop_and_phase_1"][f"month {int(12 * s)}"] = dict(go=round(float(z2["go"].mean()), 3), **{k: P.q(N.phase1(d, z2, 4.0, "free", **O[k])["end"]) for k in (Wn, E2)},
            mean_delay_against_180={k: round(float((N.phase1(d, z2, 4.0, "free", **O[k])["end"] - R[k]["o"]["end"]).mean()), 2) for k in (Wn, E2)})
        b2 = N.phase1(d, z2, 4.0, "free", **O[E2], **free)["end"]
        res["stop_and_phase_1"][f"month {int(12 * s)}"]["mean_delay_against_180"]["E2, first 1,000 from Earth"] = round(float((b2 - c4["E2"]["o"]["end"]).mean()), 2)
    raw = N.phase0(d, sunset=99.0)
    p = d["p"]
    last_launch = raw["pathfinder"] - p["pf_cruise"] - p["pf_work"]
    ok = raw["go"]
    tg = raw["kdp"] - raw["target"]
    res["stop_rules"] = {
        "decide by month 180": round(float((raw["kdp"] <= 15)[ok].mean()), 3),
        "last pathfinder launched by month 180": round(float((last_launch <= 15)[ok].mean()), 3),
        "years from target gate to KDP-0B, passing cases": P.q(tg[ok]),
        **{f"{y} years after the target gate": round(float((tg <= y)[ok].mean()), 3) for y in (5, 6, 8, 10, 12)}}
    res["stable"] = {"other seed": brief(N.draw(n_main, 11)), "40,000 draws": brief(N.draw(2 * n_main, 2))}
    OUT.write_text(json.dumps(res, indent=1) + "\n")
    print(OUT, round(time.time() - t0), "s")
    return res


if __name__ == "__main__":
    main()
