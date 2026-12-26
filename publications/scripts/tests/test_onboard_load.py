import numpy as np, pytest
import earth_power_prices as P
import onboard_load_model as M


@pytest.fixture(scope="module")
def p():
    return M.draw(4000, 2)


def one(**kw):
    """A single case at the modes."""
    p = M.draw(1, 1, **{k: v[1] for k, v in M.INPUT.items()}, hw=700.0)
    return {**p, **{k: np.array([float(v)]) for k, v in kw.items()}}


def test_hand_calculation_of_the_design():
    p = one()
    m = M.mass(p)
    assert m["array"][0] * 1e3 == pytest.approx(5.6, abs=0.6) and m["radiator"][0] * 1e3 == pytest.approx(6.5, abs=0.8)
    g = M.ground(p, 66.0)
    assert g["infra"][0] == pytest.approx(2.1, abs=0.1) and g["it"][0] == pytest.approx(6.9, abs=0.2)
    # space, in plain arithmetic at the modes. The design guessed 12.4 with 83% kept; losses and shadow together leave 77%
    kg = 1.17 / 250 * 1.2 + 1.17 / 943 * 5 + 0.013 - 0.002             # array, radiator, shield + bus + boards
    paid = ((kg - 0.005) * 700 + kg * 150 * 1.15 + 26) * 1.05 * 1.05**0.5
    keeps = (sum(0.92 ** (k + 0.5) * 1.05 ** -(k + 1) for k in range(5)) / 4.3295) * 0.98 * 0.955
    hand = (paid * 0.231 + 0.25) / keeps
    s = M.space(p, 150.0)
    assert s["total"][0] == pytest.approx(hand, rel=0.02)
    assert s["total"][0] / g["total"][0] == pytest.approx(1.5, abs=0.12)


def test_present_value_limits():
    assert M.pv(0.0, 5.0) == pytest.approx(1 / P.crf(5.0))
    t = (np.arange(200_000) + 0.5) * 5 / 200_000                      # against a plain sum
    s = (0.92**t * 1.05**-t).sum() * 5 / 200_000 * np.log(1.05) / 0.05
    assert M.pv(0.08, 5.0) == pytest.approx(s, rel=1e-6)


def test_radiator_balances_heat(p):
    """What leaves by radiation equals the power made plus the heat that comes in from the ground."""
    m = M.mass(p)
    out = 2 * 0.90 * p["rad_view"] * M.SIGMA * p["rad_t"] ** 4 * m["rad_m2"]
    heat_in = 2 * M.earth_view(600e3) * (0.90 * 239.0 + 0.20 * 60.0) * m["rad_m2"]
    assert np.allclose(out - heat_in, p["overhead"])
    assert M.earth_view(1e3) == pytest.approx(0.5, abs=0.02) and M.earth_view(1e10) < 1e-6


def test_published_radiator_and_array():
    """Turyshev 2026, table X, base case: 2,500 m2 and 12.5 kg/kW of radiator, 16.9 kg/kW of array."""
    net = 0.9 * 0.85 * M.SIGMA * 350**4 - 150                          # one side, as in the paper
    assert 1.25e6 / net == pytest.approx(2500, rel=0.05)
    assert 1.25 / 0.92 * (1 + 0.05 / (0.95 * 0.90)) / 0.85 * 1000 / 100 == pytest.approx(16.9, rel=0.01)
    r = one(rad_t=350.0, rad_kg=5.0, overhead=1.25, rad_view=0.85)
    assert 0.4 < M.mass(r)["radiator"][0] * 1e3 / 12.5 < 0.55          # two sides and less heat from outside: about half


def test_sunlight_against_published_geometry():
    """Dawn-dusk orbits stay out of the shadow all year from about 1,400 km (Cooper and Nikas 2026)."""
    assert M.sunlit(1420e3)[1] == 0.0 and M.sunlit(1300e3)[1] > 0
    assert np.degrees(M.sso_inclination(700e3)) == pytest.approx(98.2, abs=0.1)
    assert M.sunlit(35786e3, "equator")[1] == pytest.approx(70, abs=3)     # known: ~70 minutes at the equinox


def test_ties_close(p):
    g, s0 = M.ground(p), M.space(p, 0.0)
    L = M.tie_launch(s0, g)
    assert np.allclose(M.space(p, L)["total"], g["total"])
    h = M.tie_hardware(p, 150.0, g)
    assert np.allclose(M.space(dict(p, hw=h), 150.0)["total"], g["total"])


def test_nothing_lost_and_free_flight_leaves_the_computers():
    n = one(fail=0, lost_sats=0, early_loss=0, up=1, space_ops=0, hw=0)
    s = M.space(n, 0.0, "sun_earth_L1")
    assert s["infra"][0] == pytest.approx(0.0) and s["total"][0] == pytest.approx(M.ground(n)["it"][0])


def test_dearer_launch_never_helps(p):
    a = [np.median(M.space(p, x)["total"]) for x in (0, 20, 150, 1600)]
    assert a == sorted(a)


def test_surviving_computers_set_the_array():
    """An array that fades no faster than the computers die is not made larger."""
    assert M.mass(one(array_fade=0.03, fail=0.06))["array_m2"][0] == pytest.approx(1.17 / 250)
    assert M.mass(one(array_fade=0.08, fail=0.03))["array_m2"][0] > 1.17 / 250


def test_room_and_fleet(p):
    r = M.shell_gw(600e3, 600e3, 5e3, 50e3, 100)
    assert r["satellites"] == pytest.approx(2 * np.pi * 6978.137 / 50) and r["gw"] == pytest.approx(r["satellites"] / 1e4)
    f = M.fleet(1, p)
    assert np.allclose(f["launches"] * 100 * p["it_life"], 1e6 * M.mass(p)["total"])     # tonnes of one GW
