import numpy as np
import pytest
import plain_collector_model as P


def test_same_draws_and_order():
    r = P.compare(2000)
    a, b = r["with sheet"], r["plain"]
    assert (b["t"] < a["t"]).all() and (b["machine_years"] < a["machine_years"]).all()
    assert b["first_1000_usd"] / a["first_1000_usd"] == pytest.approx(b["t"] / a["t"])


def test_masses_come_from_the_draws():
    r = P.compare(500)
    m = P.M.draw(500, 203)
    assert r["plain"]["t"] == pytest.approx(r["film_kg_m2"] * 50 + m["bus_t"])
    assert P.F.draw(500, 3)["t_load"] == pytest.approx(r["plain"]["t"])


def test_common_film_by_hand():
    lo, hi = np.percentile(P.common_film(20000), [1, 99])
    assert lo > 10 * 2.33e-3 + 25 * 2.5e-3 + 8 * 7.85e-3 + 0.01
    assert hi < 50 * 2.33e-3 + 100 * 2.5e-3 + 25 * 7.85e-3 + 0.08
