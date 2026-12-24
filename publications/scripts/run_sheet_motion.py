"""Write publications/data/sheet-motion/results.json (A-010; rq-1-47, rq-2-36). About a minute."""
import json, sys
from pathlib import Path
import numpy as np
from scipy.stats import spearmanr
import sheet_motion_model as S

N = int(sys.argv[1]) if len(sys.argv) > 1 else 10_000
OUT = Path(__file__).resolve().parents[1] / "data" / "sheet-motion" / "results.json"
q = lambda x, k=1.0: [round(float(v) * k, 5) for v in np.percentile(x, [10, 50, 90])]


def run(name, n=N, seed=1, fixed=None, **kw):
    o = dict(S.OPTIONS[name]); b = o.pop("build")
    return S.tile_errors(S.draw(n, seed, b, **(fixed or {})), **{**o, **kw})


def brief(r):
    return dict(path_nm=q(r["path"], 1e9), over_100nm=round(float((r["path"] > 1e-7).mean()), 4), over_50nm=round(float((r["path"] > 5e-8).mean()), 4),
                tiles_in_stroke=q(r["kept"]), quality=q(r["quality"]), quality_below_71pct=round(float((r["quality"] < S.M.strehl(1e-7)).mean()), 4))


def main():
    out = {"draws": N, "options": {}, "sheets": {}}
    for name in S.OPTIONS:
        r = run(name)
        mot = np.sqrt(sum(r["by_cause"][k] ** 2 for k in S.MOTION))
        out["options"][name] = dict(brief(r), motion_only_nm=q(mot, 1e9), by_cause_nm={k: q(v, 1e9) for k, v in r["by_cause"].items()},
                                    slope_mrad=q(r["slope"], 1e3), mount_share=q(r["share"]), loop_ms=q(r["loop"], 1e3))
    for sheet, build in (("collector", "as specified"), ("emitter", "as specified"), ("emitter", "built for it")):
        p = S.draw(N, 1, build); g = S.SHEETS[sheet]
        v, h = S.ringing(p, g["R"], g["kg"]), S.shape(p, g["R"], g["kg"])
        out["sheets"][f"{sheet}, {build}"] = dict(
            modes_mHz=[round(float(x) * 1e3, 2) for x in S.frequencies(np.median(p["tension"]), g["kg"], g["R"])], median_tension=float(np.median(p["tension"])),
            lowest_mode_mHz=q(2.4048 / (2 * np.pi * g["R"]) * v["c"], 1e3),
            settling_h=q(1 / (p["zeta"] * 2.4048 * v["c"] / g["R"]), 1 / 3600), vibration_mm=q(v["x"], 1e3), speed_mm_s=q(v["v"], 1e3),
            by_cause={k: dict(mm=q(u[0], 1e3), mm_s=q(u[1], 1e3)) for k, u in v["by_cause"].items()},
            vibration_slope_mrad=q(v["v"] / v["c"], 1e3), sag_mm=q(h["sag"], 1e3), sag_slope_mrad=q(h["sag_slope"], 1e3),
            wrinkle_slope_mrad=q(h["wrinkle"], 1e3), wrinkle_height_mm=q(h["wrinkle_height"], 1e3), taut_share=round(float(h["taut"].mean()), 3),
            wave_cutoff_Hz=q(S.lattice_cutoff(p["tension"], g["kg"], p["tile"])))
    four, five = "4 plus measured positions", "5 same, sheet built for it"
    out["drivers"] = {}
    for name in (four, five):
        p = S.draw(N, 1, S.OPTIONS[name]["build"]); r = run(name)
        rank = lambda y: sorted(((k, round(float(spearmanr(x, y).statistic), 2)) for k, x in p.items() if np.ptp(x) > 0), key=lambda z: -abs(z[1]))[:7]
        out["drivers"][name] = dict(path=rank(r["path"]), quality=rank(r["quality"]))
    sweep = {"metrology": (2e-5, 5e-5, 1e-4, 2e-4, 3e-4, 5e-4, 1e-3), "k_mount": (10, 100, 300, 1000, 3000, 10000), "D_link": (1e-4, 1e-2, 1e-1, 1), "D_tile": (0.03, 0.1, 0.3, 1, 10),
             "zeta": (1e-4, 1e-3, 1e-2, 3e-2), "ref_err": (5e-9, 1.5e-8, 3e-8, 5e-8), "stroke": (0.001, 0.002, 0.005, 0.01, 0.02, 0.04), "tilt_err": (1e-7, 1e-6, 3e-6, 5e-6),
             "tension": (0.3, 1, 3, 10, 30, 100), "cte": (1e-6, 5e-6, 2e-5), "make": (1e-5, 1e-4, 1e-3), "thrust": (0.1, 1, 10), "slip": (2e-5, 3e-4, 3e-3), "off_axis": (0.001, 0.005, 0.02), "set_tilt": (0.001, 0.005, 0.02), "steer_time": (0.001, 0.01, 0.1, 1.0), "tile": (0.03, 0.05, 0.1, 0.2)}
    out["one_at_a_time"] = {}
    for k, vals in sweep.items():
        out["one_at_a_time"][k] = {}
        for x in vals:
            out["one_at_a_time"][k][f"{x:g}"] = {tag: (lambda r: dict(p50_nm=round(float(np.median(r["path"])) * 1e9, 1), over_100nm=round(float((r["path"] > 1e-7).mean()), 3), quality_p50=round(float(np.median(r["quality"])), 3)))(run(nm, 2000, fixed={k: x}))
                                                 for tag, nm in (("as_specified", four), ("built_for_it", five))}
    out["loop_time"] = {f"{t:g} s": brief(run(five, 4000, loop=t)) for t in (1e-5, 1e-4, 1e-3, 1e-2)}
    # a loop that also tracks speed lags by acceleration * t^2 instead of speed * t
    p = S.draw(N, 1, "built for it"); v = S.ringing(p, 60.0, 1.5)
    out["lag_nm_simple_and_speed_tracking"] = {f"{t:g} s": dict(simple=q(v["v"] * t, 1e9), speed_tracking=q(v["a"] * t**2, 1e9)) for t in (1e-4, 1e-3, 1e-2)}
    worst = {k: {"dist": float(S.M.orbit()["dist"].max()), "lead": float(S.M.orbit()["lead"].max())} for k in (four, five)}
    out["worst_point_of_orbit"] = {k: brief(run(k, fixed=v)) for k, v in worst.items()}
    hard = dict(zeta=0.001, thrust=0.5, firings=200, arm=120, slip=3e-4, slips=100, joint_step=1.75e-4)
    out["all_disturbances_at_worst"] = {k: brief(run(k, 4000, fixed=hard)) for k in (four, five)}
    out["positions_not_measured"] = {"built for it": brief(run(five, measured=False)), "built for it, 0.5 ppm/K": brief(run(five, measured=False, fixed={"cte": 5e-7}))}
    out["stability"] = {f"{n} draws, seed {s}": brief(run(five, n, s)) for n, s in ((N // 2, 1), (N, 2), (2 * N, 3))}
    out["outage_share"] = {b: {k: q(v) for k, v in S.outage(S.draw(400, 1, b)).items()} for b in S.BUILD}
    out["shaking_harder"] = {f"{g:g}x": {tag: brief(run(nm, 4000, gain=g)) for tag, nm in (("as_specified", four), ("built_for_it", five))} for g in (3, 10, 30, 100)}
    # which change does the work? tension against stretch stiffness and thermal expansion of the sheet
    out["tension_and_links"] = {f"{T:g} N/m, {k:g} N/m stretch, {a * 1e6:g} ppm/K": brief(run(four, 4000, fixed=dict(tension=T, stretch=k, cte=a)))
                                for T in (0.5, 3, 10, 30) for k, a in ((9e4, 2e-5), (9e4, 2e-6), (1e4, 2e-5), (1e4, 2e-6))}
    out["one_change_from_specified"] = {k: brief(run(four, 4000, fixed=v)) for k, v in {
        "tension 10": dict(tension=10), "tension 30": dict(tension=30), "links 1e4": dict(stretch=1e4), "expansion 2 ppm": dict(cte=2e-6), "stroke 40 mrad": dict(stroke=0.04)}.items()}
    out["rim"] = {f"{T} N/m": S.rim(T) for T in (0.5, 10, 30)}
    out["wheel_jitter"] = S.wheel_jitter()
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps(out, indent=1) + "\n")
    return out


if __name__ == "__main__":
    o = main()
    print(json.dumps({k: v for k, v in o.items() if k not in ("one_at_a_time",)}, indent=1))
    for k, v in o["one_at_a_time"].items():
        print(k, {a: (b["as_specified"], b["built_for_it"]) for a, b in v.items()})
