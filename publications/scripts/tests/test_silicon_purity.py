"""A-092: the silicon purifier, checked against hand figures and a second way of counting."""
import os, sys
import numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))
import silicon_purity_model as S


def test_metal_that_comes_off_by_an_atom_balance():
    # same balance with calcium as the yardstick instead of aluminium: 5.36 -> 7.21 at%
    keep = 5.36 / 7.21
    si, ti, fe = 18.17 - 15.23 * keep, 0.23 - 0.17 * keep, 1.01
    off = S.drawn_off()
    assert abs(100 * ti / si - off['Ti']) < 0.6 and abs(100 * fe / si - off['Fe']) < 10
    assert 25_000 < S.ppm('Ti', off['Ti']) < 32_000


def test_four_nines_is_not_enough():
    f = S.four_nines()
    assert min(f['times_over']) > 10
    assert all(99.9998 <= p < 100 for p in f['purity_needed'])


def test_passes_one_by_one():
    # start 12,400 ppm titanium, 98.5% removed each time, limit 0.11
    ppm, n = 12_400.0, 0
    while ppm > S.LIMIT['Ti']:
        ppm, n = ppm * 0.015, n + 1
    assert n == 3
    m = S.melt_route()
    assert 3 <= np.median(m['passes']) <= 4


def test_electricity_to_free_silicon():
    kwh_per_volt = 4 * 96485 / 0.028086 / 3.6e6
    assert abs(kwh_per_volt - 3.82) < 0.01
    assert 20 < kwh_per_volt * 3.5 / 0.4 < 60


def test_furnace_weight_by_hand():
    per_pass = 15 / (0.8 / 60 * 8766 * 0.85)
    assert abs(per_pass - 0.151) < 0.002
    m = S.melt_route()
    assert np.mean(m['weight'] > 6) < 0.01 and np.median(m['gj_purify']) < 600


def test_harder_limits_never_need_fewer_passes():
    a, b = S.melt_route(), S.melt_route(limit=dict(S.LIMIT, Ti=1e9))
    assert np.all(a['passes'] >= b['passes'])
