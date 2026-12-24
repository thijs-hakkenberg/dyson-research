"""A-037: compares distances for the swarm and writes publications/data/swarm-orbit/results.json.
usage: run_swarm_orbit.py orbit | cost | all     (orbit about 2 minutes, cost about 1.5)"""
import json
import sys
import time
from pathlib import Path
import numpy as np
import swarm_orbit_model as O
from steering_swarm_model import DAY, hold, draw as sdraw, UNITS

OUT = Path(__file__).parent.parent / "data" / "swarm-orbit"
AU, q = O.AU, lambda v: [float("%.3g" % x) for x in np.percentile(v, [10, 50, 90])]
BETA, REC, GAP = 1.37e-3, 1.04e-6, 6.58e6       # medians of light_share(); a neighbour in single file of 100,000 units


def rings(radii, n=12, beta=BETA, rec=REC, years=100.0, ease=30.0, dt=0.5 * DAY, **kw):
    """Many rings in one run; the partners of each ring fly GAP further along."""
    a = np.arange(n) / n * 2 * np.pi
    A = np.concatenate([np.concatenate([a, a + GAP / (r * AU)]) for r in radii])
    T, X, V, mu = O.fly(np.repeat(radii, 2 * n), A, beta, rec, years=years, ease=ease, dt=dt, every=int(round(5 * DAY / dt)), **kw)
    out = {}
    for i, r in enumerate(radii):
        k = O.track(T, X[:, :, 2 * n * i: 2 * n * (i + 1)], None, mu, kw.get("t0", 0.0))
        out[f"{r:g}"] = dict(in_out_Mkm=q(k["in_out_Mkm"]), along_Mkm=q(k["along_Mkm"]), off_plane_Mkm=q(k["off_plane_Mkm"]), venus_min_Mkm=round(k["venus_min_Mkm"], 2),
                             neighbours_min_km=float("%.3g" % k["apart_min_km"].min()), neighbours_max_km=q(k["apart_max_km"]))
    return out


def orbit():
    t0 = time.time()
    R, out = list(O.RADII), {}
    b, rec = O.light_share(sdraw(20_000))
    out["light_pressure_share_of_gravity"], out["recoil_1AU_um_s2"] = q(b), q(rec * 1e6)
    out["period_longer_by_minutes_at_0.70"] = [round(365.25 * 0.7**1.5 * 1440 * x / 2) for x in np.percentile(b, [10, 50, 90])]
    out["main"] = rings(R, n=24)
    fine = [round(x, 3) for x in np.arange(0.55, 0.9501, 0.01)]
    out["sweep"], out["sweep_no_recoil"] = rings(fine), rings(fine, rec=0.0)
    few = [0.60, 0.65, 0.70, 0.75, 0.81, 0.85]
    out["checks"] = {
        "half the time step": rings(few, dt=0.25 * DAY), "start 7.3 years later": rings(few, t0=7.3 * O.YEAR),
        "light pressure and recoil at P10": rings(few, beta=float(np.percentile(b, 10)), rec=float(np.percentile(rec, 10))),
        "light pressure and recoil at P90": rings(few, beta=float(np.percentile(b, 90)), rec=float(np.percentile(rec, 90))),
        "Mercury added": rings(few, bodies=("mercury", "venus", "earth", "jupiter")), "sudden start": rings(few, ease=0.0)}
    node = np.radians(76.68)                                    # Venus's own line of nodes
    d = np.radians
    out["shaped_rings"] = {}
    for name, kw in {"in Venus's plane": dict(tilt=d(3.39), node=node), "5 deg from the Earth's plane": dict(tilt=d(5), node=node + np.pi / 2),
                     "10 deg": dict(tilt=d(10), node=node + np.pi / 2), "20 deg": dict(tilt=d(20), node=node + np.pi / 2),
                     "eccentricity 0.007 along Venus": dict(ecc=0.007, peri=d(131.6)), "eccentricity 0.03 along Venus": dict(ecc=0.03, peri=d(131.6))}.items():
        out["shaped_rings"][name] = rings([0.65, 0.70, 0.81], **kw)
    out["steering_m_s_a_year"] = {}
    p = sdraw(400, 5)
    for r in R:
        f, g = O.fixed_place(r), O.fixed_place(r, with_recoil=True)
        h = {a: hold(p, dict(UNITS["reference"], r=r), spacing=25e3, days=40.0, actuator=a) for a in ("thruster", "light")}
        out["steering_m_s_a_year"][f"{r:g}"] = dict(
            next_to_sister_unit_25km_thruster=q(h["thruster"]["effort"]), light_alone_holds=float((h["light"]["margin"] >= 1).mean()),
            planets_and_recoil_pull_apart_25km=q(O.neighbours(r, 25e3)), planets_and_recoil_pull_apart_6580km=q(O.neighbours(r, GAP)),
            fixed_place_planets=q(f[0]), fixed_place_planets_and_recoil=q(g[0]), highest_planet_pull_um_s2=float(f[1].max() * 1e6), share_of_time_above_thruster=float(f[2].mean()))
    n = 12; a = np.arange(n) / n * 2 * np.pi                     # sister with 1% more light pressure: how far away after a year?
    out["sister_1pct_drift_km_a_year"] = {}
    for r in R:
        T, X, V, _ = O.fly(r, np.concatenate([a, a]), np.repeat([BETA, BETA * 1.01], n), REC, years=1.0)
        out["sister_1pct_drift_km_a_year"][f"{r:g}"] = q(np.linalg.norm(X[-1, :, :n] - X[-1, :, n:], axis=0) * AU / 1e3)
    out["seconds"] = round(time.time() - t0)
    return out


