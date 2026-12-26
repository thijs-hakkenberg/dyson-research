"""Runs A-054 to A-057 and writes results.json in the four data folders. Under a minute."""
import json
from pathlib import Path
import numpy as np
from scipy.stats import spearmanr
import growth_history_model as G
import machine_list_model as L
import own_growth_model as W
import sun_facing_model as S

D = Path(__file__).parent.parent / "data"
q = lambda x: [float(f"{v:.3g}") for v in np.percentile(x, [10, 50, 90])]


def save(folder, r):
    (D / folder / "results.json").write_text(json.dumps(r, indent=1))
    print("==", folder); print(json.dumps(r))


def history():
    r = {}
    for span in (5, 10, 20):
        rows = G.windows(span)
        for fast in (0.05, 0.03):
            r[f"{span} years, output over {fast:.0%} a year"] = dict(all=G.burden(rows, fast), same_use_of_capacity=G.burden(G.same_use(rows, span), fast), corrected_for_use=G.burden(G.corrected(rows, span), fast),
                                                                     with_computers=G.burden(G.windows(span, skip=()), fast), gross_stock=G.burden(G.windows(span, 15), fast))
    r["slope, 10 years, corrected"] = G.slope(G.corrected(G.windows(10), 10))
    r["fastest growth of machines, 5 years"] = max((float(k), n, a) for n, a, g, k in G.windows(5, skip=()))
    r["war"] = {f"{a}-1944": G.war(a) for a in (1939, 1940, 1941)}
    r["war without the plants of the state"] = G.war(state=False)
    save("growth-history", r)


def robots():
    x = L.robot_dollars()
    rng = np.random.default_rng(5)
    life, delay = rng.triangular(10, 15, 20, 1500), rng.triangular(0.5, 1, 2, 1500)
    K = np.array([W.years_of_stock(2017, l, r)[0] for l, r in zip(life, x)])
    T = W.doubling(K, 1 / life, delay)
    one = lambda r: round(float(W.doubling(W.years_of_stock(robot=r)[0], 1 / 15, 1.0)), 2)
    save("robots-per-job", dict(robot_dollars_per_dollar_of_pay=q(x), above_5=float((x > 5).mean()), below_half=float((x < 0.5).mean()), doubling_years=q(T),
                                doubling_by_robot_dollars={str(r): one(r) for r in (0.0, 0.15, 0.5, 0.75, 1.0, 1.5, 3.0, 5.0)}))


def machines():
    out, r, raw = L.draws()
    mid = {k: float(np.median(v)) for k, v in out.items()}
    tot = sum(mid.values())
    P = sum(v for k, v in mid.items() if L.STEPS[k][0] != "A") / tot
    _, r2, _ = L.draws(seed=99)
    save("factory-machine-list", dict(output_kg_per_kg_a_year=q(r), below_0_5=float((r < 0.5).mean()), above_0_75=float((r > 0.75).mean()), standing_t_per_t=mid, share_of_lines_with_a_source=round(P, 2),
                                      machining_kg_per_kg_a_year=q(1 / out["machining and assembly"]), each_machine_tool_makes_a_year=L.MAZAK["made"] / L.MAZAK["machines"],
                                      decides={k: round(float(spearmanr(v, r)[0]), 2) for k, v in out.items()}, other_seed=q(r2),
                                      attacks={"refining 1.3 t per t": q(1 / (1 / r - out["refining rock to metal and glass"] * 1.5 + 1.3 * 1.5)), "all assumed lines three times": q(1 / ((raw + 2 * sum(v for k, v in out.items() if L.STEPS[k][0] == "A")) * 1.5)),
                                               "every line twice": q(r / 2)}))


def sun():
    r = {"boom": {b: dict(slowest_turn_caught_h=round(2 * np.pi / S.catches(b)[0] / 3600, 1), swing_h=round(S.catches(b)[1], 1), extra_mass=round(b * 0.5 / 11700, 4)) for b in (10, 20, 30, 50)}}
    r["swing"] = {}
    for a in (5, 10, 15, 20, 30, 45, 90):
        lost = 1 - S.push_kept(np.radians(a))
        d = S.dead(lost, 11_700)
        r["swing"][a] = dict(push_lost=round(lost, 4), speed_m_s=round(float(d["speed_m_s"]), 1), days_at_1_percent=round(float(d["days"])))
    w = lambda deg: 2 * np.pi / (np.radians(deg) * 2 * np.pi / (S.catches(20)[1] * 3600)) / 3600
    r["turn_time_h_that_gives_a_swing_of"] = {a: round(float(w(a))) for a in (5, 10, 14, 20, 30)}
    r["tumbling"] = {m: {k: round(float(v), 1) for k, v in S.dead(1.0, m).items()} for m in (11_700, 31_400)}
    r["unequal_push"] = {p: {k: round(float(v), 1) for k, v in S.dead(p, 11_700).items()} for p in (0.05, 0.02, 0.01, 0.001)}
    r["force_to_hold"] = {m: {k: float(f"{v:.3g}") for k, v in S.hold_force(m).items()} for m in (11_700, 31_400)}
    r["authority"] = {31_400: S.AUTHORITY, 11_700: S.AUTHORITY * 31_400 / 11_700}
    save("fail-facing-sun", r)


if __name__ == "__main__":
    history(); robots(); machines(); sun()
