"""Checks for the seventeenth batch: A-009 and A-014."""
import os, sys
import numpy as np
import pytest
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))
import lunar_catch_model as C
import lunar_package_model as L

med = np.median


def test_level_throw_from_the_equator_is_that_of_the_flat_model():
    """Second method: lunar_catch_model, written in December in two dimensions."""
    s = C.aim('EML2', 3)
    y = L.end(0.0, s['theta'], s['v'], 0.0, np.pi / 2, 3 * C.DAY)
    p, v = L.goal(3 * C.DAY)
    assert np.linalg.norm(y[:3] - p) < 5 and np.linalg.norm(y[3:] - v) == pytest.approx(s['arrive'], rel=0.01)


def test_swing_round_the_moon_by_hand():
    """Two bodies: r = p / (1 + e cos f), from the lowest point at 1,737 km with 2.40 km/s, out to 64,500 km."""
    r0, v = C.R_M, 2.40
    e = r0 * v * v / C.MU_M - 1
    f = np.degrees(np.arccos((r0 * (1 + e) / C.EML2 - 1) / e))
    assert L.level_from_pole(v)['angle'] == pytest.approx(f, abs=4)


def test_level_throw_from_the_pole_misses_l2_by_far():
    """L2 stands at 90 degrees from the pole; at every speed the throw is over 140 degrees round."""
    assert all(L.level_from_pole(v)['angle'] > 140 for v in (2.36, 2.40, 2.45))


def test_steep_throw_from_the_pole_arrives():
    e, s = L.steepness(89, 1)
    assert 25 < e < 40 and s['miss_km'] < 1.1


def test_package_by_hand():
    """Foam of 471 kg/m3, 0.62 m high: 0.29 MPa at 100 g; dense brick near 0.38 m across."""
    x = L.package('dense')
    assert med(x['diameter']) == pytest.approx((100 / 2550 * 4 / np.pi / (0.62 / 0.66)) ** (1 / 3), rel=0.03)
    assert med(x['500 g, pushed at the base'] / x['100 g, pushed at the base']) == pytest.approx(5)
    assert L.stop()[0][1] == pytest.approx(430 ** 2 / (2 * 981), rel=0.01)


def test_phase0a_on_the_old_basis():
    """Without a management line and at the lengths the lines were priced on it comes back to the run of 25 October (P50 11.5, P80 15.8), less the staff priced on 7 years."""
    c, _ = L.phase0a(years=5, manage=(0.0, 1e-9, 2e-9))
    assert med(c) / 1e9 == pytest.approx(11.0, abs=0.6) and np.percentile(c, 80) / 1e9 == pytest.approx(15.0, abs=1.0)


def test_longer_costs_more():
    assert med(L.phase0a(years=15)[0]) > med(L.phase0a(years=7)[0])
