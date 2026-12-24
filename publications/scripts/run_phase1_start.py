"""Runs the study of the Phase 1 start date (A-012, under a minute); writes publications/data/phase1-start-schedule/."""
import json
import sys
from pathlib import Path

import numpy as np
from scipy.stats import spearmanr

import phase1_start_model as P

OUT = Path(__file__).parent.parent / "data" / "phase1-start-schedule"
A, C, M1, M2, D1, D2, B1, B2 = P.OPTIONS
O = P.OPTIONS
N = 20_000


def digest(M):
    r = {}
    for k, m in M.items():
        r[k] = {a: P.q(v, 2) for a, v in m.items() if a != "go"}
        r[k]["mean_total"] = round(float(m["total"].mean()), 1)
        r[k]["share_0B_goes_ahead"] = round(float(m["go"].mean()), 3)
    return r


def paired(M, a, b):
    x, y = M[a], M[b]
    f = lambda k: P.q(x[k] - y[k], 2)
    return dict(years_saved=P.q(y["end"] - x["end"], 2), share_earlier=round(float((x["end"] < y["end"] - 0.1).mean()), 3),
                share_saving_under_1yr=round(float((y["end"] - x["end"] < 1).mean()), 3),
                extra_per_year_y4_10=f("mean_y4_10"), extra_peak_before_gate=f("peak_before_gate"), extra_peak=f("peak"),
                extra_total=f("total"), mean_extra_total=round(float((x["total"] - y["total"]).mean()), 2),
                extra_pv2=f("pv2"), extra_pv7=f("pv7"), p1_at_risk=P.q(x["p1_at_risk"], 2))


def curve(d, early, small=False, gate="kdp"):
    base = P.measures(P.run(d, O[C]["start"], small=small), d)
    out = []
    for s in range(0, 17):
        m = P.measures(P.run(d, float(s), early, small, gate), d)
        out.append(dict(start=s, end=P.q(m["end"], 2), mean_end=round(float(m["end"].mean()), 2),
                        years_saved_against_C=round(float((base["end"] - m["end"]).mean()), 2),
                        p1_at_risk=P.q(m["p1_at_risk"], 1), peak_before_gate=P.q(m["peak_before_gate"], 1),
                        spend_y4_10=P.q(m["mean_y4_10"], 1), held_and_rework_mean=round(float((m["held"] + m["rework"]).mean()), 2),
                        extra_pv2_mean=round(float((m["pv2"] - base["pv2"]).mean()), 1)))
    return out


def one_year_slip(d, opt, small=False):
    """Mean move of the end of Phase 1 when one activity takes a year longer."""
    base = P.run(d, small=small, **opt)["o"]["end"]
    out = {}
    for k in P.SLIPS + ("scout_flight", "window", "pf_cruise", "pf_work", "ep_wear", "review", "to1000"):
        e = {**d, "p": {**d["p"], k: d["p"][k] + 1}}
        out[k] = round(float((P.run(e, small=small, **opt)["o"]["end"] - base).mean()), 2)
    return dict(sorted(out.items(), key=lambda kv: -kv[1]))


def ranks(d, x, top=10):
    r = {k: float(spearmanr(v, x).statistic) for k, v in d["p"].items() if np.ptp(v) > 0}
    r |= {"chance: " + k: float(spearmanr(v, x).statistic) for k, v in d["u"].items()}
    r |= {"cost: " + k: float(spearmanr(v, x).statistic) for k, v in d["p1"].items()}
    return {k: round(v, 2) for k, v in sorted(r.items(), key=lambda kv: -abs(kv[1]))[:top]}


