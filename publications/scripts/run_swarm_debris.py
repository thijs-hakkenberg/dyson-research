"""Runs A-038 (debris after a hit, allowed rate of hits, cluster faults) and writes publications/data/swarm-debris/results.json.
usage: run_swarm_debris.py speed | near | second | check   (each 1-2 min)
       run_swarm_debris.py group <0-6>                  (each 1-2 min: four safe states, three attacks)
       run_swarm_debris.py finish                       (joins them; ~1 min)"""
import json
import sys
from pathlib import Path
import numpy as np
import steering_swarm_model as S
import swarm_debris_model as M

OUT = Path(__file__).parent.parent / "data" / "swarm-debris"
A024 = OUT.parent / "steering-swarm" / "parts"
KM = [1, 2, 5, 15, 25, 50]
D = [1000.0 * k for k in KM]
UNITS = {"100,000": 1e5, "630,000": 6.3e5, "10 million": 1e7}
SETS, GROUP_SETS = 64, 32
MARKS = (0.25, 1, 2, 3, 6, 10, 30)
P = S.draw(SETS, 3)                                  # the 64 input sets of A-024
K = S.accelerations(P, S.UNITS["reference"])
Q = M.draw(SETS)
at = lambda t, s: {a: b[s] for a, b in t.items()}
# the value nearest to P10, P50 and P90; None: the chain does not end
band = lambda x: [float("%.3g" % v) if np.isfinite(v) else None for v in np.percentile(x, [10, 50, 90], method="nearest")]
save = lambda name, x: ((OUT / "parts").mkdir(parents=True, exist_ok=True), (OUT / "parts" / f"{name}.json").write_text(json.dumps(x)))
load = lambda name: json.loads((OUT / "parts" / f"{name}.json").read_text())

GROUPS = [dict(state=s) for s in M.STATES] + [dict(state=M.STATES[3], mix=0.1), dict(state=M.STATES[3], pointing=10.0), dict(state=M.STATES[2], layout="block")]
NAMES = list(M.STATES) + ["edge-on, but 10% tumble", "edge-on, pointing error 10 degrees", "facing the Sun, laser off, block of units"]


def speed():
    c = M.contact_speed(sets=SETS, n=3000, spacings=D)
    save("speed", {k: dict(contacts=len(c[d]), ms=band(c[d])) for k, d in zip(KM, D)})


def near():
    """Neighbours struck by one loose piece, per input set: at contact speed, and again at 30 m/s; the larger counts."""
    v = load("speed"); out = {}
    for k, d in zip(KM, D):
        slow = v[str(k)]["ms"][1]
        out[k] = [[[M.piece_near(at(P, s), at(Q, s), at(K, s), d, size, layer=(j == 3), speed=u, n=600, seed=s) for j, size in enumerate((10.0, 1.0, 0.1, 1.0))] for u in (slow, 30.0)] for s in range(SETS)]
    save("near", out)


def second():
    v = load("speed"); out = {}
    for layout in ("sheet", "block"):
        for k, d in zip(KM, D):
            a, b = M.second_hit(d, v[str(k)]["ms"][1], sets=SETS, n=1500 if layout == "sheet" else 500, layout=layout)
            out[f"{layout} {k}"] = [a.tolist(), b.tolist()]
    save("second", out)


def group(i):
    g = dict(GROUPS[i]); state = g.pop("state")
    save(f"group{i}", [M.group_struck(D[1:], state, at(P, s), at(K, s), marks=MARKS, seed=s, **g).tolist() for s in range(GROUP_SETS)])


def chain(v, piece, second, layout="sheet", dodge=True, years=100, scale=1.0, height=None, harm=None, weak=None, fast=1.0):
    """Multiplication factor, hits and units stopped after one contact, per spacing, swarm size and input set."""
    q = dict(Q)
    for name, x in (("height_km", height), ("harm_J", harm), ("weak_m", weak)):
        if x is not None:
            q[name] = np.full(SETS, x)
    f, h, big, stop = (np.zeros((len(KM), len(UNITS), SETS)) for _ in range(4))
    for a, k in enumerate(KM):
        u = v[str(k)]["ms"][1] * fast
        for b, units in enumerate(UNITS.values()):
            for s in range(SETS):
                whole = second[f"{layout} {k}"][1 if dodge else 0][s]
                n = [whole, *np.max(piece[str(k)][s], 0)]
                T, hit, _ = M.table(at(P, s), at(q, s), at(K, s), D[a], units, years, n, u, scale)
                first = M.first_products(at(P, s), at(q, s), at(K, s), u, scale)
                f[a, b, s] = M.factor(T)
                new = T - np.diag(hit)                                         # the object that hits is not a new one
                total = first + (np.linalg.solve(np.eye(5) - new, new @ first) if M.factor(new) < 1 else np.full(5, np.inf))
                h[a, b, s] = hit @ total; big[a, b, s] = hit[:2] @ total[:2]
                stop[a, b, s] = total[0] - 1                                 # without the unit that had failed already
    return f, h, big, stop


