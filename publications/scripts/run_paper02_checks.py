"""Every number of Paper 02 version DS that comes from the channel or slot models. Takes about a minute.

Writes data/paper02-model-check/results.json and the recovery figure of the paper.

    python run_paper02_checks.py
"""
from __future__ import annotations

import csv
import json
from collections import defaultdict
from dataclasses import replace
from pathlib import Path

import numpy as np

import gilbert_elliott as ge
import tdma_sizing as ts
from packet_level_tdma import PacketLevelConfig, run_packet_level_simulation
from swarm_model import SwarmCoordinationConfig, SwarmCoordinationSimulator
from tdma_slot_sim import TDMAConfig, run_tdma_simulation

ROOT = Path(__file__).resolve().parent.parent
NS3 = ROOT / "data" / "ns3-tdma"
OUT = ROOT / "data" / "paper02-model-check" / "results.json"
FIGURE = ROOT / "drafts" / "02-swarm-coordination-scaling" / "figures" / "fig-cross-cycle-recovery-ds.pdf"
CYCLES = 5000
SETTINGS = {"loss-retx0": (0, False), "loss-retx1": (1, False), "loss-retx1-fresh": (1, True),
            "loss-retx2": (2, False), "loss-retx2-fresh": (2, True)}


def ns3_runs() -> dict:
    groups = defaultdict(list)
    for name in ("runs.csv", "runs-extra.csv"):
        with open(NS3 / name) as f:
            for r in csv.DictReader(f):
                groups[r["label"], int(r["nodes"]), float(r["rate_bps"]) / 1000, float(r.get("acq_ms") or 5)].append(r)
    mean = lambda rows, key: float(np.mean([float(r[key]) for r in rows]))  # noqa: E731
    return {k: dict(cycles=sum(int(r["cycles"]) for r in v), miss=mean(v, "miss_rate"),
                    delivery=mean(v, "delivery_final")) for k, v in groups.items()}


def against_ns3(ns3: dict) -> list[dict]:
    out = []
    for (label, nodes, rate, _), row in sorted(ns3.items()):
        if label not in SETTINGS:
            continue
        retries, fresh = SETTINGS[label]
        cfg = PacketLevelConfig(phy_rate_bps=rate * 1000, n_retransmissions=retries, step_per_retry=fresh)
        r = run_packet_level_simulation(cfg, CYCLES, seed=42)
        out.append(dict(setting=label, rate_kbps=rate, ns3_miss=round(row["miss"], 4),
                        python_miss=r["deadline_miss_rate"], ns3_delivery=round(row["delivery"], 4),
                        python_delivery=round(r["delivery_rate"], 4),
                        exact_delivery=round(ge.delivery(retries, fresh), 4)))
    return out


def sizing_against_ns3(ns3: dict) -> list[dict]:
    out = []
    for (label, nodes, rate, acq), row in sorted(ns3.items()):
        if label in ("slow-acquisition", "cluster", "tracking"):
            s = replace(ts.COLD, cluster=nodes, acq=acq)
            out.append(dict(setting=label, nodes=nodes, rate_kbps=rate, acq_ms=acq, ns3_miss=round(row["miss"], 4),
                            binomial_miss=round(s.miss_rate(rate), 4)))
    return out


def structures() -> dict:
    return {s.name: dict(gamma_24=s.gamma(24), gamma_30=s.gamma(30), gamma_35=s.gamma(35),
                         min_rate_no_retry=s.min_rate(False), min_rate_one_retry=s.min_rate(True),
                         margin_30_pct=s.margin(30) / 100, margin_35_pct=s.margin(35) / 100,
                         retry_slots_p99=s.retry_slots(), miss_35_one_retry=s.miss_rate(35))
            for s in [*ts.STRUCTURES, ts.GROUPED, replace(ts.COLD, name="conservative", guard=8, acq=10),
                      replace(ts.COLD, name="optimistic", guard=2, acq=3)]}


def sensitivity() -> dict:
    c = ts.COLD
    return dict(
        margin_ms={r: c.margin(r) for r in (24, 30, 35, 50)},
        max_guard_plus_acquisition_ms={r: dict(no_retry=c.max_fixed_time(r, False), one_retry=c.max_fixed_time(r, True))
                                       for r in (30, 33, 35, 40, 50)},
        min_rate_one_retry_by_p_BG={p: c.min_rate(True, p_BG=p) for p in (0.1, 0.2, 0.3, 0.5, 0.8)},
        min_rate_by_cluster={k: [replace(c, cluster=k).min_rate(x) for x in (False, True)] for k in (50, 100, 200, 500)},
        min_rate_one_retry_by_payload={p: replace(c, payload=p).min_rate(True) for p in (128, 256, 512)},
        turnaround_20ms=dict(gamma_35=replace(c, guard=22.7).gamma(35), margin_35_ms=replace(c, guard=22.7).margin(35),
                             min_rate_one_retry=replace(c, guard=22.7).min_rate(True)),
        min_rate_change_per_ms_of_acquisition=replace(c, acq=6).min_rate(False) - c.min_rate(False),
        old_rate_formula_returns_its_input={r: ts.heuristic_rate(r) for r in (30, 35, 50)},
        by_measured_gamma={g: {r: dict(margin_pct=(1e4 - 99 * 2048 / r / g - c.rest(r)) / 100,
                                       one_retry_fits=bool(1e4 - 115 * 2048 / r / g - c.rest(r) >= 0))
                               for r in (25, 30, 35, 40, 50)} for g in (0.5, 0.65, 0.7, 0.8, 0.9, 1.0)})


