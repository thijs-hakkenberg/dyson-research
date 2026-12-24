"""Further ns-3 runs for Paper 02 (A-034): settings the first study left out, to test the repaired Python model.

Two retry rounds with a channel that changes before each round; slower acquisition at 35 and 40 kbps; other cluster
sizes; and slots without acquisition time, with losses. Needs the same ns-3 binary as run_ns3_tdma_study.py. Writes
data/ns3-tdma/runs-extra.csv. Takes about 20 seconds on two cores.

    python run_ns3_tdma_extra.py --binary <ns-3>/build/scratch/tdma-packet-level/ns3.46.1-tdma-packet-level-optimized
"""
from __future__ import annotations

import argparse
import csv
import subprocess
from concurrent.futures import ThreadPoolExecutor

from run_ns3_tdma_study import OUT, RATES, SEEDS


def settings() -> list[dict]:
    base = [dict(label="loss-retx2-fresh", rate=r * 1000, maxRetx=2, stepPerRetry=1) for r in RATES]
    base += [dict(label="slow-acquisition", rate=35_000, maxRetx=1, acqMs=a) for a in (8, 9, 10, 10.5, 11, 12, 15, 19)]
    base += [dict(label="slow-acquisition", rate=40_000, maxRetx=1, acqMs=a) for a in (10, 15, 18, 19, 20, 22)]
    base += [dict(label="cluster", rate=r, maxRetx=1, nodes=50) for r in (15_000, 16_000, 17_000)]
    base += [dict(label="cluster", rate=r, maxRetx=1, nodes=200) for r in (70_000, 72_000, 73_000, 75_000)]
    base += [dict(label="tracking", rate=r, maxRetx=1, acqMs=0.001) for r in (28_000, 30_000, 31_000, 35_000)]
    return [dict(s, ge=1, run=seed) for s in base for seed in SEEDS]


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--binary", required=True)
    parser.add_argument("--jobs", type=int, default=2)
    args = parser.parse_args()

    def one(setting: dict) -> dict:
        cmd = [args.binary, "--header=1", *(f"--{k}={v}" for k, v in setting.items())]
        out = subprocess.run(cmd, capture_output=True, text=True, check=True).stdout
        return {**next(csv.DictReader(out.splitlines())), "acq_ms": setting.get("acqMs", 5)}

    with ThreadPoolExecutor(args.jobs) as pool:
        rows = list(pool.map(one, settings()))
    with open(OUT / "runs-extra.csv", "w", newline="") as f:
        writer = csv.DictWriter(f, rows[0].keys(), lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)
    print(f"{len(rows)} runs -> {OUT / 'runs-extra.csv'}")


if __name__ == "__main__":
    main()
