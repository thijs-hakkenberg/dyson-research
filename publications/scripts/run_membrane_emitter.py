"""Writes publications/data/membrane-emitter/results.json (rq-2-36)."""
import json
from pathlib import Path
import membrane_emitter_model as M

out = Path(__file__).parents[1] / "data" / "membrane-emitter" / "results.json"
out.parent.mkdir(parents=True, exist_ok=True)
r = M.summary()
r["ranges"] = {k: dict(low=v[0], mode=v[1], high=v[2], basis=v[3]) for k, v in M.RANGE.items()}
out.write_text(json.dumps(r, indent=1) + "\n")
r.pop("ranges"); print(json.dumps(r, indent=1))