def brief(d, gate="kdp"):
    """Three figures per option against C, for the attempts to break the result."""
    base = P.measures(P.run(d, O[C]["start"]), d)
    r = dict(KDP_0B=P.q(base["kdp"]), share_KDP_at_sunset=round(float((base["kdp"] >= P.SUNSET).mean()), 3), end_C=P.q(base["end"]))
    for k in (A, M1, M2, D1, D2, B1, B2):
        m = P.measures(P.run(d, **O[k], node_gate=gate), d)
        r[k] = dict(end=P.q(m["end"]), years_saved=P.q(base["end"] - m["end"]), extra_y4_10=P.q(m["mean_y4_10"] - base["mean_y4_10"]),
                    p1_at_risk=P.q(m["p1_at_risk"]))
    return r


def cheap_collectors(n):
    """Collectors at the consensus text's $0.15-4.9M a unit instead of the BOM's $100M; development money unchanged."""
    d = P.draw(n)
    dev = d["p1"]["collectors"] * d["p"]["d_collector"]
    prod = np.exp(np.random.default_rng(9).normal(np.log(np.sqrt(0.15 * 4.9)), np.log(4.9 / 0.15) / 2.563, n))
    d["p1"]["collectors"] = dev + prod
    d["p"]["d_collector"] = dev / (dev + prod)
    return d


