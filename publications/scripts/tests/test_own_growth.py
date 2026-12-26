import numpy as np
import pytest
import own_growth_model as M


def test_chain_adds_up_to_the_final_dollar():
    """Everything that is not bought from another industry is value added; over the whole chain it must come back to one dollar."""
    y = M.tables()["years"]["2017"]
    x, use = np.array(y["output"]), np.array(y["use"])
    full, direct = M.chain(2017)
    assert direct.sum() == pytest.approx(1, abs=1e-6)
    assert (full * (1 - use.sum(0) / x)).sum() == pytest.approx(1, abs=0.03)
    assert 1.5 < full.sum() < 3


def test_stock_matches_the_national_total():
    net = M.stock(2017, 15, net=True)
    t = M.tables()
    assert sum(v["equipment"]["2017"] for v in t["stock"].values()) == pytest.approx(6.77e6, rel=0.01)
    assert M.stock(2017, 15).sum() > net.sum()


def test_growth_by_hand():
    assert M.growth(2.0, 0.1, 0.0) == pytest.approx(0.4)
    g = float(M.growth(1.2, 0.07, 1.0))
    assert (g + 0.07) * np.exp(g) * 1.2 == pytest.approx(1, abs=1e-6)


def test_simulated_industry_grows_at_the_solved_rate():
    """Second method: machines made each month start work after the delay and wear out."""
    K, d, L, dt = 1.2, 0.07, 1.0, 1 / 200
    lag = int(L / dt)
    s, made = [1.0], []
    for i in range(int(40 / dt)):
        made.append(s[-1] / K)
        s.append(s[-1] + dt * ((made[i - lag] if i >= lag else 0) - d * s[-1]))
    g = np.log(s[-1] / s[-1 - int(5 / dt)]) / 5
    assert g == pytest.approx(float(M.growth(K, d, L)), rel=0.01)


def test_more_burden_is_slower():
    K = [M.years_of_stock(scope="direct")[0], M.years_of_stock()[0], M.years_of_stock(robot=1.0)[0], M.years_of_stock(robot=1.0, buildings=True)[0]]
    assert K == sorted(K)
