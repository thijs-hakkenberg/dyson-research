"""Runs A-058, A-059 and A-060; writes results.json in the three data folders. Under a minute."""
import json
from pathlib import Path
import numpy as np
import machine_list_model as L
import refinery_model as R
import damped_swing_model as D

OUT = Path(__file__).parent.parent / "data"
q = lambda x: [float(f"{v:.3g}") for v in np.percentile(x, [10, 50, 90])]


def save(folder, r):
    (OUT / folder / "results.json").write_text(json.dumps(r, indent=1)); print("==", folder); print(json.dumps(r))


cases = {"highland, iron": R.moon("highland", "iron"), "highland, iron and aluminium": R.moon("highland", "both"), "highland, alloy as published": R.moon(target="alloy"),
         "mare, iron": R.moon("mare", "iron"), "mare, iron and aluminium": R.moon("mare", "both"), "metal asteroid": R.asteroid()[0]}
row = lambda x: (lambda f: dict(plant_t_per_t=q(x), above_1=float((x > 1).mean()), factory_kg_per_kg_a_year=q(f), below_half=float((f < 0.5).mean())))(R.factory(x)[0])
save("refinery-weight", dict(alloy=R.alloy(), cases={k: row(v) for k, v in cases.items()},
                             no_gain_from_size={r: row(R.moon(r, "iron", grow=False)) for r in R.ROCK}, asteroid_parts={k: float(np.median(v)) for k, v in R.asteroid()[1].items()},
                             everything_but_the_refinery=q(R.factory(0 * cases["mare, iron"])[0]), asteroid_five_times=row(5 * cases["metal asteroid"]), other_seed={"mare, iron": q(R.moon("mare", "iron", seed=5))}))
out, r, raw = L.draws()
x = R.at_our_size()
line = out["rolling, forging, sheet, wire"] + out["melting and casting"]
save("plant-counts", dict(geneva_t_per_t=R.GENEVA["standing"] / R.GENEVA["output"], geneva_at_our_size=q(x), list_casting_and_rolling=q(line), ratio=q(x / line),
                          list_with_it=q(1 / ((raw - line + x) * 1 / (r * raw))), size={str(s): q(R.at_our_size(size=s)) for s in (2e3, 2e4, 2e5)},
                          minokamo_per_machine=50, fanuc_plan_dollars_per_dollar=round(70 / 38, 2)))
res = {"modes": {b: D.modes(b) for b in (20, 50)}}
res["from"] = {f"{a} deg": {k: round(v, 3) for k, v in D.fly(a).items() if k != "path"} for a in (30, 60, 80, 85, 89)}
res["boom 50 m, from"] = {f"{a} deg": {k: round(v, 3) for k, v in D.fly(a, boom=50.0).items() if k != "path"} for a in (30, 80, 89)}
short = lambda r: {k: round(v, 3) for k, v in r.items() if k != "path"}
res["damper off by"] = {str(d): short(D.fly(60, damper=d, days=20, dt=2.0 if d > 3 else 20.0)) for d in (0.1, 0.3, 3, 10)}
res["already turning, one turn in"] = {f"{h} h": short(D.fly(0.0, spin=2 * np.pi / h / 3600, days=30)) for h in (50, 12, 9, 7, 5, 3)}
res["share of the Sun, from 80 deg"] = {str(p): short(D.fly(80, share=p)) for p in (0.001, 0.003, 0.01, 0.10)}
res["days allowed, push 1% off"] = {str(p): round(D.S.dead(0.01, 11_700, p)["days"]) for p in (0.001, 0.003, 0.01, 0.10)}
res["hinge"] = {f"{b} m, {r}": dict(zip(("k_N_m", "c_N_m_s"), map(float, D.best_hinge(b, r)))) | D.modes(b, *D.best_hinge(b, r)) for b in (20, 50) for r in (1, 3)}
res["standing tilt"] = {f"{b} m, hinge {r}": {str(u): round(D.standing_tilt(u, b, r), 1) for u in (0.01, 0.02, 0.05)} for b in (20, 50) for r in (1, 3)}
res["days allowed at a standing tilt"] = {str(a): round(D.S.dead(1 - float(np.cos(np.radians(a))), 11_700, 0.01)["days"]) for a in (5, 10, 15, 20)}
res["bend"] = {str(s): D.modes(20.0, bend=s) for s in (0.1, 0.3, 1.0, 3.0, 10.0)}
save("damped-swing", res)