def fmt(x):
    return {k: {n: band(x[a, b]) for b, n in enumerate(UNITS)} for a, k in enumerate(KM)}


def critical_units(piece, v, second, years, k=25):
    """Swarm size at which the factor reaches 1, spacing 25 km."""
    out = []
    for s in range(SETS):
        lo, hi = 5.0, 16.0
        for _ in range(30):
            mid = (lo + hi) / 2
            T = M.table(at(P, s), at(Q, s), at(K, s), k * 1e3, 10**mid, years, [second[f"sheet {k}"][1][s], *np.max(piece[str(k)][s], 0)], v[str(k)]["ms"][1])[0]
            lo, hi = (mid, hi) if M.factor(T) < 1 else (lo, mid)
        out.append(10**hi)
    return band(out)


def check():
    """Half the time step, and how far a cluster spreads. 16 input sets."""
    out = {"struck_by_day_steps_300_600": {}, "piece_steps_400_800": {}, "spread_km_after_3_and_6_days": {}}
    for st in (M.STATES[0], M.STATES[2]):
        out["struck_by_day_steps_300_600"][st] = [np.mean([M.group_struck([2e3, 5e3], st, at(P, s), at(K, s), marks=(3, 6), seed=s, steps=n) for s in range(16)], 0).round(5).tolist() for n in (300, 600)]
    for d in (2e3, 25e3):
        out["piece_steps_400_800"][d] = [float("%.3g" % np.mean([M.piece_near(at(P, s), at(Q, s), at(K, s), d, 1.0, speed=0.3, n=2000, seed=s, steps=n) for s in range(32)])) for n in (400, 800)]
    for st in M.STATES:
        x = []
        for s in range(32):
            t, p = M.group_paths(at(P, s), at(K, s), st, 200, np.random.default_rng(s))
            x.append([np.median(np.linalg.norm(p[np.searchsorted(t, m * S.DAY), :, :100] - p[np.searchsorted(t, m * S.DAY), :, 100:], axis=0)) / 1e3 for m in (3, 6)])
        out["spread_km_after_3_and_6_days"][st] = [float("%.2g" % q) for q in np.median(x, 0)]
    save("check", out)


def fast_hits(piece):
    """Upper bounds: a fast object through the film, or a tank that bursts. film: m2 in its path; else J released."""
    cases = {"servicer, 230 kg at 350 m/s": (9.0, 350.0, None), "meteoroid of 100 g at 24 km/s": (0.0028, 24e3, None), "meteoroid of 1 kg at 24 km/s": (0.013, 24e3, None), "xenon tank bursts, 0.3 MJ": (None, None, 3e5)}
    out = {}
    for name, (area, u, joule) in cases.items():
        n, further, stop = [], {2: [], 25: []}, {2: [], 25: []}
        for s in range(SETS):
            one, q, ks = at(P, s), at(Q, s), at(K, s)
            made = M.freed(joule if joule else one["film_kg"] * area * u * u, q); made[0] = 1.0
            n.append(made)
            for k in further:
                T, hit, _ = M.table(one, q, ks, k * 1e3, 1e7, 100, [0.0, *piece[str(k)][s][1]], 30.0)
                further[k].append(hit @ made); stop[k].append((T - np.diag(hit))[0] @ made)
        out[name] = dict(pieces_10_1_01_layer=[band(np.array(n)[:, j]) for j in range(1, 5)], further_hits_100yr_10M={k: band(x) for k, x in further.items()}, units_stopped_100yr_10M={k: band(x) for k, x in stop.items()})
    return out