def main():
    d = P.draw(N)
    R = {(k, s): P.run(d, small=s, **v) for k, v in O.items() for s in (False, True)}
    M = {k + (" + small 0A" if s else ""): P.measures(r, d) for (k, s), r in R.items()}
    z = {s: P.phase0(d, s) for s in (False, True)}
    res = dict(units="programme years; billions of constant dollars; lists are P10, P50, P90", draws=N,
               inputs={k: dict(range=v[:3], source=v[3]) for k, v in P.INPUT.items()}, slips=P.SLIP_FIT, options=digest(M))
    res["phase0"] = {("small 0A" if s else "full 0A"): dict(
        **{k: P.q(v[k]) for k in ("mtr", "ready", "target", "pathfinder", "kdp", "end0")},
        **{"share_" + k: round(float(v[k].mean()), 3) for k in ("late", "no_target", "econ", "stop", "go")},
        spent_on_0A_when_0B_does_not_go=P.q(sum(a[3] for a in v["acts"])[~v["go"]])) for s, v in z.items()}
    kd = z[True]["kdp"] - z[False]["kdp"]
    res["small_0A_effect"] = dict(
        saving_when_stopped=P.q((M[C]["phase0"] - M[C + " + small 0A"]["phase0"])[z[True]["stop"]]),
        kdp_later_when_not_stopped=P.q(kd[~z[True]["stop"]], 2), end_C_earlier=P.q(M[C]["end"] - M[C + " + small 0A"]["end"], 2),
        end_B1_earlier=P.q(M[B1]["end"] - M[B1 + " + small 0A"]["end"], 2), end_B2_earlier=P.q(M[B2]["end"] - M[B2 + " + small 0A"]["end"], 2),
        wrongly_stopped=round(float((z[True]["stop"] & z[False]["go"]).mean()), 3))
    res["paired"] = {f"{a} against {b}{t}": paired(M, a + t, b + t) for t in ("", " + small 0A") for a, b in
                     ((B1, A), (B2, A), (B1, C), (B2, C), (D1, C), (D2, C), (M1, C), (M2, C), (C, A), (B1, M1), (B2, M2))}
    res["curve"] = {f"{e}, {'small' if s else 'full'} 0A, node after {g}": curve(d, e, s, g)
                    for e in ("safe", "all") for s, g in ((False, "kdp"), (True, "kdp"), (False, "ready"))}
    res["node_after_tug_and_mating_evidence"] = brief(d, "ready")
    r = P.run(d, 4.0, "safe", node_gate="ready")
    work = [a for a in r["o"]["acts"] if a[0] != "programme core"]
    res["node_after_tug_and_mating_evidence"]["B1_all_phase1_money_spent_before_KDP_0B"] = P.q(P.spend_by(r["z"]["gate"], work))
    # smaller 0A with a start that depends on what the desk studies say
    rule = {}
    for name, s0 in (("year 4", 4.0), ("year 8", 8.0), ("year 4 if the desk studies stop 0B, else year 8", np.where(z[True]["stop"], 4.0, 8.0))):
        m = P.measures(P.run(d, s0, "safe", True), d)
        rule[name] = dict(end=P.q(m["end"]), mean_end=round(float(m["end"].mean()), 2), p1_at_risk=P.q(m["p1_at_risk"]), spend_y4_10=P.q(m["mean_y4_10"]),
                          mean_held_and_rework=round(float((m["held"] + m["rework"]).mean()), 2))
    res["small_0A_start_rule"] = rule
    # what a year must be worth
    res["value_a_year_must_have"] = {f"{a} against {b}": {f"{int(100 * r)}%": round(P.years_worth(R[a, False], R[b, False], r), 1) for r in (0.0, 0.02, 0.07)}
                                     for a, b in ((B1, A), (B2, A), (B1, C), (B2, C), (D1, C), (D2, C), (M1, C), (M2, C), (B2, M2))}
    gw = [1000 * 48.6e-3 * e for e in (0.06, 0.10)]
    res["value_of_power_from_1000_collectors"] = dict(GW=gw, usd_B_per_year_at_50_and_100_usd_per_MWh=[gw[0] * 8.766 * 0.05, gw[1] * 8.766 * 0.1])
    res["loss_if_programme_stops_at_gate"] = {k: {f"{int(100 * f)}% chance": round(float(M[k]["p1_at_risk"].mean() * f), 1) for f in (0.1, 0.25, 0.5)}
                                              for k in (M1, M2, D1, D2, B1, B2)}
    # money-limited end
    res["end_with_yearly_cap"] = {}
    sub = slice(0, 4000)
    for cap in (2, 5, 10, 15, 20):
        res["end_with_yearly_cap"][f"{cap}B"] = {k: P.q(P.capped_end(R[k, False]["y"][:, sub], cap, R[k, False]["o"]["end"][sub])) for k in O}
    res["one_year_slip_moves_end"] = {k: one_year_slip(d, O[k]) for k in (A, C, D2, B1, B2)}
    res["one_year_slip_moves_end"][B1 + " + small 0A"] = one_year_slip(d, O[B1], True)
    res["ranks"] = dict(end_B1=ranks(d, M[B1]["end"]), years_saved_B1_against_C=ranks(d, M[C]["end"] - M[B1]["end"]),
                        p1_at_risk_B1=ranks(d, M[B1]["p1_at_risk"]), extra_y4_10_B1=ranks(d, M[B1]["mean_y4_10"] - M[C]["mean_y4_10"]))
    # attempts to break it
    n = 6000
    dev = dict(d_collector=0.03, d_blanket=0.05, d_node=0.15)
    res["break"] = {
        "base": brief(P.draw(n)),
        "no schedule slips": brief(P.draw(n, slips=False)),
        "no cost growth": brief(P.draw(n, growth=None)),
        "development shares at the low end": brief(P.draw(n, **dev)),
        "development shares at the high end": brief(P.draw(n, d_collector=0.08, d_blanket=0.12, d_node=0.30)),
        "no slips, every first try succeeds, shortest pathfinder path": brief(P.draw(n, slips=False, p_target=0, p_pf=0, p_licence=0, p_ep=0, pf_build=3, pf_cruise=1, window=0)),
        "node redesigned at the gate, 60% of it": brief(P.draw(n, p_node=1, f_node=0.6)),
        "route changes in year 8, 70% of collector work redone": brief(P.draw(n, p_route=1, t_route=8, f_route=0.7)),
        "0B always passes demand and economics": brief(P.draw(n, p_econ=1)),
    }
    e = cheap_collectors(n)
    r = {k: P.run(e, **O[k]) for k in (C, M1, B1)}
    res["collectors_at_consensus_price"] = {k: dict(peak=P.q(P.measures(v, e)["peak"]), mean_total=round(float(v["y"].sum(0).mean()), 1),
        value_a_year_must_have={f"{int(100 * i)}%": round(P.years_worth(v, r[C], i), 1) for i in (0.0, 0.02, 0.07)} if k != C else None) for k, v in r.items()}
    res["mean_rework_and_held_B1"] = [round(float(M[B1][k].mean()), 2) for k in ("rework", "held")]
    best = P.draw(n, slips=False, p_target=0, p_pf=0, p_licence=0, p_ep=0, pf_build=3, pf_cruise=1, window=0)
    res["curve_if_KDP_0B_comes_early"] = curve(best, "safe")
    res["small_0A_under_other_assumptions"] = {}
    for name, fix in (("base", {}), ("0B worth it 10%", dict(p_econ=0.1)), ("0B worth it 50%", dict(p_econ=0.5)), ("0B always worth it", dict(p_econ=1)),
                      ("desk studies catch 30%", dict(desk_catch=0.3)), ("desk studies catch 90%", dict(desk_catch=0.9))):
        e = P.draw(n, **fix)
        a, b = P.measures(P.run(e, 8.0, "safe"), e), P.measures(P.run(e, 8.0, "safe", True), e)
        res["small_0A_under_other_assumptions"][name] = dict(
            mean_saving=round(float((a["total"] - b["total"]).mean()), 1), mean_years_earlier=round(float((a["end"] - b["end"]).mean()), 2),
            share_0B_goes=[round(float(x["go"].mean()), 3) for x in (a, b)])
    res["stable"] = {"20,000 draws, other seed": brief(P.draw(N, seed=11)), "40,000 draws": brief(P.draw(2 * N, seed=2))}
    prof = {k + (" + small 0A" if s else ""): R[k, s]["y"].mean(1)[:50].round(2).tolist() for k in O for s in (False, True)}
    res["mean_spend_per_year"] = prof
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "results.json").write_text(json.dumps(res, indent=1) + "\n")
    plot(res)
    return res


