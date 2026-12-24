import numpy as np
import pytest

import development_shares as D
import node_evidence_model as N
import phase1_start_model as P


@pytest.fixture(scope="module")
def d():
    return N.draw(3000, 3)


def modes(**kw):
    """Most likely durations, nothing fails, 0B does not go ahead."""
    fix = {k: v[1] for k, v in P.INPUT.items() if k not in N.SHARES}
    e = N.draw(2, **fix, **{k: v[1] for k, v in {**N.SHARES, **N.NEW}.items()}, **kw)
    e["u"] = {k: np.full(2, 0.999) for k in e["u"]}
    g = P.draw(2, slips=False, growth=None, **{k: v[1] for k, v in P.INPUT.items()})
    for k in P.SLIPS:
        e["p"][k] = g["p"][k]
    return e


@pytest.mark.parametrize("dev,gate,early", [("free", "kdp", "all"), ("kdp", "kdp", "safe"), ("free", "evidence", "all"), ("evidence", "evidence", "safe")])
def test_reproduces_the_earlier_model(d, dev, gate, early):
    """All releases on one gate and the old rework rule give the dates of phase1_start_model."""
    if gate == "evidence":                               # old model spreads rework as a design step; compare without it
        e = {**d, "p": {**d["p"], "p_node": 0 * d["p"]["p_node"], "immature": 0 * d["p"]["immature"], "p_change": 0 * d["p"]["p_change"]}}
    else:
        e = d
    z = P.phase0(e)
    a = P.phase1(e, z, 4.0, early, "kdp" if gate == "kdp" else "ready")
    b = N.phase1(e, z, 4.0, dev, gate, gate, gate, gate, old_rework=True)
    for k in ("node", "first", "end"):
        assert np.allclose(a[k], b[k], atol=1e-5), k


def test_dates_by_hand():
    e = modes()
    z = N.phase0(e)
    assert z["kdp"][0] == pytest.approx(10.35)           # test_phase1_start.py
    assert z["ready"][0] == pytest.approx(6.5)           # 3 + 3.5
    r = {k: N.phase1(e, z, 4.0, **o) for k, o in N.OPTIONS.items()}
    W, H, H2, E1, E2, E3, F, S, T = N.NAMES
    # node design ends 8, build 2: node 10; control 4 + 3 + 4 = 11; batch 12
    assert r[W]["node"][0] == pytest.approx(12.35)
    assert r[E1]["node"][0] == pytest.approx(10)
    assert r[H]["node"][0] == pytest.approx(10.35)
    # tugs: development 6.5 to 9.5, fleet from the gate 12.35 or at once 11.5
    assert r[E1]["first"][0] == pytest.approx(12.35 + 4)
    assert r[E2]["first"][0] == pytest.approx(12 + 4)
    # tugs built by 11.5, flown at once because the gate (10.35) is past
    assert r[H2]["first"][0] == pytest.approx(12.35 - 0 + 4 - 0.35)
    # drivers from the gate: max(9, 10.35) + 3 = 13.35
    assert r[E2]["end"][0] == pytest.approx(16 + 9.5)
    assert r[W]["end"][0] == pytest.approx(12.35 + 1 + 4 + 9.5)


def test_money_is_conserved(d):
    for o in N.OPTIONS.values():
        r = N.run(d, **o)
        assert r["o"]["end"].max() < P.YEARS
        assert np.allclose(r["y"].sum(0), sum(a[3] for a in r["z"]["acts"] + r["o"]["acts"]))
        assert min(a[3].min() for a in r["o"]["acts"]) >= 0


def test_total_differs_only_by_named_waste(d):
    a, b = (N.measures(N.run(d, **N.OPTIONS[k])) for k in (N.NAMES[4], N.NAMES[0]))
    core = d["p"]["core"] * (a["end"] - b["end"])
    assert np.allclose(a["total"] - b["total"], a["waste"] - b["waste"] + core, atol=1e-6)


def test_releases_hold(d):
    z = N.phase0(d)
    for k, o in N.OPTIONS.items():
        r = N.phase1(d, z, **o)
        t = dict(kdp=z["gate"], evidence=r["evidence"], free=-np.inf)
        assert (r["node"] >= t[o["launch"]] - 1e-9).all(), k
        assert (r["fleet"] - d["p"]["tug_fleet"] >= t[o["tugs"]] - 1e-9).all(), k


def test_without_mistakes_an_earlier_release_never_ends_later(d):
    q = {**d, "p": {**d["p"], **{k: 0 * d["p"][k] for k in ("p_change", "p_wrong", "immature")}}}
    e = [N.run(q, **N.OPTIONS[N.NAMES[i]])["o"]["end"] for i in (0, 1, 2, 4, 5)]
    assert all((b <= a + 1e-5).all() for a, b in zip(e, e[1:]))


def test_later_stop_only_adds_0B(d):
    a, b = N.phase0(d, sunset=15.0), N.phase0(d, sunset=20.0)
    assert (b["go"] >= a["go"]).all() and P.SUNSET == 15.0


def test_turning_chance():
    b = dict(end=np.array([30.0]), total=np.array([100.0]), at_risk=np.array([10.0]), scar=np.zeros(1))
    m = dict(end=np.array([28.0]), total=np.array([101.0]), at_risk=np.array([25.0]), scar=np.zeros(1))
    assert N.turning_chance(m, b, 3.0) == pytest.approx(5 / 20)          # 2 years at 3, less 1; 15 more at risk
    assert N.turning_chance(m, b, 0.4) == 0


def test_shares_by_hand():
    s = D.nasa_shares()["Mars 2020"]
    assert s["formulation"] == pytest.approx(397.6 / 2433.8)
    assert D.series(1) == 1 and D.series(2) == pytest.approx(1.85)
    assert D.cer_share(1000, 1) == pytest.approx(6.145 * 1000**0.55 / (6.145 * 1000**0.55 + 0.6977 * 1000**0.662))
    assert D.military_shares(40)["GPS II"] == pytest.approx(2354.3 / 6637.7)
