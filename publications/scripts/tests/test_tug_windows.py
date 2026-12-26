"""Tugs in regular service (A-046): schedules against brute force and hand cases, fleet as overlap, legs against the archive."""

import csv
import itertools
import os
import sys

import numpy as np
import pytest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))

import tug_windows as T  # noqa: E402

Y = T.YEAR


def arr(rows):
    """rows of (leaves, arrives, velocity change) in days."""
    a = np.array(rows, float).reshape(-1, 3)
    return a[np.argsort(a[:, 0], kind='stable')]


def periodic(s_years, out_y=1.0, back_y=2.0, copies=12):
    """One window out and one window home in every synodic period; the way home opens as soon as the tug has stayed 60 days."""
    k = np.arange(copies) * s_years * Y
    o = np.column_stack([k, k + out_y * Y, np.full(copies, 4.0)])
    d = k + out_y * Y + 60.0
    return {'out': o, 'in': np.column_stack([d, d + back_y * Y, np.full(copies, 4.0)])}


def random_net(rng, targets=2, n=5):
    sets = {}
    for t in range(targets):
        lo, li = rng.uniform(0, 3000, n), rng.uniform(0, 3500, n)
        sets[str(t)] = {'out': arr(np.column_stack([lo, lo + rng.uniform(100, 500, n), rng.uniform(3, 5, n)])),
                        'in': arr(np.column_stack([li, li + rng.uniform(100, 700, n), rng.uniform(3, 5, n)]))}
    return T.Network(sets)


def brute(net, day, end):
    """Most deliveries by trying every sequence of legs."""
    best = 0
    for t, s in net.sets.items():
        for o in s['out']:
            if o[0] < day:
                continue
            for r in s['in']:
                if r[0] >= o[1] + net.stay and r[1] <= end:
                    best = max(best, 1 + brute(net, r[1] + net.turn, end))
    return best


def test_synodic_period_of_known_orbits():
    assert T.synodic(1.523679) == pytest.approx(2.135, abs=0.005)  # Mars
    assert T.synodic(0.723332) == pytest.approx(1.599, abs=0.005)  # Venus


def test_a_trip_longer_than_one_period_waits_for_the_second():
    """Hand case: a trip of 1 + 60 days + 2 years. It fits in a period of 4.6 years, not in one of 3."""
    for s, expect in ((4.6, 4.6), (3.0, 6.0), (1.7, 3.4)):
        net = T.Network({'x': periodic(s)})
        assert T.service(net.run(0.0, 30 * Y)) == pytest.approx(expect, abs=0.01)
        assert T.single_cycle(T.Network({'x': periodic(s)}), first=(2000, 2010)) == pytest.approx(3 + 60 / Y, abs=0.01)


def test_plan_equals_brute_force_and_earliest_return_is_best_for_one_target():
    rng = np.random.default_rng(5)
    for k in range(60):
        net = random_net(rng, targets=1 + k % 2)
        best = brute(net, 0.0, 3600.0)
        assert net.best_plan(0.0, 3600.0)[0] == best
        assert len(net.run(0.0, 3600.0)) == best  # the node is the only place where trips meet, so this holds for more targets too
        assert len(net.run(0.0, 3600.0, rule='next')) <= best


def test_plan_is_flyable_and_the_tie_break_saves_propellant():
    rng = np.random.default_rng(8)
    for _ in range(40):
        net = random_net(rng, targets=2, n=8)
        n0, trips = net.best_plan(0.0, 3600.0, dv_weight=1e-4)
        early = net.run(0.0, 3600.0)
        assert n0 == len(early)
        day = 0.0
        for t in trips:
            assert t.leave >= day and t.depart >= t.arrive + net.stay and t.back <= 3600.0
            day = t.back + net.turn
        assert sum(t.out_dv + t.in_dv for t in trips) <= sum(t.out_dv + t.in_dv for t in early) + 1e-9


def test_a_second_target_never_hurts_and_turns_follow_the_order():
    a, b = periodic(3.0), periodic(3.0)
    for s in b.values():
        s[:, :2] += 1.6 * Y  # its windows lie between those of the first
    one, two = T.Network({'a': a}), T.Network({'a': a, 'b': b})
    assert T.service(two.run(0.0, 30 * Y)) < T.service(one.run(0.0, 30 * Y))
    assert [t.target for t in two.run(0.0, 25 * Y, turns=('a', 'b'))][:4] == ['a', 'b', 'a', 'b']


