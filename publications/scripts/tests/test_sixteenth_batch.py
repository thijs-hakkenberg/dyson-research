"""Checks for the sixteenth batch: A-086 and A-087."""
import os, sys
import numpy as np
import pytest
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))
import size_growth_model as G
import size_rule_model as Z
import supply_model as P

med = np.median


def test_without_the_rule_it_is_a069():
    """Second method: seed_factory, written apart, on the same draws."""
    a, (y, e) = G.grow(500, rule=False)[1.0], P.seed_factory(500, *P.smallest(400))
    assert med(a['years']) == pytest.approx(med(y), rel=0.02) and np.nanmedian(a['earth']) == pytest.approx(np.nanmedian(e), rel=0.02)


def test_large_site_grows_at_the_steady_rate():
    """From 8 to 64 factories: ln 8 over the root of r exp(r lead) = f share / 0.94 - wear."""
    x = G.grow(2400, (8.0, 64.0), rule=False)
    w, _, _, lead = P.smallest(400)
    r = P.rate(1 / sum(w.values()), np.full(400, 0.06), lead)
    assert med(x[64.0]['years'] - x[8.0]['years']) == pytest.approx(med(np.log(8) / r), rel=0.03)


def test_rule_hurts_small_and_helps_large():
    assert med(G.grow(500)[1.0]['years']) > med(G.grow(500, rule=False)[1.0]['years'])
    assert med(G.grow(2400, (64.0,))[64.0]['years']) < med(G.grow(2400, (64.0,), rule=False)[64.0]['years'])


def test_value_of_a_year_by_hand():
    """100 x 2.4 billion, a fifth net, 32 years at 4%."""
    assert med(G.year('all_sold')) == pytest.approx(100 * 2.4e9 * 0.18 * np.exp(-0.042 * 32), rel=0.15)
    assert med(G.year('nobody buys')) < 0 < med(G.year('forty_sold')) < 5e9


def test_break_even_without_failure_is_a083():
    a = Z.first_factory(700, 'copies', light=0.73)
    assert np.allclose(G.tie(700, 0.73, fail=0.0), a['year_worth'], equal_nan=True) and np.nanmedian(G.tie(700, 0.73, fail=0.3)) > np.nanmedian(a['year_worth'])
