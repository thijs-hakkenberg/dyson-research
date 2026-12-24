"""Tests for swarm_debris_model.py: hand calculations, limits, conservation, second methods."""
import numpy as np
import pytest
import steering_swarm_model as S
import swarm_debris_model as M

P = S.draw(64, 3)
K = S.accelerations(P, S.UNITS["reference"])
Q = M.draw(64)
at = lambda t, s: {a: b[s] for a, b in t.items()}


def test_tear_by_hand():
    # 1000 J, a tenth into tears at 1 J/m: 100 m of cut; 10 m squares share their edges, 20 m each: 5 pieces
    assert M.tear_pieces(1000, 0.1, 1.0, 10.0) == pytest.approx(5)


def test_never_more_pieces_than_film():
    n = M.tear_pieces(1e15, 0.3, 0.1, np.array([10.0, 1.0, 0.1]))
    assert np.allclose(n * np.array([100, 1, 0.01]), 2 * M.AREA)
    q = at(Q, 0)
    f = M.freed(1e15, q)
    assert (f[1:4] * M.SIZE[1:4] ** 2).sum() <= 2 * M.AREA * 1.000001


def test_contact_far_below_breakup_model():
    v = M.contact_speed(sets=4, n=1500, spacings=(2e3, 25e3))
    for d in v:
        assert 0.5 * np.percentile(v[d], 95) ** 2 < 1e-4 * M.BREAKUP                    # same mass: half v squared, per kg of target
    # sqrt(2 a D) with the strongest push is a ceiling for units that only fall (kinds with a stuck thruster are faster)
    assert np.median(v[2e3]) < np.sqrt(2 * K["light"].max() * 2e3)


def test_grun_against_lunar_flashes():
    # arXiv 2612.02610 (full text): lunar flashes give 6.14e-10 per m2 per year above 30 g, within 22% of the Gruen flux
    assert 3.156e7 * float(M.grun(30.0)) == pytest.approx(6.14e-10, rel=0.25)
    assert float(M.grun(1.0)) == pytest.approx(2.2e-15, rel=0.1)                 # by hand: 2215^-4.38


def test_pieces_against_real_neighbours():
    one, q, ks = at(P, 3), at(Q, 3), at(K, 3)
    a = np.mean([M.piece_near(one, q, ks, 800.0, 10.0, speed=3.0, n=3000, seed=s) for s in range(3)])
    b = np.mean([M.piece_near(one, q, ks, 800.0, 10.0, speed=3.0, n=3000, seed=s, lattice=True) for s in range(3)])
    assert a == pytest.approx(b, rel=0.35)


def test_pieces_reach_fewer_neighbours_further_apart():
    one, q, ks = at(P, 3), at(Q, 3), at(K, 3)
    n = [M.piece_near(one, q, ks, d, 1.0, speed=1.0) for d in (1e3, 5e3, 25e3)]
    assert n[0] > n[1] > n[2]


def test_far_rate_two_methods():
    d, half = 25e3, 2e6
    a = np.mean([M.far_rate_flown(100_000, half, M.SIDE, d, seed=s, blow=300) for s in range(4)])
    assert 0.4 < a / M.far_rate(1e5, 2000.0, M.SIDE, d) < 1.1                 # the formula is the careful side


def test_far_rate_grows_with_units():
    assert M.far_rate(1e7, 2000.0, 1.0, 25e3) == pytest.approx(100 * M.far_rate(1e5, 2000.0, 1.0, 25e3))


def test_factor_zero_without_targets_and_above_one_when_crowded():
    o, q, k = at(P, 1), at(Q, 1), at(K, 1)
    assert M.factor(M.table(o, q, k, 25e3, 0.0, 100, np.zeros(5), 0.4)[0]) == 0
    assert M.factor(M.table(o, q, k, 25e3, 1e5, 100, [1.0, 0, 0, 0, 0], 0.4)[0]) > 1
    assert M.factor(M.table(o, q, k, 25e3, 1e14, 100, np.zeros(5), 0.4)[0]) > 1


def test_balance_keeps_failed_units():
    o, q, k = at(P, 1), at(Q, 1), at(K, 1)
    b = M.balance(o, q, k, 25e3, 1e3, 0.0, 0.4, years=50)
    assert b[-1, 4] == pytest.approx(50 * o["fail_rate"], rel=1e-3)
    r = M.balance(o, q, k, 25e3, 1e3, 0.0, 0.4, remove_yr=1.0, years=50)
    assert r[-1, 4] == pytest.approx(o["fail_rate"], rel=0.35)                 # stock = rate x time to remove


def test_group_pairs_against_full_cluster():
    d = 2000.0
    a = np.mean([M.group_struck([d], M.STATES[2], at(P, s), at(K, s), n=1500, marks=(6,), seed=s)[0, 0] for s in range(8)])
    b = M.group_hits(d, M.STATES[2], sets=8, tries=3, marks=(6,)).mean()
    assert a == pytest.approx(b, rel=0.3)


def test_identical_units_do_not_touch():
    o = dict(at(P, 2), unequal=0.0, unequal_beam=0.0, nav=1.0)
    g = M.group_struck([2000.0], M.STATES[2], o, at(K, 2), n=500, pointing=0.0, speed=0.0)
    assert g.max() == 0


def test_time_to_first_contact_by_hand():
    # tumbling: nothing can cross 25 km - 380 m faster than the full light pressure allows, both ways
    k = at(K, 2); a = 2.5 * k["light"]
    day = np.sqrt(2 * (25e3 - 380) / a) / S.DAY
    g = M.group_struck([25e3], M.STATES[0], at(P, 2), k, n=2000, marks=(0.8 * day, 30))
    assert g[0, 0] == 0
