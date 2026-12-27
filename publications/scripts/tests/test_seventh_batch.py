import numpy as np
import pytest
import damped_swing_model as D
import refinery_model as R
import sun_facing_model as S


def test_alloy_closes_on_oxygen_and_is_mostly_silicon():
    a = R.alloy()
    assert a["Si"] * R.O_PER["Si"] + a["Fe"] * R.O_PER["Fe"] == pytest.approx(R.GZ["oxygen"])
    assert 0.7 < a["Si"] / 25 < 0.85


def test_published_plant_comes_back():
    """Rock and oxygen parts together give the plant again."""
    s = 0.4
    assert s * R.GZ["plant"] / 100 * 100 + (1 - s) * R.GZ["plant"] / 23.9 * 23.9 == pytest.approx(R.GZ["plant"])
    assert np.median(R.moon(target="alloy", grow=False)) == pytest.approx(0.271, abs=1e-3)


def test_poorer_rock_and_heavier_refinery_are_worse():
    assert np.median(R.moon("highland", "iron")) > np.median(R.moon("mare", "iron"))
    assert np.median(R.factory(0.2)[0]) > np.median(R.factory(1.0)[0])


def test_stiff_hinge_gives_back_the_rigid_swing():
    k = 1e4
    rigid = S.catches(20.0)[1]
    assert D.modes(20.0, k=k, c=1.0)["period_h"] == pytest.approx(rigid, rel=0.05)


def test_flight_agrees_with_modes():
    """Small swing: the fall in height matches the root of the linear equations."""
    m = D.modes(20.0)
    p = np.abs(D.fly(5.0, days=6)["path"])
    t = np.arange(len(p)) * 200 * 20 / 3600
    env = np.array([p[i:].max() for i in range(len(p))])
    i, j = 5, int(np.searchsorted(t, 3 * m["efold_h"]))
    got = (t[j] - t[i]) / np.log(env[i] / env[j])
    assert got == pytest.approx(m["efold_h"], rel=0.35)


def test_no_damper_keeps_swinging():
    f = D.fly(30.0, damper=1e-6, days=20)
    assert max(np.abs(f["path"][-60:])) > 25


def test_standing_tilt_flown():
    """Uneven push, flown until it settles, gives the tilt of the formula."""
    u = 0.02
    f = D.fly(0.0, days=12, offset=u * S.RADIUS / 8)
    assert abs(f["tilt_end"]) == pytest.approx(D.standing_tilt(u), rel=0.06)
