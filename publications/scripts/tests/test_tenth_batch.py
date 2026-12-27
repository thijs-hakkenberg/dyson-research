"""Checks for the tenth batch: A-068 to A-070."""
import os, sys
import numpy as np
import pytest
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))
import building_order_model as B
import supply_model as P

ONE = lambda *v: tuple(np.array([float(x)]) for x in v)


@pytest.mark.parametrize('lead', [0.25, 1.0])
def test_steps_agree_with_the_machine_by_machine_model(lead):
    """Second method: A-066 adds whole machines one by one."""
    w = dict(a=0.5, b=0.3, c=0.8)
    f = 1 / sum(w.values())
    unit = {k: 0.002 * P.START * v * f for k, v in w.items()}
    y = P.supplied(*ONE(f, 0.06, lead))[0][0]
    assert y == pytest.approx(B.grow(w, unit, lead), rel=0.02)


def test_a_right_forecast_costs_nothing_and_a_small_store_does():
    f, i, t, w = ONE(1.0, 0.06, 0.5, 5.0)
    free = P.supplied(f, i, t)[0][0]
    full = P.supplied(f, i, t, window=w)[0][0]
    small = P.supplied(f, i, t, window=w, cap=0.1)[0][0]
    assert full == pytest.approx(free, abs=0.3) and small > 1.5 * free


def test_parts_used_are_never_more_than_parts_delivered():
    f, i, t, w = ONE(1.0, 0.06, 0.5, 5.0)
    y, z = P.supplied(f, i, t, window=w, cap=0.25)
    assert np.nansum(z['deliveries']) >= 0.06 * (P.END - P.START)


def test_store_by_hand():
    """24-fold growth in five years needs about 1.4 times the factory in imported parts."""
    f, i, t, w = ONE(1.06, 0.06, 0.5, 5.0)
    r = P.rate(f, i, t)[0]
    first = P.supplied(f, i, t, window=w)[1]['deliveries'][0][0] / P.START
    made, worn = np.exp(5.5 * r) - np.exp(0.5 * r), P.WEAR * (np.exp(5 * r) - 1) / r      # begun until the next delivery, half a year of it not yet at work
    assert first == pytest.approx(0.06 * (made + worn), rel=0.01) and 1.2 < first < 2.5


def test_small_seed_takes_longer_and_needs_less_from_earth():
    w, low, own, lead = P.smallest(100)
    a, b = P.seed_factory(700, w, low, own, lead), P.seed_factory(1500, w, low, own, lead)
    ok = np.isfinite(a[0])
    assert (a[0][ok] > b[0][ok]).all() and (a[1][ok] < b[1][ok]).all() and (a[1][ok] > 700).all()


def test_seed_without_smallest_machines_follows_the_growth_rate():
    w, low, own, lead = P.smallest(50)
    y, _ = P.seed_factory(600, w, {k: 0 * v for k, v in low.items()}, np.full(50, 0.94), np.full(50, 0.02))
    f = 1 / sum(w.values())
    assert y == pytest.approx(np.log(4) / P.rate(f, 0.06, np.full(50, 0.02)), rel=0.05)


def test_equal_delays_give_the_rate_of_one_delay():
    w, d = P.delay(50)
    f = 1 / sum(w.values())
    # one lead time counts the mass on the way against the mass at work, so both must give the same
    assert P.rate_lines(w, {k: np.full(50, 0.5) for k in w}) == pytest.approx(P.rate(f, 0.06, np.full(50, 0.5)), rel=0.01)


def test_start_up_of_the_refinery_fits_its_source():
    x = P.tri(np.random.default_rng(1), P.UP['refining'][1], 50_000)
    assert (x <= 12).mean() == pytest.approx(0.30, abs=0.02) and (x > 48).mean() == pytest.approx(0.10, abs=0.04)
    assert 24 < x.mean() < 30                                       # the source says 30: this shape cannot give all three
