"""A-049: competing risks of a collector."""
import numpy as np
import pytest
import film_ageing_model as F
import loss_causes_model as L
import swarm_orbit_model as O


@pytest.fixture(scope="module")
def d():
    return L.everything(3000)


def test_random_only_and_wear_only():
    f = L.fate(0.0, 0.05, 1e5, 4.0)
    assert f["life"][0] == pytest.approx(20, rel=1e-3) and f["random"][0] == pytest.approx(1, abs=1e-6)
    assert f["output"][0] == pytest.approx(1 / (0.05 + L.DELTA), rel=1e-3)
    f = L.fate(0.0, 0.0, 20.0, 4.0)
    assert f["life"][0] == pytest.approx(20, rel=1e-3) and f["wear"][0] == pytest.approx(1)


def test_hand_calculation():
    """1% a year and a sharp film life of 20 years: 18% lost before; 3% early makes it 21%."""
    f = L.fate(0.03, 0.01, 20.0, 60.0)
    assert f["early"][0] + f["random"][0] == pytest.approx(0.206, abs=0.004)
    assert f["life"][0] == pytest.approx(0.97 * (1 - np.exp(-0.2)) / 0.01, rel=0.01)


def test_shares_add_up(d):
    f = L.lives(*d, 0.81)
    assert np.allclose(f["early"] + f["random"] + f["wear"], 1)
    assert np.allclose(f["ignores"] + f["sun"] + f["heat"] + f["dust"] + f["wear"], 1)


@pytest.mark.parametrize("case", [(0.03, 0.01, 20, 4), (0.15, 0.08, 45, 2), (0.0, 0.002, 10, 8)])
def test_units_drawn_one_by_one_agree(case):
    a, b = L.fate(*case), L.simulate(*case)
    for k in b:
        assert a[k][0] == pytest.approx(b[k], abs=0.004 if k in ("early", "random", "wear") else 0.1)


def test_falling_failure_rate_matches_closed_form():
    f = L.fate(0.0, 0.0, 15.0, 200.0, record=(0.4521, 2607.0))
    assert f["random"][0] == pytest.approx(L.weibull_loss(0.4521, 2607.0, 15.0), abs=0.003)
    assert L.weibull_loss(0.4521, 2607.0, 15.0) == pytest.approx(0.093, abs=0.003)


def test_without_random_loss_the_film_study_returns(d):
    """No early or random loss and a sharp life: same cost ratio as A-017 with the same film."""
    p, v, x = d
    x = dict(x, early=0 * x["early"], random=0 * x["early"], dust_area=0 * x["early"], wear_shape=0 * x["early"] + 100)
    ratio = F.life_ratio(v, O.film(p, .7)[1], O.film(p, .81)[1], .81, steady=x["film_steady"])
    assert np.median(L.orbit(p, v, x)[0]) == pytest.approx(np.median(F.cost(p, .81, ratio)[0]), abs=0.003)


def test_very_high_failure_rate_makes_film_irrelevant(d):
    p, v, x = d
    y = dict(x, random=0 * x["random"] + 5.0, sun_part=0 * x["random"], heat_part=0 * x["random"], dust_area=0 * x["random"])
    c, _, a, b = L.orbit(p, v, y, what=True)
    assert np.allclose(a["life"], b["life"], rtol=0.01) and a["ignores"].min() > 0.95
    assert np.median(c) > 1


def test_rates_split(d):
    p, v, x = d
    t = O.film(p, 1.0)[1]
    k = L.rates(x, 1.0, t, t)
    assert np.allclose(k["fixed"] + k["sun"], x["random"] + L.HIT) and np.allclose(k["heat"], 0)
    n = L.rates(x, 0.7, O.film(p, 0.7)[1], t)
    assert np.allclose(n["fixed"], k["fixed"]) and np.allclose(n["sun"] / k["sun"], 1 / 0.49) and (n["heat"] >= k["heat"]).all()


def test_planned_retirement():
    f = L.fate(0.0, 0.02, 1e4, 4.0, retire=10.0)
    assert f["life"][0] == pytest.approx((1 - np.exp(-0.2)) / 0.02, rel=1e-3) and f["retired"][0] == pytest.approx(np.exp(-0.2), abs=1e-4)
    assert np.allclose(L.fate(0.03, 0.02, 20, 4, retire=1e3)["life"], L.fate(0.03, 0.02, 20, 4)["life"], rtol=1e-3)


def test_allowed_rate_by_hand():
    assert L.allowed_rate(20, 0.5, shape=60, early=0.0) == pytest.approx(np.log(2) / 20, rel=0.02)
    assert L.allowed_rate(20, 0.99, early=0.03) == 0
    q = 0.05 / 3
    assert L.spare_rate(-np.log(0.95) / 20, 20, 3, 2, common=0.0) == pytest.approx(-np.log(1 - q**0.5) / 20, rel=0.02)
