"""Runs the three Phase 1-2 gap studies (about a minute) and writes publications/data/phase12-gaps/results.json.

WORKERS=2 in the environment limits the number of processes."""
import json
import os
import sys
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

import lunar_catch_model
import power_link_model
import swarm_buildup_model

if __name__ == "__main__":
    with ProcessPoolExecutor(int(os.environ.get("WORKERS", 6))) as ex:
        a, b = ex.submit(power_link_model.summary), ex.submit(swarm_buildup_model.summary)
        res = {"power_link": a.result(), "buildup": b.result(), "lunar_catch": lunar_catch_model.summary(ex.map)}
    p = Path(__file__).parent.parent / "data" / "phase12-gaps" / "results.json"
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(json.dumps(res, indent=1, default=float) + "\n")
    print(p.read_text() if "-v" in sys.argv else p)
