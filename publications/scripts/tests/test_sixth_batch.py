import numpy as np
import pytest
import growth_history_model as G
import machine_list_model as L
import sun_facing_model as S


def test_war_figures():
    w = G.war()
    assert w["output"] == pytest.approx(219.2 / 102.7, rel=0.12)       # Field's index for manufacturing, seen in a search result
    assert w["machines"] == pytest.approx(175.3 / 104.4, rel=0.08)


def test_burden_is_one_when_stock_follows_output():
    rows = [("333", 1980, 0.06, 0.06), ("332", 1980, 0.08, 0.08), ("332", 1981, 0.01, 0.09)]
    assert G.burden(rows)["burden"] == [1.0, 1.0, 1.0] and G.burden(rows)["windows"] == 2


def test_mazak_by_hand():
    out, r, _ = L.draws(4000)
    assert np.median(out["machining and assembly"]) == pytest.approx((60 * 12 + 45) / 15000 * 1.7, rel=0.25)
    assert np.percentile(r, 10) < np.median(r)


def test_robot_dollars_by_hand():
    assert np.median(L.robot_dollars()) == pytest.approx(66e3 * 3.5 / 3.3 / 78e3, rel=0.1)


def test_sail_turns_to_the_sun():
    assert S.torque(0.3, 20) < 0 < S.torque(-0.3, 20) and S.torque(2.5, 20) < 0
    assert S.PRESSURE * S.AREA == pytest.approx(0.346, rel=0.01)


def test_catch_limit_flown():
    """Second method: start facing the Sun with a spin just below and just above the limit."""
    m, d, I = S.body(20)
    k, w0 = S.PRESSURE * S.AREA * d / I, S.catches(20)[0]
    for f, caught in ((0.97, True), (1.03, False)):
        th, w, dt = 0.0, f * w0, 20.0
        for _ in range(20000):
            w += -0.5 * dt * k * abs(np.cos(th)) * np.sin(th); th += dt * w; w += -0.5 * dt * k * abs(np.cos(th)) * np.sin(th)
            if abs(th) > np.pi:
                break
        assert bool(abs(th) <= np.pi) == caught


def test_lost_push_of_a_small_swing():
    a = np.radians(10)
    assert 1 - S.push_kept(a) == pytest.approx(a**2 / 4, rel=0.05)      # mean of 1 - cos over a sine swing