def versus(p, **kw):
    a = O.against(p, (0.65, 0.81), **kw)
    w = O.wins(p, **kw)["usd_per_mwh"]
    return dict({f"{r}_{k}": [round(x, 3) for x in a[r][k]["ratio"]] + [round(a[r][k]["better"], 3)] for r in a for k in ("collectors", "built_a_year", "kg_per_w", "usd_per_w", "usd_per_mwh")},
                best_usd_per_mwh=max(w, key=w.get), wins={k: round(v, 3) for k, v in w.items()})


def cost():
    t0 = time.time()
    p, out = O.draw(), {}
    out["by_distance"] = {f"{r:g}": {k: q(v) for k, v in O.compare(p, r).items()} for r in O.RADII}
    out["against_0.70"] = O.against(p)
    out["how_often_best"] = O.wins(p)
    out["geometry"] = {f"{r:g}": dict(receiver_km=float(O.E.receiver(r) / 1e3), distance_AU=[1 - r, 1 + r], view=O.view(r, 2.0), venus_hides=O.venus_blocks(r), sheet=O.sheet(r),
                                      spiral_km_s=O.spiral(r) / 1e3, two_burns_km_s=O.two_burns(r) / 1e3, faces_differ_K=q(O.faces_differ(p, r)), equivalent_sun_hours_20y=20 * 8766 / r**2,
                                      longest_in_ring_transfer_30_depots_Mkm=float(np.pi * r * AU / 30 / 1e9), visit_90_days_m_s=float(O.visit(np.pi * r * AU / 30, 90))) for r in O.RADII}
    out["plane_change_km_s"] = {f"{t} deg": O.spiral(0.70, tilt_deg=t) / 1e3 for t in (0, 5, 10, 20)}
    tie = {f"{r:g}": O.life_to_tie(p, r) for r in (0.60, 0.65, 0.75, 0.81)}
    out["life_to_tie_with_0.70"] = {k: dict(ratio=q(v), power_of_distance=q(np.log(v) / np.log(float(k) / O.REF))) for k, v in tie.items()}
    out["wear_model_life_ratio"] = {f"{r:g}": q(1 / O.wear(p, r)) for r in O.RADII}
    out["film_limit"] = {}
    for cap in (330, 345, 358, 370, 380, 390, 400, 420):
        c = {f"{r:g}": O.compare(p, r, cap=cap, life=1.0) for r in O.RADII}      # life alike, so that only the limit speaks
        w = O.wins(p, cap=cap, life=1.0)["usd_per_mwh"]; v = O.wins(p, cap=cap)["usd_per_mwh"]
        out["film_limit"][f"{cap} K"] = dict(median_usd_per_mwh_ratio={k: float(np.median(x["usd_per_mwh"] / c["0.7"]["usd_per_mwh"])) for k, x in c.items()}, wins_same_life=w, wins_with_wear=v,
                                             share_below_limit={f"{r:g}": float((O.film(p, r)[1] <= cap).mean()) for r in O.RADII})
    D = lambda **f: O.draw(**f)
    case = {"base": versus(p)}
    for k, (beta, _) in O.CELLS.items():
        case[f"{k} cells"] = versus(D(cell_beta=beta))
    case["perovskite cells, same life everywhere"] = versus(D(cell_beta=0.0012), life=1.0)
    case["same life everywhere"] = versus(p, life=1.0)
    for name, f in {"heat is 15% of wear": dict(share_heat=0.15), "heat is 75% of wear": dict(share_heat=0.75), "0.30 eV": dict(ea=0.30), "1.06 eV": dict(ea=1.06),
                    "least dependence: 15% heat, 0.30 eV, protons 10%": dict(share_heat=0.15, ea=0.30, share_proton=0.10, proton_order=1.4, light_order=0.5),
                    "no heat in the wear, protons 10%": dict(share_heat=0.0, share_proton=0.10), "bare front, 0.35": dict(front=0.35), "both faces 0.88, as in A-011": dict(front=0.88, back=0.88),
                    "xenon at $1,000/kg": dict(propellant_usd_kg=1000.0), "propellant free": dict(propellant_usd_kg=0.0), "laser step and relay cells at the top": dict(dc_to_laser=0.65, laser_pv=0.69, optical_path=0.776)}.items():
        case[name] = versus(D(**f))
    case["no film lasts beyond 25 years"] = versus(p, longest=25.0)
    case["film life a third of the consensus"] = versus(dict(p, film_life=p["film_life"] / 3))
    case["emitter and bus outlive the film"] = versus(p, keep_emitter=True)
    case["film price x3"] = versus(dict(p, film_usd=3 * p["film_usd"]))
    case["price in space x3"] = versus(dict(p, space_usd_kg=3 * p["space_usd_kg"]))
    out["cases"] = case
    # how long must film at 0.70 AU last before the closer or the farther orbit stops paying? wear model, then nothing but life
    out["film_life_scale"] = {}
    for x in (0.25, 0.5, 1, 2, 4, 8):
        z = dict(p, film_life=p["film_life"] * x); base = O.compare(z, O.REF)["usd_per_mwh"]
        out["film_life_scale"][f"{20 * x:g} years at the middle of the range"] = {f"{r:g}": q(O.compare(z, r)["usd_per_mwh"] / base) for r in (0.65, 0.81)}
    ratio = lambda z, r, **k: float(np.median(O.compare(z, r, **k)["usd_per_mwh"] / O.compare(z, O.REF, **k)["usd_per_mwh"])) - 1

    def crossing(f, lo, hi):                                # bisection on the median cost ratio
        sign = f(lo) > 0
        for _ in range(16):
            mid = (lo + hi) / 2
            lo, hi = (mid, hi) if (f(mid) > 0) == sign else (lo, mid)
        return (lo + hi) / 2
    med = float(np.median(O.compare(p, O.REF)["life"]))
    out["crossings"] = {f"{r}": dict(film_life_at_070_years=med * crossing(lambda x: ratio(dict(p, film_life=p["film_life"] * x), r), 1.0, 12.0),
                                     film_limit_K_with_equal_life=crossing(lambda c: ratio(p, r, cap=c, life=1.0), 345.0, 400.0)) for r in (0.65, 0.81)}
    base, far = O.compare(p, O.REF), O.compare(p, 0.81)
    out["design_rule_met_by_0.81"] = float(((far["usd_per_mwh"] < 0.95 * base["usd_per_mwh"]) & (far["built_a_year"] <= base["built_a_year"])).mean())
    out["drivers"] = {f"{r}_usd_per_mwh": O.E.drivers(p, O.compare(p, r)["usd_per_mwh"] / O.compare(p, O.REF)["usd_per_mwh"]) for r in (0.65, 0.81)}
    out["stability"] = {"40,000 draws": versus(O.draw(40_000)), "seed 2": versus(O.draw(seed=2))}
    out["seconds"] = round(time.time() - t0)
    return out


if __name__ == "__main__":
    what = sys.argv[1] if len(sys.argv) > 1 else "all"
    f = OUT / "results.json"
    res = json.loads(f.read_text()) if f.exists() else {}
    if what in ("orbit", "all"):
        res["orbit"] = orbit()
    if what in ("cost", "all"):
        res["cost"] = cost()
    res["inputs"] = {k: dict(low=v[0], mode=v[1], high=v[2], source=v[3], assumed="assumed" in v[3]) for k, v in O.INPUT.items()}
    f.write_text(json.dumps(res, indent=1))
    print({k: res[k].get("seconds") for k in ("orbit", "cost") if k in res})
