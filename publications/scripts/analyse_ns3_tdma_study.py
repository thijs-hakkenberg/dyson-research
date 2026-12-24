"""Compare the ns-3 packet-level runs with Paper 02's slot formula and with a binomial retry count.

Reads data/ns3-tdma/runs.csv (written by run_ns3_tdma_study.py). Writes data/ns3-tdma/summary.csv and
fig-ns3-packet-level.pdf in the paper's figures folder.

    python analyse_ns3_tdma_study.py
"""
from __future__ import annotations

import csv
import math
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data" / "ns3-tdma"
FIGURE = ROOT / "drafts" / "02-swarm-coordination-scaling" / "figures" / "fig-ns3-packet-level.pdf"

GUARD_MS, ACQ_MS, TURNAROUND_MS, CYCLE_MS, MEMBERS = 4.7, 5.0, 2.0, 10_000.0, 99
P_LOSS = (0.05 / 0.55) * 0.9 + (0.5 / 0.55) * 0.01  # Gilbert-Elliott, long-run average


def slot_ms(kbps: float, frame_bits: int = 104, payload: int = 256, whole_bytes: bool = False) -> float:
    """The paper's slot: coded frame, guard time and acquisition time. ns-3 links carry whole bytes only."""
    bits = math.ceil((payload * 8 + frame_bits) / 0.875)
    if whole_bytes:
        bits = 8 * math.ceil(bits / 8)
    return bits / kbps + GUARD_MS + ACQ_MS


def formula_gamma(kbps: float, frame_bits: int = 104) -> float:
    return 2048 / kbps / slot_ms(kbps, frame_bits)


def margin_ms(kbps: float) -> float:
    """Time left in the cycle without any retry."""
    slot = lambda payload: slot_ms(kbps, payload=payload, whole_bytes=True)  # noqa: E731
    return CYCLE_MS - MEMBERS * slot(256) - TURNAROUND_MS - slot(512) - slot(64)


def binomial_miss(kbps: float) -> float:
    """Chance that one round of retries does not fit: more losses than spare slots."""
    if margin_ms(kbps) < 0:
        return 1.0
    spare = int(margin_ms(kbps) // slot_ms(kbps, whole_bytes=True))
    return 1 - sum(math.comb(MEMBERS, k) * P_LOSS**k * (1 - P_LOSS) ** (MEMBERS - k) for k in range(spare + 1))


def summary() -> list[dict]:
    groups: dict[tuple[str, float], list[dict]] = defaultdict(list)
    with open(DATA / "runs.csv") as f:
        for row in csv.DictReader(f):
            groups[row["label"], float(row["rate_bps"]) / 1000].append(row)
    out = []
    for (label, kbps), rows in sorted(groups.items()):
        mean = lambda key: sum(float(r[key]) for r in rows) / len(rows)  # noqa: E731
        bits = int(rows[0]["frame_bits"])
        cycles = sum(int(r["cycles"]) for r in rows)
        misses = round(sum(float(r["miss_rate"]) * int(r["cycles"]) for r in rows))
        out.append(
            dict(
                label=label,
                rate_kbps=kbps,
                frame_bits=bits,
                cycles=cycles,
                gamma=round(mean("gamma_mean"), 5),
                gamma_formula=round(formula_gamma(kbps, bits), 5),
                gamma_difference_pct=round(100 * (mean("gamma_mean") / formula_gamma(kbps, bits) - 1), 3),
                margin_ms=round(mean("margin_ms_mean"), 1),
                misses=misses,
                miss_rate=round(misses / cycles, 5),
                miss_rate_binomial=round(binomial_miss(kbps), 5) if label.startswith("loss-retx1") else "",
                delivery_first=round(mean("delivery_first"), 5),
                delivery_final=round(mean("delivery_final"), 5),
                collided_frames=round(sum(float(r["collided_frames"]) for r in rows)),
            )
        )
    return out


def draw(rows: list[dict]) -> None:
    import matplotlib

    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    ink, muted = "#0b0b0b", "#52514e"
    c1, c2, c3 = "#257de0", "#f47230", "#00b894"
    plt.rcParams.update({"font.family": "serif", "font.size": 8, "axes.labelcolor": ink, "text.color": ink,
                         "xtick.color": muted, "ytick.color": muted, "axes.edgecolor": "#c3c2b7",
                         "axes.spines.top": False, "axes.spines.right": False, "axes.grid": True,
                         "grid.color": "#e1e0d9", "grid.linewidth": 0.5, "axes.axisbelow": True})
    pick = lambda label: [r for r in rows if r["label"] == label]  # noqa: E731
    fig, (a, b) = plt.subplots(1, 2, figsize=(7.0, 2.9))
    for label, name, color, marker in (
        ("gamma-fixed-104", "Fixed 5 ms acquisition", c1, "o"),
        ("gamma-random-grid-104", "Random, fixed slot grid", c2, "s"),
        ("gamma-random-follow-104", "Random, no slot grid", c3, "^"),
    ):
        s = pick(label)
        a.plot([r["rate_kbps"] for r in s], [r["gamma_difference_pct"] for r in s], color=color, marker=marker,
               lw=1.5, ms=4.5, mec="white", mew=0.6, label=name)
    a.axhline(0, color=muted, lw=0.8)
    a.set(xlabel="Link rate (kbps)", ylabel="Slot efficiency, ns-3 against formula (%)", ylim=(-3.2, 0.4),
          title="(a) Slot efficiency")
    a.legend(frameon=False, loc="lower left", fontsize=7)
    grid = [25 + i / 20 for i in range(0, 221)]
    b.plot(grid, [100 * binomial_miss(r) for r in grid], color=muted, lw=1, label="One retry, binomial count")
    for label, name, color, marker in (("loss-retx1", "One retry, ns-3", c1, "o"),
                                       ("loss-retx2", "Two retries, ns-3", c2, "s")):
        s = [r for r in pick(label) if 25 <= r["rate_kbps"] <= 40]
        b.plot([r["rate_kbps"] for r in s], [100 * r["miss_rate"] for r in s], color=color, marker=marker,
               lw=0 if label == "loss-retx1" else 1.5, ms=4.5, mec="white", mew=0.6, label=name)
    b.set(xlabel="Link rate (kbps)", ylabel="Cycles that miss the deadline (%)", xlim=(27.5, 40.5), ylim=(-3, 104),
          title="(b) Deadline misses with a lossy channel")
    b.legend(frameon=False, loc="upper right", fontsize=7)
    fig.tight_layout()
    fig.savefig(FIGURE, metadata={"CreationDate": None})
    fig.savefig(DATA / "fig-ns3-packet-level.png", dpi=200)


def main() -> None:
    rows = summary()
    with open(DATA / "summary.csv", "w", newline="") as f:
        writer = csv.DictWriter(f, rows[0].keys(), lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)
    draw(rows)
    print(f"{len(rows)} settings -> {DATA / 'summary.csv'}")


if __name__ == "__main__":
    main()
