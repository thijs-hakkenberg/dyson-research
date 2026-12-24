"""Runs A-024 (steering swarm, depots, L4/L5) and writes publications/data/steering-swarm/results.json.
usage: run_steering_swarm.py part <0-31>    a share of the failure runs (about a minute each)
       run_steering_swarm.py doubt <0-9>    one changed assumption (about half a minute each)
       run_steering_swarm.py finish       everything else, and joins the parts"""
import json
import sys
from pathlib import Path
import numpy as np
import depot_model as D
import steering_swarm_model as S

OUT = Path(__file__).parent.parent / "data" / "steering-swarm"
KM = [1, 1.5, 2, 3, 5, 7.5, 10, 15, 20, 30, 50, 100]
SPACING = [1000.0 * k for k in KM]
SETS, N, PARTS = 64, 10_000, 32
HOW = ("none", "turn", "thrust", "best")
band = lambda x: [float("%.3g" % v) for v in np.percentile(x, [10, 50, 90])]


def part(i):
    """Two input sets per part. Every case sees the same inputs and the same failures."""
    out = {}
    m = SETS // PARTS
    pool = S.draw(SETS, 3)
    for name, kw in {"sheet": {}, "line": dict(layout="line"), "block": dict(layout="block"), "small": dict(unit="rq-1-6")}.items():
        n = N if name == "sheet" else N // 2
        rows = {h: [] for h in HOW}; hits = {h: [] for h in HOW}; kinds = []
        for s in range(i * m, (i + 1) * m):
            f = S.failures(SPACING, sets=1, n=n, first=s, **{k: v[s] for k, v in pool.items()}, **kw)
            for h in HOW:
                rows[h].append(f["yearly"][h][0].tolist()); hits[h].append(f["per_failure"][h][0].tolist())
            kinds.append(f["by_kind"].tolist())
        out[name] = dict(yearly=rows, per_failure=hits, by_kind=kinds, n=n)
    (OUT / "parts").mkdir(parents=True, exist_ok=True)
    (OUT / "parts" / f"part{i}.json").write_text(json.dumps(out))


def rank(p, y):
    """Spearman correlation of each input with the outcome."""
    r = lambda v: np.argsort(np.argsort(v)).astype(float)
    return dict(sorted(((k, round(float(np.corrcoef(r(v), r(y))[0, 1]), 2)) for k, v in p.items() if np.ptp(v) > 0), key=lambda q: -abs(q[1]))[:6])


def failures():
    parts = [json.loads((OUT / "parts" / f"part{i}.json").read_text()) for i in range(PARTS)]
    pool, res = S.draw(SETS, 3), {}
    for name in parts[0]:
        r = {"spacing_km": KM, "failures_flown": SETS * parts[0][name]["n"]}
        for h in HOW:
            y = np.array(sum((q[name]["yearly"][h] for q in parts), [])); f = np.array(sum((q[name]["per_failure"][h] for q in parts), []))
            half = [S.spacing_for(SPACING, y[a].mean(0), 1e-6) / 1e3 for a in (slice(0, None, 2), slice(1, None, 2))]
            r[h] = dict(struck_per_failure=[float("%.3g" % v) for v in f.mean(0)], yearly_mean=[float("%.3g" % v) for v in y.mean(0)],
                        yearly_p10_p50_p90=[band(y[:, c]) for c in range(len(KM))],
                        spacing_km_for={t: round(S.spacing_for(SPACING, y.mean(0), float(t)) / 1e3, 1) for t in ("1e-6", "1e-5", "1e-4")},
                        spacing_km_p10_p50_p90={t: [round(v / 1e3, 1) for v in np.percentile([S.spacing_for(SPACING, q, float(t)) for q in y], [10, 50, 90], method="nearest")] for t in ("1e-6", "1e-5", "1e-4")},
                        share_of_sets_ok_at_2km={t: float((y[:, 2] <= float(t)).mean()) for t in ("1e-6", "1e-5", "1e-4")}, spacing_1e6_in_two_halves=[round(v, 1) for v in half])
            r[h]["influence_at_2km"] = rank(pool, y[:, 2])
        r["struck_per_failure_by_kind"] = {k: [float("%.3g" % v) for v in np.mean(sum((q[name]["by_kind"] for q in parts), []), 0)[j]] for j, k in enumerate(("turns away", "keeps facing the Sun", "thruster stuck"))}
        res[name] = r
    return res


CASES = {"base": {}, "cannot respond 0.001": dict(cannot=0.001), "cannot respond 0.1": dict(cannot=0.1), "told after 6 h, turn 8 h": dict(detect=6, turn=8),
         "told after 12 min, turn 30 min": dict(detect=0.2, turn=0.5), "no laser recoil": dict(laser_eff=1e-6), "all failures keep facing the Sun": dict(share_still=1.0, share_stuck=0.0),
         "all failures turn away": dict(share_still=0.0, share_stuck=0.0), "reach 250 m": dict(reach=250.0), "half the time step": dict(steps=1600)}
DOUBT_KM = [2, 5, 10, 20, 50]


