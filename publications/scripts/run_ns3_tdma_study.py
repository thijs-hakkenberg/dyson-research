"""Run the packet-level ns-3 scenario over the settings that Paper 02 makes claims about.

Needs a built ns-3 with ns3-validation/packet-level/tdma-packet-level.cc in its scratch folder; see
ns3-validation/README.md. Writes one row per run to data/ns3-tdma/runs.csv. Takes about a minute on seven cores.

    python run_ns3_tdma_study.py --binary <ns-3>/build/scratch/tdma-packet-level/ns3.46.1-tdma-packet-level-optimized
"""
from __future__ import annotations

import argparse
import csv
import subprocess
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

OUT = Path(__file__).resolve().parent.parent / "data" / "ns3-tdma"
RATES = [20, 24, 28, 30, 32, 35, 40, 50]
FINE = [28.5, 29, 29.5, 30.5, 31, 31.5, 32.5, 33, 33.5, 34]
SEEDS = range(1, 6)


def settings() -> list[dict]:
    runs: list[dict] = []
    for r in RATES:
        rate = int(r * 1000)
        # Slot efficiency: 1,000 cycles per rate, as the paper says
        runs.append(dict(label="gamma-fixed-104", rate=rate, frameBits=104))
        runs.append(dict(label="gamma-fixed-88", rate=rate, frameBits=88))
        for bits in (104, 88):
            runs.append(dict(label=f"gamma-random-grid-{bits}", rate=rate, frameBits=bits, stochasticAcq=1))
            runs.append(
                dict(label=f"gamma-random-follow-{bits}", rate=rate, frameBits=bits, stochasticAcq=1, slotMode="follow")
            )
        runs.append(dict(label="gamma-tracking", rate=rate, acqMs=0.001))
    # Deadline misses with a lossy channel; five seeds of 1,000 cycles
    for r in RATES + FINE:
        for seed in SEEDS:
            for retx in (0, 1, 2):
                if r in RATES or retx == 1:
                    runs.append(dict(label=f"loss-retx{retx}", rate=int(r * 1000), ge=1, maxRetx=retx, run=seed))
            if r in RATES:
                runs.append(
                    dict(label="loss-retx1-fresh", rate=int(r * 1000), ge=1, maxRetx=1, stepPerRetry=1, run=seed)
                )
    return runs


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--binary", required=True)
    parser.add_argument("--jobs", type=int, default=7)
    args = parser.parse_args()

    def one(setting: dict) -> dict:
        cmd = [args.binary, "--header=1", *(f"--{k}={v}" for k, v in setting.items())]
        out = subprocess.run(cmd, capture_output=True, text=True, check=True).stdout
        return next(csv.DictReader(out.splitlines()))

    with ThreadPoolExecutor(args.jobs) as pool:
        rows = list(pool.map(one, settings()))
    OUT.mkdir(parents=True, exist_ok=True)
    with open(OUT / "runs.csv", "w", newline="") as f:
        writer = csv.DictWriter(f, rows[0].keys(), lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)
    print(f"{len(rows)} runs -> {OUT / 'runs.csv'}")


if __name__ == "__main__":
    main()
