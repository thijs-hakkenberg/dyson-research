"""Checks for the fifteenth batch: A-083 and A-084."""
import os, sys
import numpy as np
import pytest
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))
import first_step_model as F
import second_look_model as K
import size_rule_model as Z

med = np.nanmedian


def test_fit_finds_a_known_exponent():
    f = Z.fit([((x, x), 3 * x ** 0.7 * d) for x, d in zip((1, 3, 10, 30, 100), (1.01, 0.99, 1, 0.99, 1.01))])
    assert f['b'] == pytest.approx(0.7, abs=0.01) and f['span'] == pytest.approx(100)


@pytest.mark.parametrize('kind,b', [('crusher', 0.84), ('kiln, large', 0.72)])
def test_exponent_from_the_two_ends(kind, b):
    """Second method: only the smallest and the largest machine."""
    p = Z.MACHINES[kind]
    g = lambda i: np.sqrt(p[i][0][0] * p[i][0][1])
    two = np.log(p[-1][1] / p[0][1]) / np.log(g(-1) / g(0))
    assert two == pytest.approx(b, abs=0.02) and Z.fit(p)['b'] == pytest.approx(two, abs=0.05)


def test_old_exponent_gives_the_old_weights():
    x, y = Z.whole(e=0.75, parallel=False), K.plants()
    assert med(x['steel']) == pytest.approx(med(y['by_steel'] / y['list']), rel=0.05) and med(x['aluminium']) == pytest.approx(med(y['by_aluminium'] / y['list']), rel=0.05)


def test_a077_comes_back():
    a, p = Z.first_factory(way='as before', exp=None), F.money()
    assert med(a['ratio']) == pytest.approx(med(F.start(500, p)['total'] / F.start(2400, p)['total']), rel=0.01)


def test_development_by_hand():
    """10 and 21 billion at the power 0.5 become 10.5 and 25 at 0.55: the large one costs 2.4 times as much to develop."""
    a, b = Z.first_factory(way='as before'), Z.first_factory(way='copies')
    assert med(a['large'] - b['large']) == pytest.approx(F.money()['dev'].mean() * 25 * (96 ** 0.55 - 20 ** 0.55), rel=0.1)


def test_equal_terms_are_dearer_for_the_small_start():
    r = {w: med(Z.first_factory(way=w)['ratio']) for w in ('as before', 'larger', 'copies')}
    assert r['as before'] < 0.5 < r['copies'] < r['larger']


def test_heavier_small_machines_slow_the_start():
    a, b = Z.first_factory(), Z.first_factory(light=0.68)
    assert med(b['years']) > med(a['years']) and b['grows'] < a['grows']
