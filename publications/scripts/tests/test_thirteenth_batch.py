"""Checks for the thirteenth batch: A-077 to A-079."""
import os, sys
import numpy as np
import pytest
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))
import first_step_model as F
import moon_growth_model as G

med = np.nanmedian


def test_machines_by_hand():
    """$40,000 per kg at 25 t, 20% less per doubling: 2,400 t is 6.6 doublings, $9,200 per kg on average, $22 billion."""
    p = dict(fab=np.array([40e6]), learn=np.array([0.8]))
    assert F.built(p, 0.0, 2400.0)[0] == pytest.approx(40e6 * 2400 * 0.8 ** np.log2(96), rel=1e-6) and F.built(p, 0.0, 2400.0)[0] / 1e9 == pytest.approx(22, abs=1)


def test_buying_in_two_steps_costs_the_same_as_in_one():
    p = F.money(50)
    assert F.built(p, 0, 500) + F.built(p, 500, 770) == pytest.approx(F.built(p, 0, 770))


def test_a_full_factory_has_no_years_and_no_imports():
    x = F.start(2400, F.money())
    # in a few draws a smallest machine is larger than its share of 2,400 t, so even this start is a little out of balance
    assert np.mean(x['years'] == 0) > 0.95 and np.nanpercentile(np.abs(x['imports']), 95) == 0


def test_smaller_starts_cost_less_and_take_longer():
    p = F.money()
    a, b, c = (F.start(s, p) for s in (500, 1000, 2400))
    assert med(a['total']) < med(b['total']) < med(c['total']) and med(a['years']) > med(b['years'])


def test_luck_averages_out_with_time():
    assert F.chance_error(365) < F.chance_error(91) < 0.15


def test_two_methods_agree_on_which_test_tells_most():
    sets = [['machining', 'robots'], ['refining'], ['refining', 'halls']]
    a = [F.test(s, cases=150)['after'] for s in sets]
    b = [F.explained(s) for s in sets]
    assert a[0] > a[1] > a[2] and b[0][0] < b[1][0] < b[2][0]
    assert all(x >= y[1] - 0.05 for x, y in zip(a, b))                # a test with errors never leaves less than a perfect one


def test_holding_power_of_the_source():
    """2 million kWh a year for 60 t is 228 kW."""
    assert F.IRON['kwh'] / 8766 == pytest.approx(228, abs=1)


def test_more_power_to_hold_costs_output():
    f = [np.median(G.night('melt', hold=(0.99 * h, h, 1.01 * h))[0]) for h in (0.1, 0.3, 0.5)]
    assert f[0] > f[1] > f[2]
