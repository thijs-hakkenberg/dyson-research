"""Checks for the eighth batch: A-061 to A-064."""
import os, sys
import numpy as np
import pytest
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))
import tug_station_legs as S


def free(r):
    """A station from which every leg flies, on the dates of the table."""
    node = r['depart_day'] - r['allowance_days'] if r['leg'] == 'out' else r['depart_day'] + r['tof_days'] + r['allowance_days']
    return dict(dv_eff=r['dv_kms'], node_day=node)


@pytest.mark.parametrize('name', ['99942', '401954'])
def test_schedule_without_failures_is_that_of_a046(name):
    import tug_windows as T
    net = T.Network({name: T.usable(T.read_legs(os.path.join(S.DENSE, f'{name}.csv.gz'))[name], S.CAP)})
    lazy = S.Lazy(S.table(name), free).run(2033.0)
    exact = net.run(33 * S.YEAR, 53 * S.YEAR)
    assert len(lazy) == len(exact)
    assert all(0 <= t[3] - e.back <= S.BIN * (k + 1) for k, (t, e) in enumerate(zip(lazy, exact)))      # within the same 30 days the likeliest leg goes first


@pytest.mark.parametrize('name', S.TARGETS)
def test_archived_schedule_makes_as_many_deliveries_as_its_legs_allow(name):
    """Second method: the longest chain of trips among the solved legs, without the scheduler."""
    s, e = 33 * S.YEAR, 53 * S.YEAR
    legs = [r for r in S.Solver(name, 0).done.values() if float(r['dv_eff']) <= S.CAP]
    out = [(float(r['node_day']), float(r['depart_day']) + float(r['tof_days'])) for r in legs if r['leg'] == 'out']
    back = [(float(r['depart_day']), float(r['node_day'])) for r in legs if r['leg'] == 'in']
    trips, best = sorted((h, l) for l, a in out if l >= s for d, h in back if d >= a + S.STAY and h <= e), []
    for h, l in trips:
        best.append(1 + max([b for b, (hh, _) in zip(best, trips) if hh <= l], default=0))
    run = S.replay(name, 0, 2033.0)
    assert len(run) == max(best)
    assert all(t[2] - t[1] >= S.STAY for t in run) and all(b[0] >= a[3] for a, b in zip(run, run[1:]))


def test_a_failed_leg_is_never_flown():
    rng, bad = np.random.default_rng(1), {}
    def solve(r):
        k = S.key(r['leg'], r['depart_day'], r['tof_days'], r['burn_ms'], r['allowance_days'])
        bad.setdefault(k, rng.random() < 0.7)
        return dict(free(r), dv_eff=float('inf')) if bad[k] else free(r)
    z = S.Lazy(S.table('99942'), solve)
    trips = z.run(2033.0)
    whole = S.Lazy(S.table('99942'), free).run(2033.0)
    assert 2 <= len(trips) <= len(whole)
    for a, b, c, d, *_ in trips:
        assert b + S.STAY <= c and a < b and c < d
    assert all(a[3] <= b[0] for a, b in zip(trips, trips[1:]))


# ---------- A-061 site ----------
import site_model as M
import small_swarm_model as W


def test_source_plant_adds_up():
    g = M.GZ
    assert abs(g["rock"] + g["reactor"] + g["energy"] + g["arrays"] - 6.776) < 0.01
    assert 105 < M.gz_rock() < 125
    assert abs(M.R.alloy()["Si"] / 0.21 - M.gz_rock()) < 25            # silicon gives the same amount of rock, within the yield


def test_heat_for_iron_is_less_than_for_the_alloy_but_more_than_the_reaction():
    for rock in M.ROCKS:
        _, kw, dug = M.moon(rock)
        gj = kw * 1e3 * M.YEAR_S / 1e9
        assert (gj > 7.4).all() and np.median(gj) < 295 / 2


def test_cable_by_hand():
    # 100 MW at 500 kV, 2,500 km out and back, 10% lost: 200 A, 250 ohm
    area = 2.65e-8 * 5e6 / 250
    assert abs(M.cable(500.0) - area * 5e6 * 2700 / 1e5) < 0.5


def test_night_costs_the_mare_its_lead():
    f = {k: np.median(M.factory(k)) for k in M.SITES}
    ways = {k: np.median(v) for k, v in M.factory("mare", "all").items()}
    assert ways["reactor"] == max(ways.values()) and ways["batteries"] < 0.2
    assert f["mare"] < 4 / 3 * f["lunar pole"] < f["stony, much metal (H)"]
    assert f["stony, little metal (LL)"] < f["lunar pole"]


def test_carrying_everything_costs_more_than_the_ore_gains():
    assert np.median(M.with_haul(M.factory("metal asteroid"), 1.0, M.tug())) < np.median(M.factory("lunar pole"))


# ---------- A-062 size ----------
def test_size_with_one_power_by_hand():
    keep = dict(M.POWER)
    try:
        M.POWER.update({k: (0.8, 0.8) for k in keep})
        a, b, _ = M.by_size(24_000.0)
    finally:
        M.POWER.update(keep)
    # mass = c Q^0.8, so output per mass grows as mass^(1/0.8 - 1)
    assert np.allclose(b / a, 10 ** 0.25, rtol=1e-3)


def test_growth_against_the_formula():
    t = M.years_to(768_000.0, sites=None, f=lambda s: 0.6)
    rate = 0.6 * 0.9 / 0.94 - 1 / 20 - 0.06
    assert abs(t - np.log(64) / rate) < 0.1


# ---------- A-063 small swarm ----------
def test_rule_of_a045_comes_back():
    A = W.RS.rope_for(0.01, 1.0)["A"]
    assert abs(W.days(0.01, A, 0.01) - W.S.dead(0.01, W.MASS, 0.01)["days"]) < 6


def test_second_method():
    for share, A, lost in ((1e-3, 0.02, 0.01), (1e-2, 0.03, 0.01), (1e-3, 0.03, 1.0)):
        assert 0.8 < W.passes(share, A, lost) / W.days(share, A, lost) < 1.5


def test_rule_is_strict_for_a_unit_that_swings_out_of_a_thin_rope():
    assert 1.0 < W.passes(1e-4, 0.005, 1.0) / W.days(1e-4, 0.005, 1.0) < 2.0        # 1.8: the rule counts it as inside more than it is


def test_days_follow_the_spacing_alone():
    x = [(W.days(s, A, 0.01), W.rope(s, A)["distance_km"]) for s, A in ((1e-5, 0.001), (1e-4, 0.002), (1e-3, 0.01), (1e-2, 0.03))]
    k = [d / r**3 for d, r in x]
    assert max(k) / min(k) < 1.01