def finish():
    v, piece, second = load("speed"), load("near"), load("second")
    r = {"contact_speed": v, "energy_J_per_kg_p10_p50_p90": {k: [float("%.2g" % (0.5 * x * x)) for x in v[str(k)]["ms"]] for k in KM}, "breakup_J_per_kg": M.BREAKUP}
    r["near"] = {k: dict(whole_nobody_reacts=float(np.mean(second[f"sheet {k}"][0])), whole_neighbours_react=float(np.mean(second[f"sheet {k}"][1])),
                         pieces_10_1_01_layer=[float("%.2g" % x) for x in np.max(piece[str(k)], 1).mean(0)]) for k in KM}
    r["far_per_year_25km"] = {n: [band([M.far_rate(u, Q["height_km"][s], M.SIZE[j], 25e3) for s in range(SETS)]) for j in (0, 1)] for n, u in UNITS.items()}
    r["far_speed_ms"] = {n: band([M.far_speed(at(P, s), at(Q, s), at(K, s), *a) for s in range(SETS)]) for n, a in {"whole unit": (False, True), "film": (False, False), "layer": (True, False)}.items()}
    r["pieces_of_first_hit"] = {k: [band([M.first_products(at(P, s), at(Q, s), at(K, s), v[str(k)]["ms"][1])[j] for s in range(SETS)]) for j in range(5)] for k in KM}
    f, h, big, stop = chain(v, piece, second)
    r["factor"], r["hits_after_one_contact_100yr"], r["hits_by_units_and_10m_pieces_100yr"], r["other_units_stopped_100yr"] = fmt(f), fmt(h), fmt(big), fmt(stop)
    r["factor_max"] = float(f.max())
    attacks = {"nobody reacts": dict(dodge=False), "block": dict(layout="block"), "block, nobody reacts": dict(layout="block", dodge=False), "300 years": dict(years=300),
               "pieces x 100": dict(scale=100.0), "pieces stay within 300 km": dict(height=300.0), "contact 10 x faster": dict(fast=10.0), "any touch of the bus stops a unit, 10 J": dict(harm=10.0, weak=60.0),
               "all of these except layout and reaction": dict(years=300, scale=100.0, height=300.0, fast=10.0, harm=10.0, weak=60.0)}
    r["attacks"] = {}
    for name, kw in attacks.items():
        g, hh, _, st = chain(v, piece, second, **kw)
        r["attacks"][name] = {k: {n: dict(factor=band(g[a, b]), share_above_1=float((g[a, b] >= 1).mean()), stopped=band(st[a, b])) for b, n in enumerate(UNITS)} for a, k in enumerate(KM)}
    r["swarm_size_for_factor_1_at_25km"] = {y: critical_units(piece, v, second, y) for y in (30, 100, 300)}

    # balance over 300 years, first hits at 1e-4 a year
    r["balance_25km"] = {}
    for name, kw in {"removed in 1 year": dict(remove_yr=1.0), "removed in 10 years": dict(remove_yr=10.0), "never removed": {}, "never removed, worn units left behind too": dict(dump_retired=True)}.items():
        r["balance_25km"][name] = {}
        for n, u in UNITS.items():
            x = np.array([M.balance(at(P, s), at(Q, s), at(K, s), 25e3, u, 1e-4, v["25"]["ms"][1], **kw) for s in range(SETS)])
            r["balance_25km"][name][n] = {y: dict(zip(("hits_by_derelicts", "hits_by_10m", "hits_by_smaller", "units_stopped", "derelicts_per_unit"), [band(x[:, 2 * y - 1, j]) for j in range(5)])) for y in (30, 100, 300)}
    r["meteoroids_per_unit_year"] = {f"heavier than {m} g": float("%.3g" % M.meteoroid_hits(m)) for m in (1e-3, 1.0, 100.0, 1000.0)}

    r["fast_hits"] = fast_hits(piece)
    r["checks"] = load("check")

    # allowed rate
    base = P["fail_rate"] + 1 / Q["life"]
    lost = stop[KM.index(25), 2]
    r["normal_replacement_per_year"] = band(base)
    allowed = {share: share * base / lost for share in (0.001, 0.01, 0.1)}
    r["allowed_first_hits"] = {str(k): band(x) for k, x in allowed.items()}
    single = np.array(sum((json.loads((A024 / f"part{i}.json").read_text())["sheet"]["yearly"]["best"] for i in range(32)), []))
    nodge = np.array(sum((json.loads((A024 / f"part{i}.json").read_text())["sheet"]["yearly"]["none"] for i in range(32)), []))
    grid = [1000.0 * k for k in [1, 1.5, 2, 3, 5, 7.5, 10, 15, 20, 30, 50, 100]]
    near_pct = lambda y: [float("%.3g" % q) for q in np.percentile(y, [10, 50, 90], method="nearest")]
    r["spacing_km_single_failures"] = {str(k): dict(neighbours_react=near_pct([S.spacing_for(grid, single[s], x[s]) / 1e3 for s in range(SETS)]),
                                                     nobody_reacts=near_pct([S.spacing_for(grid, nodge[s], x[s]) / 1e3 for s in range(SETS)])) for k, x in allowed.items()}

    # cluster faults
    G = {n: np.array(load(f"group{i}")) for i, n in enumerate(NAMES)}                       # sets, spacing, day
    r["struck_per_unit"] = {n: {k: [float("%.2g" % x) for x in g[:, a].mean(0)] for a, k in enumerate(KM[1:])} for n, g in G.items()}
    r["struck_days"] = list(MARKS)
    rng = np.random.default_rng(38); m = 40
    ev = {}
    for name, (rate, hours, _) in M.FAULTS.items():
        ev[name] = (M.tri(rng.random((GROUP_SETS, m)), *rate, True), M.tri(rng.random((GROUP_SETS, m)), *hours, True) / 24)
    shared = M.tri(rng.random((GROUP_SETS, m)), *M.SHARED[:3], True); wave = rng.uniform(0.01, 0.05, (GROUP_SETS, m))
    chance = lambda state, a, T: np.array([np.interp(T[s], (0, *MARKS), (0, *G[state][s, a])) for s in range(GROUP_SETS)])
    one_by_one = np.array([[np.exp(np.interp(np.log(d), np.log(grid), np.log(np.maximum(single[s] / P["fail_rate"][s], 1e-12)))) for d in D[1:]] for s in range(GROUP_SETS)])
    cases = {"no measures, units tumble": ("tumbling", False, False), "units keep facing the Sun": (M.STATES[2], False, False), "units turn edge-on": (M.STATES[3], False, False),
             "staggered updates only": ("tumbling", True, False), "separate watchdog only": ("tumbling", False, True), "all three (10% fail to turn edge-on)": (NAMES[4], True, True)}
    tot = {}
    r["faults_per_unit_year"] = {}
    for c, (state, stagger, dog) in cases.items():
        rows = {}; total = np.zeros((GROUP_SETS, m, len(KM) - 1))
        for name, (rate, T) in ev.items():
            y = np.stack([rate * chance(state, a, T) * (shared if dog else 1) for a in range(len(KM) - 1)], -1)
            if stagger and name == "bad software update":                    # few units at a time: the others can still get out of the way
                y = (rate * wave)[..., None] * one_by_one[:, None, :]
            rows[name] = dict(mean=[float("%.2g" % q) for q in y.mean((0, 1))]); total += y
        rows["total"] = dict(mean=[float("%.2g" % q) for q in total.mean((0, 1))], p10_p50_p90=[band(total[..., a]) for a in range(len(KM) - 1)])
        tot[c] = total; r["faults_per_unit_year"][c] = rows
    r["spacing_km_with_cluster_faults"] = {}
    for c, total in tot.items():
        y = total.mean(1) + np.array([[np.exp(np.interp(np.log(d), np.log(grid), np.log(np.maximum(single[s], 1e-12)))) for d in D[1:]] for s in range(GROUP_SETS)])
        r["spacing_km_with_cluster_faults"][c] = {str(k): dict(p10_p50_p90=near_pct([S.spacing_for(D[1:], y[s], x[s]) / 1e3 for s in range(GROUP_SETS)]),
                                                        of_the_mean=round(S.spacing_for(D[1:], y.mean(0), float(np.median(x))) / 1e3, 1), share_ok_at_25km=float((y[:, 3] <= x[:GROUP_SETS]).mean())) for k, x in allowed.items()}
    # hardest case: every cluster loses control for 6 days once a year, no measures
    i6 = MARKS.index(6); i30 = MARKS.index(30)
    r["one_outage_a_year"] = {f"{c}, {n} days": {str(k): round(S.spacing_for(D[1:], np.maximum(G[c][:, :, i].mean(0), 1e-9), float(np.median(x))) / 1e3, 1) for k, x in allowed.items()}
                              for c in (NAMES[0], NAMES[2], NAMES[3]) for n, i in ((6, i6), (30, i30))}
    r["allowed_in_two_halves"] = [float("%.3g" % np.median(allowed[0.01][a])) for a in (slice(0, 32), slice(32, 64))]
    # one event, whole cluster of 100: units struck
    r["units_struck_per_event_of_3_days"] = {c: {k: float("%.2g" % (100 * G[c][:, a, MARKS.index(3)].mean())) for a, k in enumerate(KM[1:])} for c in NAMES}
    rk = lambda z: np.argsort(np.argsort(z)).astype(float)
    lam = allowed[0.01]
    r["influence_on_allowed_rate"] = {k: round(float(np.corrcoef(rk(x), rk(lam))[0, 1]), 2) for k, x in {**P, **Q}.items() if abs(np.corrcoef(rk(x), rk(lam))[0, 1]) > 0.25}
    r["influence_on_factor_25km_10M"] = {k: round(float(np.corrcoef(rk(x), rk(f[4, 2]))[0, 1]), 2) for k, x in {**P, **Q}.items() if abs(np.corrcoef(rk(x), rk(f[4, 2]))[0, 1]) > 0.25}
    r["inputs"] = {k: list(x) for k, x in M.INPUT.items()} | {"faults": {k: [list(a), list(b), c] for k, (a, b, c) in M.FAULTS.items()}, "watchdog": list(M.SHARED)}
    (OUT / "results.json").write_text(json.dumps(r, indent=1, default=float) + "\n")
    print(OUT / "results.json")


if __name__ == "__main__":
    dict(speed=speed, near=near, second=second, check=check, finish=finish, group=lambda: group(int(sys.argv[2])))[sys.argv[1]]()
