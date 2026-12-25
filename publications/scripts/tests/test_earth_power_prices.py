import numpy as np, pytest
import earth_power_options as E
import earth_power_prices as P


@pytest.fixture(scope="module")
def p():
    return P.draw(4000, 2)


def test_physics_and_masses_are_those_of_the_old_model(p):
    old, s = E.route("geo_tracking", E.draw(4000, 2)), P.space("geo_tracking", p)
    assert np.allclose(s["kg_per_kw"] * p["avail"], old["kg_per_w"] * 1e3)


def test_old_prices_give_the_old_answer():
    """$7.3 per W for the arrays and $15 for the swarm, published on 2026-12-24."""
    z = E.draw(20_000, 1)
    p = P.draw(20_000, 1, rect_usd_w=z["rectenna_usd_w"], avail=1.0, emitter_kg=z["emitter_kg"])
    for k in ("geo_tracking", "swarm"):
        s = P.space(k, p, price=p["space_usd_kg"], film_usd=p["film_usd"])
        assert np.allclose(s["usd_per_w"], E.route(k, z)["usd_per_w"])


def test_hand_calculation(p):
    x = P.space("geo_tracking", p, price=1000.0)
    assert np.allclose(x["usd_per_w"], x["kg_per_kw"] + p["rect_usd_w"] / p["avail"])
    assert np.median(P.earth_price(p)) == pytest.approx((700 + 400 * 1.7) * 1.1 + 330, rel=0.15)


def test_break_even_closes(p):
    s, g = P.space("geo_tracking", p), P.ground(p, 2035)["ordinary"]
    assert np.allclose(s["fixed"] + s["slope"] * P.earth_price(p), s["usd_per_mwh"])
    assert np.allclose(P.space("geo_tracking", p, price=P.tie_price(s, g))["usd_per_mwh"], g["usd_per_mwh"])
    z = P.space("geo_tracking", dict(p, launch=P.tie_launch(p, s, g)))
    assert np.allclose(z["usd_per_mwh"], g["usd_per_mwh"])


def test_free_kilograms_leave_the_rectenna(p):
    a, b = P.space("swarm", p, price=0.0), P.space("geo_tracking", p, price=0.0)
    assert np.allclose(a["usd_per_mwh"], b["usd_per_mwh"]) and np.allclose(a["usd_per_mwh"], a["fixed"])


def test_ground_reproduces_irena():
    # Al Dhafra: $5.94G for 1 GW, 5%, 20 years, about 2.25% a year: IRENA says $70/MWh
    assert 5.94 * (P.crf(20) + 0.0225) / P.HOURS == pytest.approx(70, abs=1)
    assert P.to_rate(69, 0.075) == pytest.approx(58.8, abs=0.1) and P.to_rate(54, 0.05) == 54


def test_mass_factor_and_rate(p):
    s, h = P.space("geo_tracking", p), P.space("geo_tracking", p, mass=0.5)
    assert np.allclose(h["kg_per_kw"], s["kg_per_kw"] / 2) and np.allclose(h["fixed"], s["fixed"])
    assert (P.space("geo_tracking", p, rate=0.10)["usd_per_mwh"] > s["usd_per_mwh"]).all()


def test_ranges_and_same_draws_in_both_eras(p):
    for k, v in {**P.EARTH["mature"], **P.SHARED}.items():
        assert p[k].min() >= v[0] * 0.999 and p[k].max() <= v[2] * 1.001 and len(v[3]) > 10
    t = P.draw(4000, 2, "today")
    assert np.array_equal(t["film_kg"], p["film_kg"]) and np.array_equal(t["g_desert"], p["g_desert"])
    with pytest.raises(KeyError):
        P.draw(10, nonsense=1)
