"""Checks for the fourteenth batch: A-080 to A-082."""
import os, sys
import numpy as np
import pytest
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))
import first_step_model as F
import second_look_model as K

med = np.nanmedian


def test_a_pot_by_hand():
    """44 t of shell, 47 t of busbar, some 165 t of lining and 45 t of the rest, for 1,274 t a year."""
    assert med(K.plants()['pot']) == pytest.approx((44 + 47 + 0.0235 * 5.5 * 1274 + 45) / 1274, rel=0.03)


def test_steel_works_by_hand():
    """0.069 t per t at 3.6 million t a year; 2,400 times smaller at the power 0.75: seven times as heavy."""
    assert med(K.plants()['steel']) == pytest.approx(0.069 * 2400 ** 0.25, rel=0.05)


def test_whole_first_factory_is_that_of_a077():
    """Second method: first_step_model.start, written apart, for the same 500 t. Its imports are paid at the mean of the years, here as they come."""
    a, b = K.ship(500), F.start(500, F.money())
    assert med(a['years']) == pytest.approx(med(b['years']), rel=0.05) and med(a['dollars']) == pytest.approx(med(b['total']), rel=0.05)


def test_a_line_left_out_lets_a_small_start_grow():
    assert K.ship(200)['grows'] < 0.4 < 0.8 < K.ship(200, ('rolling',))['grows']


def test_a_busy_line_goes_along_at_once():
    a, b = K.ship(1000), K.ship(1000, ('motors',), busy=0.05)
    assert med(b['dollars']) == pytest.approx(med(a['dollars']), rel=0.01)


def test_larger_and_longer_tests_err_less_and_cost_more():
    a, b, c = (K.refinery_test(*x) for x in ((0.3, 12), (3.0, 12), (0.3, 36)))
    assert med(a[0]) > med(b[0]) and med(a[0]) > med(c[0]) and med(a[1]) < med(b[1]) and med(a[1]) < med(c[1])


def test_rock_of_the_published_plant():
    """6.8 t of plant digs into 115 t of rock a year."""
    assert K.refinery_test(6.8, 12)[2] == pytest.approx(115, abs=1)