def slot_simulator() -> dict:
    """The older slot simulator (no code rate, no acquisition time), after the same repair."""
    out = {}
    for retries in (0, 1, 2):
        for coherence in (1, 99):
            r = run_tdma_simulation(TDMAConfig(n_retransmissions=retries, ge_coherence_slots=coherence), CYCLES)
            out[f"24 kbps, {retries} retries, coherence {coherence}"] = dict(
                miss=r["deadline_miss_rate"], delivery=round(r["delivery_rate"], 4))
    return out


def recovery(retries: int = 1) -> dict:
    exact = {p_B: {p: ge.recovery_mean_p95(retries, p_B=p_B, p_BG=p) for p in (0.1, 0.15, 0.2, 0.3, 0.4, 0.5, 0.6, 0.8)}
             for p_B in (0.7, 0.9, 0.95)}
    des = {}
    for p in (0.1, 0.2, 0.5):
        runs = [SwarmCoordinationSimulator(SwarmCoordinationConfig(
            node_count=1000, cluster_size=100, simulation_days=1, sync_sample_rate=1.0, max_events=600_000, seed=s,
            link_model="gilbert_elliott", max_retransmissions=retries, ge_p_bad_to_good=p)).run() for s in (42, 43, 44)]
        des[p] = dict(mean=float(np.mean([r.cross_cycle_recovery_mean for r in runs])),
                      p95=float(np.mean([r.cross_cycle_recovery_p95 for r in runs])),
                      cdf=np.mean([r.cross_cycle_recovery_rate_by_cycle for r in runs], axis=0).tolist(),
                      events=int(sum(r.cross_cycle_recovery_count for r in runs)))
    return dict(retries=retries, exact_mean_p95=exact, exact_cdf=ge.recovery_cdf(retries, 10).tolist(), des=des,
                exact_two_retries={p: ge.recovery_mean_p95(2, p_BG=p) for p in (0.1, 0.5)})


def draw(rec: dict) -> None:
    import matplotlib

    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    plt.rcParams.update({"font.family": "serif", "font.size": 8, "axes.spines.top": False, "axes.spines.right": False,
                         "axes.grid": True, "grid.color": "#e1e0d9", "grid.linewidth": 0.5, "axes.axisbelow": True})
    fig, (a, b) = plt.subplots(1, 2, figsize=(7.0, 2.9))
    k = np.arange(1, 11)
    a.bar(k, 100 * np.array(rec["des"][0.5]["cdf"]), color="#9cc4ec", width=0.6, label="Event simulation")
    a.plot(k, 100 * np.array(rec["exact_cdf"]), "o-", color="#0b0b0b", ms=3.5, lw=1, label="Exact chain")
    a.axhline(95, color="#52514e", lw=0.8, ls="--")
    a.set(xlabel="Cycles since the lost cycle", ylabel="Reports recovered (%)", ylim=(0, 102), xticks=k,
          title="(a) Default channel ($p_{BG} = 0.50$)")
    a.legend(frameon=False, loc="lower right", fontsize=7)
    for (p_B, row), color, marker in zip(rec["exact_mean_p95"].items(), ("#00b894", "#257de0", "#f47230"), "^os"):
        b.plot(list(row), [v[1] for v in row.values()], color=color, marker=marker, ms=4, lw=1.3, label=f"$p_B = {p_B}$")
    b.plot(list(rec["des"]), [v["p95"] for v in rec["des"].values()], "x", color="#0b0b0b", ms=7, mew=1.5,
           label="Event simulation, $p_B = 0.9$")
    b.set(xlabel="$p_{BG}$, chance per cycle that a bad channel recovers", ylabel="95th percentile (cycles)", ylim=(0, 17),
          title="(b) Other channels")
    b.legend(frameon=False, fontsize=7)
    fig.tight_layout()
    fig.savefig(FIGURE, metadata={"CreationDate": None})


def main() -> None:
    ns3 = ns3_runs()
    res = dict(against_ns3=against_ns3(ns3), sizing_against_ns3=sizing_against_ns3(ns3), structures=structures(),
               sensitivity=sensitivity(), slot_simulator=slot_simulator(), recovery=recovery())
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps(res, indent=1) + "\n")
    draw(res["recovery"])
    worst = max(res["against_ns3"], key=lambda r: abs(r["ns3_miss"] - r["python_miss"]))
    print(f"{OUT}\nlargest difference with ns-3 in missed cycles: {worst}")


if __name__ == "__main__":
    main()
