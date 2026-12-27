"""Checks for the eleventh batch: A-071 to A-073."""
import os, sys
import numpy as np
import pytest
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))
import pole_import_model as Q
import run_loaded_tug as L
import site_model as S
import tug_windows as T

HAVE = all(os.path.exists(L.path(n, m)) for n in L.TARGETS for m in L.START_T.values())


def test_power_of_the_paper_follows_from_its_own_length():
    """Second method: 28.49 km of ridge lit over 70% of the time, 20 to 100 m high, 0.21 kW/m2, on top of the 63.7 MW of the first 20 m."""
    assert 28.49e3 * 80 * 0.21 / 1e3 + 63.7 == pytest.approx(Q.POWER[100][70][2], rel=0.05)


def test_power_of_a_factory_by_hand():
    """1,500 t a year at 5 to 6 kW per t a year."""
    mw, _ = Q.need_mw()
    out = S.factory('lunar pole') * 2400
    assert np.median(mw) == pytest.approx(np.median(out) * 5.2 / 1e3, rel=0.1)


def test_room_grows_with_height_and_falls_with_light():
    m = lambda h, l: np.median(Q.room(h, l))
    assert m(20, 70) < m(100, 70) < m(500, 70) < m(1000, 70)
    assert all(m(h, 70) > m(h, 80) > m(h, 90) for h in Q.POWER)


def test_towers_cost_output_and_nothing_extra_costs_nothing():
    f = S.factory('lunar pole')
    assert Q.pole_with(extra=0.0) == pytest.approx(f)
    assert (Q.pole_with(extra=1.0) < f).all()
    before = S.SITES['mare']
    Q.pole_with(80)
    assert S.SITES['mare'] is before


def test_machine_tool_figures_match_their_source():
    """Average of nine machine tools, g (EuP Lot 5 task 4, 2012)."""
    total = 24.85e6
    copper = 44888.9 + 398666.7 + 35333.3 + 36222.2
    i = Q.LINES.index('machining')
    assert Q.ITEMS['copper'][2][i][0] <= 100 * copper / total <= Q.ITEMS['copper'][2][i][2]
    lo, mid, hi = Q.ITEMS['controls, chips, capacitors'][2][i]
    assert 100 * 172222.2 / total < mid < 100 * 572222.2 / total                              # boards alone, boards with all capacitors and coils
    assert 100 * (30000 + 24000 + 4666.7) / total == pytest.approx(Q.ITEMS['plastics, rubber, insulation'][2][i][1], abs=0.01)


def test_shares_add_up_and_wear_adds():
    a, b = Q.imports(300)
    assert Q.total(a, 'ABC') == pytest.approx(Q.total(a, 'A') + Q.total(a, 'B') + Q.total(a, 'C'))
    assert (b['lubricants'] > a['lubricants']).all() and (b['copper'] <= a['copper'] * 1.001).all()


@pytest.mark.skipif(not HAVE, reason='legs not solved')
@pytest.mark.parametrize('name', L.TARGETS)
def test_heavier_tugs_have_fewer_legs(name):
    n = [len(T.usable({'out': T.read_legs(L.path(name, m))[name]['out']})['out']) for m in L.START_T.values()]
    assert n[0] >= n[1] >= n[2] >= n[3] and n[0] > 0


@pytest.mark.skipif(not HAVE, reason='legs not solved')
def test_legs_at_the_old_mass_are_those_of_the_dense_search():
    import run_tug_legs as R
    n = '99942'
    new = {(r[0], r[1], r[2]): r[3] for r in T.read_legs(L.path(n, 175.0))[n]['out']}
    old = {(r[0], r[1], r[2]): r[3] for r in T.read_legs(os.path.join(R.OUT, n + '.csv.gz'))[n]['out']}
    both = new.keys() & old.keys()
    assert len(both) > 0.9 * len(new) and all(abs(new[k] - old[k]) < 0.02 for k in both)