def test_fleet_is_rate_times_interval():
    """Little's law: with windows once every S years and a trip of T < S, everything made in S years leaves at once."""
    net = T.Network({'x': periodic(4.6, copies=30)})
    r = T.fleet_for_plants(net, ['x'], 0.0, 100.0, rate_t=1125.0, load_t=225.0, share=0.98)
    assert r['fleet'] == pytest.approx(5 * 4.6, abs=1.5)
    net3 = T.Network({'x': periodic(3.0, copies=40)})
    r3 = T.fleet_for_plants(net3, ['x'], 0.0, 100.0, rate_t=1125.0, load_t=225.0, share=0.98)
    assert r3['fleet'] == pytest.approx(5 * 6.0, abs=1.5)  # two groups, each back for every second window


def test_haul_conserves_loads_and_more_tugs_never_bring_less():
    rng = np.random.default_rng(3)
    net = random_net(rng, targets=2, n=40)
    last = 0
    for tugs in (1, 2, 4, 8, 60):
        back, lag = T.haul(net, ['0', '1'], 200.0, 8.0, 1000.0, 225.0, tugs)
        assert len(back) <= 8.0 * 1000 / 225 and (lag > 0).all() and (back <= 200.0 + 8.0 * Y).all()
        assert len(back) >= last
        last = len(back)
    one = T.haul(net, ['0'], -1e4, 40.0, 1e6, 225.0, 1)[0]  # product without limit: one tug does what the best plan does
    assert len(one) == len(T.Network({'0': net.sets['0']}).run(-np.inf, -1e4 + 40.0 * Y))


def test_thinning_keeps_the_share_that_the_direct_solve_kept():
    rng = np.random.default_rng(1)
    n = 4000
    legs = {'out': np.column_stack([np.arange(n) * 10.0, np.full(n, 300.0), np.full(n, 75.0), np.full(n, 4.0), np.full(n, 0.5)])}
    res = T.thin(legs, {'out': np.array([[np.inf, 0.0], [0.0, 0.0], [0.5, -30.0], [np.inf, 0.0]])}, rng)['out']
    assert len(res) / n == pytest.approx(0.5, abs=0.03)
    assert set(np.round(res[:, 3], 6)) == {4.0, 4.5} and set(res[:, 2]) == {75.0, 45.0}
    assert res[res[:, 3] == 4.5][0, 4] == pytest.approx(0.5 * 4.5 / 4.0)


def test_cells_respect_thrust_and_cap():
    tofs = np.arange(100.0, 1000.0, 50.0)
    dv = np.tile(np.abs(tofs - 500.0) / 100.0 + 2.0, (3, 1))
    cells = T.pick_cells(dv, tofs, accel=2.2e-4)
    assert {c[1] for c in cells} >= {8}  # the minimum at 500 days
    for d, k in cells:
        assert dv[d, k] * 1e3 <= 2.2e-4 * 0.85 * tofs[k] * 86400 and dv[d, k] <= 6.7


def test_dense_legs_hold_what_the_archive_holds():
    """The solver is the one of rq-0-52, the grid another: near each archived leg there is a dense one about as cheap, and adding the archive
    to the dense legs does not change the time per delivery."""
    import run_tug_windows as R
    import water_trips as W
    new, old = T.read_legs(R.leg_file('382875'))['382875'], W.load_legs()['382875']
    worse = []
    for leg in ('out', 'in'):
        for d in old[leg][old[leg][:, 3] <= 4.9]:
            n = new[leg]
            near = n[(np.abs(n[:, 0] - d[0]) <= 10) & (n[:, 1] + n[:, 2] <= d[1] + d[2] + 30)]
            worse.append(near[:, 3].min() - d[3] if len(near) else 9.0)
    assert np.mean(np.array(worse) <= 0.3) >= 0.85
    dense = R.median(R.net_of({'x': new}, ['x']))
    assert R.median(R.net_of({'x': R.merge(new, old)}, ['x'])) == pytest.approx(dense, abs=0.1)


def test_quick_mismatch_is_the_same_flight():
    import trajectory_opt as O
    from nea_accessibility import earth_state, kepler_state
    r0, v0 = (np.ravel(x) for x in earth_state(np.array([2462000.0])))
    rf, vf = (np.ravel(x) for x in kepler_state(1.2, 0.2, 3.0, 40.0, 60.0, 10.0, 2461000.0, np.array([2462500.0])))
    X = np.random.default_rng(0).normal(0, 1e-4, (5, 63))
    for end in ('start', 'end'):
        assert np.allclose(O._mismatch(X, r0, v0, rf, vf, 500.0, 20, end), T.quick_mismatch(X, r0, v0, rf, vf, 500.0, 20, end), atol=1e-11)
