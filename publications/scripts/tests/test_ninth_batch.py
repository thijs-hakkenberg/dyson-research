"""Checks for the ninth batch: A-065 to A-067."""
import os, sys
import numpy as np
import pytest
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))
import building_order_model as B
import metal_asteroid_model as A
import metal_sorting_model as K
import site_model as S

W = dict(a=0.5, b=0.3, c=0.8)
F = 1 / sum(W.values())


def fine(x=0.002):
    return {k: x * B.START * v * F for k, v in W.items()}


def test_tiny_machines_without_lead_time_follow_the_formula():
    assert B.grow(W, fine(), 0.0) == pytest.approx(float(B.at_once(F)), rel=0.01)


@pytest.mark.parametrize('lead', [0.25, 0.5, 1.0])
def test_lead_time_against_the_equation(lead):
    """Second method: steady growth at rate r with a delay. Material on the way does not work: invest = r exp(r lead) per t at work."""
    g = F * B.SHARE / B.CLOSURE - B.WEAR
    lo, hi = 0.0, g
    for _ in range(60):
        r = (lo + hi) / 2
        lo, hi = (r, hi) if r * np.exp(r * lead) < g else (lo, r)
    assert B.grow(W, fine(), lead) == pytest.approx(np.log(B.END / B.START) / r + 0.5 * lead, abs=0.6 * lead + 0.1)      # the first machines arrive one lead time late


def test_large_machines_never_help():
    assert B.grow(W, fine(0.3), 0.0) >= B.grow(W, fine(), 0.0) - 0.05


def test_whole_copies_are_those_of_a062():
    assert float(B.copies(0.62)) == pytest.approx(13.8, abs=0.5)
    assert B.copies(0.62, 0.5) > B.copies(0.62)


def test_same_plant_gives_the_figures_of_a061():
    rng, t = S.rng_t(1)
    for kind, name in (('H', 'stony, much metal (H)'), ('LL', 'stony, little metal (LL)')):
        assert np.median(K.factory(kind, K.ours())) == pytest.approx(np.median(S.factory(name)), rel=0.02)
    assert np.median(K.factory('pole', None)) == pytest.approx(np.median(S.factory('lunar pole')), rel=1e-6)


def test_heavier_sorting_never_helps():
    f = [np.median(K.factory('LL', x)) for x in (2.0, 20.0, 60.0)]
    assert f[0] > f[1] > f[2]


def test_mill_decides_the_weight_on_earth_by_hand():
    assert np.median(K.chain(1.0)) == pytest.approx((3.4 + 0.25 + 0.3 + 0.2) * 2 / K.HOURS * 1e3, rel=0.15)


def test_expected_number_is_the_sum_of_the_chances():
    a, count, unknown = A.run(None, h=0.2)
    share = 0.603 * 0.2 + 0.145 * 0.175
    assert a.mean() == pytest.approx(share * unknown.mean(), rel=0.1)
    assert (count >= unknown).all()


def test_asteroids_known_to_lack_metal_never_count():
    keep = dict(A.KNOWN)
    try:
        A.KNOWN.update({k: ('no', 'x', 'x') for k in A.screen()})
        assert A.run(None)[0].max() == 0
    finally:
        A.KNOWN.clear(); A.KNOWN.update(keep)