def doubt(i):
    """The most doubtful inputs pushed to an end, sheet layout, 16 input sets, same failures in every case."""
    name = list(CASES)[i]
    f = S.failures([1000.0 * k for k in DOUBT_KM], sets=16, n=4000, **CASES[name])
    out = {h: dict(yearly=[float("%.2g" % v) for v in f["yearly"][h].mean(0)], per_failure=[float("%.2g" % v) for v in f["per_failure"][h].mean(0)]) for h in HOW}
    (OUT / "parts" / f"doubt{i}.json").write_text(json.dumps({name: out}))


def holding():
    p = S.draw(1000, 5); out = {}
    for unit in S.UNITS:
        k = S.accelerations(p, S.UNITS[unit])
        out[unit] = {"acceleration_um_s2": {a: band(k[a] * 1e6) for a in ("light", "beam", "thrust", "lean_side", "lean_away")}, "mass_t": band(k["mass"] / 1e3)}
        for act in ("light", "thrust"):
            h = S.hold(p, S.UNITS[unit], actuator=act)
            held = h["error"] < 200
            out[unit][act] = dict(held_within_200m=float(held.mean()), error_m=band(h["error"]), effort_ms_year=band(h["effort"]), needed_ms_year=band(h["need"]), authority_over_need=band(h["margin"]),
                                  xenon_kg_year=band(h["effort"] * k["mass"] / (1800 * S.G0)), influence=rank(p, h["error"]))
            fine = S.hold(p, S.UNITS[unit], actuator=act, dt=300.0)
            out[unit][act]["error_m_half_step"] = band(fine["error"])
    out["error_allowed_at_2km_m"] = float(next(sd for sd in np.arange(400, 20, -1.0) if S.touch_rate(2000 - 380, sd, sd * 4e-5) < 1e-6))
    out["turn_hours_27t"] = {f"{n} N at the rim": round(float(S.slew_hours(27e3, 252, 70, n)), 2) for n in (0.05, 0.5, 5.0)}
    return out


def venus():
    out = {"facts": S.venus_facts()}
    for r in (0.70, 0.68, 0.65, 0.60):
        q = S.ring(r=r, years=50)
        out[str(r)] = {k: band(v) for k, v in q.items()} | {"closest_neighbours_km": float(q["sep_min"].min() / 1e3)}
    k = S.accelerations(S.draw(2000, 5), S.UNITS["reference"])
    for name, a in {"turns edge-on": k["light"], "loses its laser only": k["beam"]}.items():
        hit, moved = S.derelict_return(a, 6.58e6, 380.0)
        out["adrift: " + name] = dict(speed_along_ring_ms=band(2 * a / S.mean_motion(0.7)), hits_per_orbit_upper_limit=band(hit), km_along_ring_per_orbit=band(moved / 1e3), days_to_5000_km=band(np.sqrt(2 * 5e6 / a) / S.DAY))
    return out


def depots():
    p = D.draw(5000); out = {"tank_ms": band(D.tank(p)), "by_days": {}}
    for d in (7, 14, 30, 45, 60, 90, 120, 180, 365):
        b = D.bill(d, p)
        out["by_days"][d] = dict(reach_km=band(D.reach(d * D.DAY, p) / 1e3), depots=band(D.depots_for(d, p)), servicers=band(b["drones"]), output_lost=band(b["lost_share"]), musd_year=band(b["total"] / 1e6))
    c = D.cheapest(p)
    out["cheapest"] = {k: band(v) for k, v in c.items()} | {"influence_on_depots": rank(p, c["depots"])}
    for k, v in {"depot 50 M$": dict(depot_usd=5e7), "depot 1 G$": dict(depot_usd=1e9), "1% fail": dict(fail_rate=0.01), "5% fail": dict(fail_rate=0.05), "relays do not idle": dict(relay_usd=1.0)}.items():
        out["cheapest"][k] = band(D.cheapest(D.draw(2000, **v))["depots"])
    out["old_formula"] = {int(k): D.old_formula(k) for k in (50e3, 100e3, 150e3, 200e3, 500e3)}
    out["depots_if_150000_km_on_one_ring"] = {"0.7 AU": D.ring_length() / 1.5e8, "1 AU": D.ring_length(1.0) / 1.5e8}
    out["spacing_km_of_250_and_400_depots"] = [D.ring_length() / 1e3 / n for n in (250, 400)]
    return out


if __name__ == "__main__":
    if sys.argv[1] == "part":
        part(int(sys.argv[2]))
    elif sys.argv[1] == "doubt":
        doubt(int(sys.argv[2]))
    else:
        cases = {k: v for i in range(len(CASES)) for k, v in json.loads((OUT / "parts" / f"doubt{i}.json").read_text()).items()}
        r = dict(failures=failures(), doubt=dict(spacing_km=DOUBT_KM, cases=cases), holding=holding(), venus=venus(), depots=depots(), l45=D.orbit_table(),
                 inputs={"steering": {k: list(v) for k, v in S.INPUT.items()}, "depots": {k: list(v) for k, v in D.INPUT.items()}})
        (OUT / "results.json").write_text(json.dumps(r, indent=1, default=float) + "\n")
        print(OUT / "results.json")
