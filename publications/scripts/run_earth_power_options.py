"""Runs the comparison of ways to power the Earth and writes publications/data/earth-power-options/results.json."""
import json
import sys
from pathlib import Path

import earth_power_options

if __name__ == "__main__":
    p = Path(__file__).parent.parent / "data" / "earth-power-options" / "results.json"
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(json.dumps(earth_power_options.summary(), indent=1) + "\n")
    print(p.read_text() if "-v" in sys.argv else p)
