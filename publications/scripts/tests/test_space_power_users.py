import numpy as np, pytest
import earth_power_options as E
import swarm_orbit_model as O
import space_power_users_model as U


@pytest.fixture(scope="module")
def p():
    return U.draw(3000, 2)


def test_draws_of_the_older_models_are_untouched(p):
    old = O.draw(3000, 2)
    assert np.allclose(p["film_kg"], old["film_kg"]) and np.allclose(p["cell_eff"], old["cell_eff"])


def test_hand_calculation(p):
    made, sent = U.swarm_power(p)
    assert np.median(made) == pytest.approx(3.1e12, rel=0.05)
    assert np.median(sent) == pytest.approx(0.37e12, rel=0.1)
    assert np.median(U.array(p, 1.0)["kg"]) * 1e3 == pytest.approx(0.75, rel=0.2)
    assert np.median(U.beam(p, 1.0, 1e10)["kg"]) * 1e3 == pytest.approx(15, rel=0.3)


def test_arrays_grow_with_distance_squared(p):
    a, b = (np.median(U.array(p, d)["kg"]) for d in (5.0, 10.0))
    assert b / a == pytest.approx(4, rel=0.15)


def test_large_user_reaches_the_laser_step_of_the_older_model(p):
    """With a full receiver the chain is the one of earth_power_options, but for power conversion (dc_dc) and heat."""
    x = U.beam(p, 1.0, 1e12, share=1.0)["step"] / p["dc_dc"]
    assert np.median(x) == pytest.approx(np.median(E.laser_step(p, U.HOME)[0]), rel=0.25)


def test_energy_is_not_created(p):
    for w in (1e6, 1e10):
        for d in (0.4, 1.0, 30.0):
            b = U.beam_free(p, d, w)
            assert (b["step"] < p["dc_to_laser"] * p["laser_pv"]).all() and (b["units"] > 0).all()


def test_small_far_user_cannot_be_served(p):
    """1 MW at Neptune: the spot is far wider than any sensible receiver, so a reactor must win."""
    assert U.winner(U.options(p, 30.0, 1e6, free=True))["S"] == 0


def test_beam_wins_when_mass_at_the_user_is_priceless(p):
    assert U.winner(U.options(p, 1.52, 1e12, k=1e5, free=True))["S"] > 0.95


def test_free_source_is_never_worse(p):
    assert (U.beam_free(p, 5.2, 1e9)["cost"] <= U.beam(p, 5.2, 1e9)["cost"] + 1e-15).all()


def test_common_price_drops_out(p):
    """Twice the price per kg for everything leaves the ranking alone: costs are linear in kg with one price."""
    o = U.options(p, 5.2, 1e10)
    assert np.allclose(U.array(p, 5.2, 2.0)["cost"], 2 * o["A"]["cost"])


def test_reactor_anchors(p):
    z = U.draw(500, 1, reactor_kg=16.0)
    assert U.reactor(z, 1e5)["kg"][0] * 1e3 == pytest.approx(150, rel=0.05)
    assert U.reactor(z, 1e9)["kg"][0] * 1e3 == pytest.approx(16)


def test_carried_power():
    w, prop = U.carried(6e3, 365, 2500)
    assert w == pytest.approx(3.4, rel=0.03) and prop == pytest.approx(0.217, rel=0.01)


def test_growth():
    assert U.growth_needed(100, 2030, 200, 2040) == pytest.approx(0.0718, abs=1e-3)


def test_sheet_is_sized_to_the_electricity_everywhere(p):
    """Laser sheet per watt made must be the same at every distance; the first version charged far arrays for an idle sheet."""
    per_w = []
    for r in (0.7, 0.81, 1.0, 1.52):
        z = dict(p, emitter_kg=p["emitter_kg"] + 1.0)
        (a, w), (b, _) = U.collector(p, r), U.collector(z, r)
        trip = np.exp(U.O.spiral(r) / (U.O.G0 * p["isp"])) if r != 1.0 else 1.0
        per_w.append(np.median((b - a) / trip / w))
    assert np.allclose(per_w, per_w[0], rtol=1e-6)
