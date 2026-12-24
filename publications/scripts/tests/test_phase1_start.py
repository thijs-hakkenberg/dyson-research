import numpy as np
import pytest

import phase1_start_model as P


def modes():
    """One draw at the most likely durations: no slips, nothing fails, 0B passes."""
    d = P.draw(2, slips=False, growth=None, **{k: v[1] for k, v in P.INPUT.items()})
    d["u"] = {k: np.full(2, 0.999) for k in P.CHANCES}
    d["u"]["econ"] = np.zeros(2)
    return d


@pytest.fixture(scope="module")
def d():
    return P.draw(3000, 3)


def test_dates_by_hand():
    d = modes()
    z = P.phase0(d)
    # scouts 1.5+3.5+2 = 7; pathfinder 3+4 = 7, then 0.5+1.75+0.6; review 0.5
    assert z["target"][0] == pytest.approx(7.0)
    assert z["kdp"][0] == pytest.approx(7 + 2.85 + 0.5)
    assert z["end0"][0] == pytest.approx(10.35 + 5)
    # start at the gate: collector 3, control 4, batch 1, first hundred 4, the rest 9.5
    assert P.run(d, P.KDP)["o"]["end"][0] == pytest.approx(10.35 + 21.5)
    assert P.run(d, P.START0)["o"]["end"][0] == pytest.approx(15.35 + 21.5)
    # year 4, everything early: control ends 4+3+4 = 11, node 10.35+2 = 12.35 leads
    assert P.run(d, 4.0, "all")["o"]["end"][0] == pytest.approx(12.35 + 1 + 4 + 9.5)


def test_smaller_0a_shifts_only_what_waits():
    d = modes()
    assert P.phase0(d, True)["kdp"][0] == pytest.approx(10.35 + 1.5)
    d["u"]["econ"] = np.full(2, 0.999)
    d["u"]["desk"] = np.zeros(2)
    z = P.phase0(d, True)
    assert z["stop"].all() and z["kdp"][0] == pytest.approx(3 + 3.5 + 0.5)
    assert not any(x[3].any() for x in z["acts"] if x[0].startswith("pathfinder") or "0B-only" in x[0])


def test_money_is_conserved(d):
    for k, v in P.OPTIONS.items():
        for small in (False, True):
            r = P.run(d, small=small, **v)
            assert r["o"]["end"].max() < P.YEARS
            assert np.allclose(r["y"].sum(0), sum(a[3] for a in r["z"]["acts"] + r["o"]["acts"])), k
            assert (r["y"] >= -1e-9).all()


def test_total_differs_only_by_waste_and_core(d):
    a, b = (P.measures(P.run(d, **P.OPTIONS[k]), d) for k in ("B1 year 4, design and pilot", "C at KDP-0B"))
    core = d["p"]["core"] * (a["end"] - b["end"])
    assert np.allclose(a["total"] - b["total"], a["held"] + a["rework"] - b["held"] - b["rework"] + core)


def test_no_node_hardware_before_the_gate(d):
    for v in P.OPTIONS.values():
        r = P.run(d, **v)
        for name, s, e, x in r["o"]["acts"]:
            if name in ("node build", "tug fleet", "lunar build", "first 100 collectors"):
                assert (s >= r["o"]["gate"] - 1e-9).all()


def test_later_start_never_ends_earlier(d):
    for early in ("safe", "all"):
        e = [P.run(d, float(s), early)["o"]["end"] for s in (0, 4, 8, 12, 16)]
        # route rework is the one reason to wait; without it the order is strict
        q = {**d, "p": {**d["p"], "p_route": 0 * d["p"]["p_route"], "p_node": 0 * d["p"]["p_node"]}}
        e = [P.run(q, float(s), early)["o"]["end"] for s in (0, 4, 8, 12, 16)]
        assert all((b >= a - 1e-9).all() for a, b in zip(e, e[1:]))


def test_same_draws_give_the_same_phase_0(d):
    assert np.array_equal(P.phase0(d)["kdp"], P.phase0(d)["kdp"])
    assert np.allclose(P.run(d, 4.0, "all")["y0"], P.run(d, P.KDP)["y0"])


def test_slips_match_the_published_sample():
    a, b = P.draw(60_000, 5), P.draw(60_000, 5, slips=False)
    g = a["p"]["collector"] / b["p"]["collector"] - 1
    assert np.median(g) == pytest.approx(0.161, abs=0.005)
    assert g.mean() == pytest.approx(0.215, abs=0.02)            # the cap at 84% trims the mean a little
    assert g.min() >= 0 and g.max() <= 0.842 + 1e-9


def test_cap_and_present_value():
    y = np.array([[3.0], [1.0], [0.0]])
    assert P.capped_end(y, 100, [2.0])[0] == 2.0
    assert P.capped_end(y, 1, [2.0])[0] == pytest.approx(4.0)    # 4 units at 1 a year
    assert P.pv(y, 0.0)[0] == 4.0 and P.pv(y, 0.02)[0] < 4.0
