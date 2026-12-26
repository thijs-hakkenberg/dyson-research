import numpy as np
import pytest

import material_demand_model as M


@pytest.fixture(scope="module")
def p():
    return M.draw(3000, 1)


def modes():
    return M.draw(3, 1, **{k: v[1] for k, v in M.INPUT.items()})


def test_unit_mass_is_the_plans_31_t(p):
    lo, mid, hi = np.percentile(M.unit(p).sum(0), [10, 50, 90])
    assert mid == pytest.approx(31, rel=0.05) and 21 < lo < 25 and 41 < hi < 47


def test_phase1_against_hand_calculation():
    d = M.demand("C", modes(), 0)
    one = M.unit(modes()).sum(0)
    assert d["p1"].sum(0) == pytest.approx(1000 * one + 1500)
    assert d["p1_year"].sum(0) == pytest.approx(900 * one / 9.5)


def test_mass_is_conserved_over_classes_and_linear_in_size(p):
    a, b = M.demand("C", p, 1e4), M.demand("C", p, 1e5)
    assert np.allclose(b["p2"], 10 * a["p2"])
    for k, s in M.MADE_OF.items():
        assert np.allclose(p["is_" + k].sum(0), 1) and sum(s) == pytest.approx(1)
        assert p["is_" + k].mean(1) == pytest.approx(np.array(s), abs=0.01)


def test_nothing_in_nothing_out(p):
    assert np.all(M.demand("C", p, 0)["p2"] == 0)


def test_closure_limits(p):
    m = M.unit(p)
    assert np.allclose(M.closure(m, np.ones_like(m)), 1) and np.allclose(M.closure(m, np.zeros_like(m)), 0)
    assert np.all(M.closure(m, p["moon_now"]) < M.closure(m, p["moon_new"]))


def test_carbon_for_polyimide():
    t, e = M.soil_for(M.POLYIMIDE, M.SOIL)
    assert e == "C" and t == pytest.approx(0.691 / 124e-6)
    t, e = M.soil_for(M.POLYIMIDE, M.CI)
    assert e == "N" and 20 < t < 30
    c, h, n, o = 22 * 12.011, 10 * 1.008, 2 * 14.007, 5 * 15.999
    assert M.POLYIMIDE["C"] == pytest.approx(c / (c + h + n + o), abs=0.001)


def test_lunar_cost_against_hand_calculation():
    """17,500 t a year with every input at its mode, by hand."""
    plant, drv = 0.25 * 17500, 600.0
    power = 17500e3 * 2.88e6 / 0.70 / 3.156e7 / 1e3
    m = plant + drv + power * 20 / 1e3
    fab = 40e3 * (m / 25) ** np.log2(0.8)
    copy = (fab + 4000) * m * 1e3
    dev = 90e3 * 25e3 * (m / 25) ** 0.5
    crf = 0.05 / (1 - 1.05 ** -15)
    usd = (dev + copy) * 1.05**1.5 * crf + 0.06 * copy + 50e6 * 35**0.6 + 5e9 * 0.5**0.7 * (1.05**1.5 * crf + 0.06)
    assert M.lunar_stock(modes(), 17500.0)[0] == pytest.approx(usd / 17500e3, rel=0.01)
    assert 700 < usd / 17500e3 < 1100
    assert M.earth_stock(modes())[0] == pytest.approx((8 + 640) * 1.1)


def test_cost_falls_with_tonnage_and_rocket_wins_only_when_small(p):
    c = np.array([np.median(M.lunar_stock(p, t)) for t in (1e3, 1e4, 1e5, 1e6)])
    assert np.all(np.diff(c) < 0)
    r = lambda t: (M.lunar_stock(p, t, "rocket") < M.lunar_stock(p, t)).mean()
    assert r(1e3) > 0.8 and r(1e5) < 0.01


def test_break_even_moves_the_right_way():
    be = [np.median(M.break_even(z, lambda t: M.lunar_stock(z, t), M.earth_stock(z))) for z in (M.draw(1000, 1, launch=float(L)) for L in (200, 400, 1000))]
    assert be[0] > be[1] > be[2]
    free = M.draw(1000, 1, launch=1.0, stock_usd=3.0)
    assert np.isinf(M.break_even(free, lambda t: M.lunar_stock(free, t), M.earth_stock(free))).mean() > 0.99


def test_cash_flows_agree_with_the_annuity(p):
    a, b = M.lunar_stock(p, 5e4) / M.earth_stock(p), M.campaign(p, 5e4, 0)
    assert np.median(b / a) == pytest.approx(1, abs=0.06)
    assert np.all(M.campaign(p, 5e4, 10.0) > b)


def test_nothing_made_in_space_is_import_only(p):
    high = p["launch"] * p["to_high"]
    imported = (p["hw"] * p["import_usd"] + high) * (1 + p["insurance"])
    assert np.allclose(M.space_finished(p, 1e9, 1e-9), imported, rtol=0.05)


def test_same_seed_same_draws():
    a, b = M.draw(100, 5), M.draw(100, 5, launch=400.0)
    assert np.array_equal(a["plant"], b["plant"]) and np.array_equal(a["is_film"], b["is_film"])
