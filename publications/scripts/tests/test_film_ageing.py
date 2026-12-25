"""A-017: film wear against distance and the design of the test."""
import numpy as np
import pytest
import film_ageing_model as F
import swarm_orbit_model as O


@pytest.fixture(scope="module")
def d():
    p, v = O.draw(4000), F.evidence(4000)
    return p, v, O.film(p, 0.70)[1], O.film(p, 0.81)[1]


def test_sun_hours_match_the_question_page():
    assert F.dose(0.70, 20)["sun_hours"] == pytest.approx(358_000, rel=0.002)
    assert F.dose(0.81, 20)["sun_hours"] == pytest.approx(267_000, rel=0.002)


def test_proton_fluence_matches_the_table_of_the_standard():
    """ECSS table I-3, 7 solar active years: median and 90%, above 1, 10 and 100 MeV."""
    f, g = F.fluence(11), F.fluence(11, 1.2816)
    assert f[[0, 3, 7]] == pytest.approx([5.83e11, 3.94e10, 3.57e8], rel=0.01)
    assert g[[0, 3, 7]] == pytest.approx([9.20e11, 1.38e11, 3.09e9], rel=0.01)


def test_dose_by_hand_and_limits():
    # 2.8e10 protons per cm2 in one 10 MeV step at 42 MeV cm2/g is about 0.019 Mrad
    assert 1.602e-5 / 1e6 * 2.8e10 * float(np.interp(F.range_mg(10), F.R_GRID, F.STOP)) == pytest.approx(0.0189, rel=0.1)
    a = [F.protons(0.7, 10, x) for x in (0.1, 1, 10, 100)]
    assert a == sorted(a, reverse=True)
    assert F.protons(0.5, 10, 5) == pytest.approx(4 * F.protons(1.0, 10, 5))
    assert F.range_mg(0.04) == pytest.approx(0.052 * F.DENSITY)


def test_life_by_hand():
    n = np.ones(1)
    v = dict(p=0.9 * n, ea_light=0.25 * n, ea_dark=0.6 * n, proton=2 * n, steady=0.3 * n, split=[n / 3] * 3)
    k = F.rates(v, 375.0, 345.0, 0.81)
    assert 1 / k["light"][0] == pytest.approx(2.55, rel=0.02)
    assert 1 / k["protons"][0] == pytest.approx(1.339, rel=0.001)
    assert F.life_ratio(v, 375.0, 345.0, 0.81)[0] == pytest.approx(1.6, abs=0.06)
    assert F.life_ratio(v, 375.0, 345.0, 0.81, steady=1.0)[0] == 1
    assert F.life_ratio(v, 375.0, 375.0, 0.70)[0] == pytest.approx(1)


def test_cost_agrees_with_a037(d):
    p, *_ = d
    assert np.median(F.cost(p, 0.81, 1.0)[0]) == pytest.approx(1.03, abs=0.01)
    assert np.median(F.cost(p, 0.81, 1.11)[0]) == pytest.approx(1.0, abs=0.01)
    assert F.tie_power(p) == pytest.approx(0.70, abs=0.08)


def test_order_of_ratios_and_costs(d):
    p, v, t0, t = d
    m = [np.median(F.cost(p, 0.81, F.life_ratio(v, t0, t, 0.81, steady=s))[0]) for s in (0, 0.4, 0.8, 1.0)]
    assert m == sorted(m)


def test_real_lives_without_other_causes_match_plain_life(d):
    p, *_ = d
    q = dict(p, film_life=np.full(4000, 20.0))
    assert np.median(F.cost_of_lives(q, 20, 1.5, 1e9)) == pytest.approx(np.median(F.cost(q, 0.81, 1.5)[0]), rel=1e-6)


def test_healing_limits():
    assert F.heal_days(400) == pytest.approx(0.5 / 24)
    assert F.heal_days(345) > F.heal_days(375)


def test_error_falls_with_samples_and_runs():
    e = lambda **k: F.error_of_test(**k)[0]
    assert e(n=16) < e(n=8) < e(n=4)
    assert e(runs=8) == pytest.approx(e(runs=2) / 2)
    assert e(mesh=False) > e()


def test_formula_against_drawn_tests():
    mean, spread, true = F.simulate_test(reps=300)
    assert mean == pytest.approx(true, abs=0.03)
    assert spread == pytest.approx(F.error_of_test(spread=0.4)[0], rel=0.25)


def test_power_limits():
    assert F.power(0.1, 1.11) == pytest.approx(0.05, abs=0.001)
    assert F.power(0.01, 1.5) == pytest.approx(1)