def plot(res):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    f, ax = plt.subplots(1, 2, figsize=(12, 4.4))
    for (k, c) in ((A, "#7a7a7a"), (C, "#2f6fb0"), (D2, "#2a9d6f"), (B1, "#d98a1f"), (B2, "#b8403a")):
        ax[0].plot(np.arange(50) + 0.5, res["mean_spend_per_year"][k], label=k, color=c, lw=1.8)
    ax[0].set(xlabel="programme year", ylabel="mean spend, $B a year", title="Spend per year, full 0A")
    ax[0].legend(fontsize=8, frameon=False)
    for e, c, l in (("safe", "#d98a1f", "design and pilot early"), ("all", "#b8403a", "all development early")):
        r = res["curve"][f"{e}, full 0A, node after kdp"]
        x, y = [v["p1_at_risk"][1] for v in r], [v["years_saved_against_C"] for v in r]
        ax[1].plot(x, y, "o-", color=c, ms=4, label=l)
        for v in r[::2]:
            ax[1].annotate(str(v["start"]), (v["p1_at_risk"][1], v["years_saved_against_C"]), fontsize=8, xytext=(4, -10), textcoords="offset points")
    ax[1].set(xlabel="Phase 1 money spent before KDP-0B, median $B", ylabel="years saved against a start at KDP-0B, mean",
              title="What each start year buys (labels: start year)")
    ax[1].legend(fontsize=8, frameon=False, loc="lower right")
    for a in ax:
        a.spines[["top", "right"]].set_visible(False)
        a.grid(alpha=0.25)
    f.tight_layout()
    f.savefig(OUT / "trade.png", dpi=130)


if __name__ == "__main__":
    r = main()
    print(json.dumps(r["options"], indent=1) if "-v" in sys.argv else OUT / "results.json")
