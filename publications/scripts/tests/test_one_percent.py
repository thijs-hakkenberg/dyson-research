"""A-050: growth from Phase 2 to a share of the Sun."""
import numpy as np
import pytest
import one_percent_model as M


@pytest.fixture(scope="module")
def p():
    return M.draw(400)


def one(**kw):
    base = dict(tonne_per_tpa=1, wear=0.05, delay=1e-9, seed_t=1e6, life=20, recycle=1, usable=0.5, eff=0.7, receive=0.8, mine=2, carry=0, power_part=0, refine=50, rad_share=0.2, rad_K=750, isp_kms=40)
    return M.draw(1, **{**base, **kw})


def test_size_by_hand():
    assert M.swarm_area(0.01) / M.UNIT == pytest.approx(3.69e16, rel=0.01)


def test_growth_rate_limits():
    assert M.growth_rate(one())[0] == pytest.approx(0.95, rel=1e-3)                 # no delay: P - wear
    k = M.growth_rate(one(delay=2.0))[0]
    assert k == pytest.approx(np.exp(-2 * k) - 0.05, rel=1e-6)
    assert M.growth_rate(one(tonne_per_tpa=30))[0] < 0                              # wears out faster than it copies


def test_growth_time_against_formula():
    """No wear of the swarm: t = ln(F_end/F0)/k + M/(P F_end)."""
    q = one(life=1e9, wear=1e-9, mine=0.05, carry=0.5)
    r = M.years_to(1e-4, "belt", q, dt=0.05)
    m = M.swarm_area(1e-4) * 0.62
    assert r["years"][0] == pytest.approx(np.log(m / 1e9) + 1, rel=0.03)


def test_heat_limit_by_hand():
    """Mercury: 9.03 MJ/kg, 0.7 and 0.8: 3.87 + 3.23 MJ of heat per kg launched, 2 kg launched per kg, 4 MJ of digging."""
    q = one()
    h, lifted = M.heat_per_kg(q, "Mercury")
    assert lifted[0] == pytest.approx(2.0) and h[0] == pytest.approx(2 * (3.87e6 + 3.225e6) + 4e6, rel=0.01)
    assert M.max_rate(q, "Mercury")[0] == pytest.approx(2.281e17 * M.YR / h[0], rel=0.01)
    assert M.max_rate(one(rad_K=1500), "Mercury")[0] == pytest.approx(16 * M.max_rate(q, "Mercury")[0])


def test_rock_carries_heat_off_an_asteroid():
    """Ceres: 0.13 MJ/kg to leave; warm rock takes away more than launching and digging leave."""
    assert M.max_rate(one(mine=0.05, carry=0.25), "belt")[0] > 1e25
    assert M.max_rate(one(mine=0.05, carry=0.25), "Mercury")[0] < 1e19


def test_weak_sun_slows_factories():
    q = one(power_part=0.1)
    assert M.output(q, "belt")[0] == pytest.approx(1 / (1 + 0.1 * (2.77**2 - 1)))
    assert M.output(q, "Moon")[0] == 1 and M.output(q, "Mercury")[0] > 1


def test_direct_launch_leaves_more_heat(p):
    assert np.all(M.heat_per_kg(p, "Mercury", direct=True)[0] > M.heat_per_kg(p, "Mercury")[0])


def test_more_share_takes_longer_and_step_does_not_matter(p):
    a, b = (np.median(M.years_to(s, "belt", p, areal=0.25)["years"]) for s in (1e-6, 1e-3))
    assert a < b
    c = np.median(M.years_to(1e-3, "belt", p, areal=0.25, dt=0.25)["years"])
    assert c == pytest.approx(b, rel=0.03)


def test_belt_runs_out():
    r = M.years_to(0.1, "belt", one(mine=0.05, carry=0.5))
    assert np.isinf(r["years"][0]) and r["limit"][0] == 2 and r["rock"][0] <= 0.83 * M.SOURCES["belt"]["mass"]


def test_wear_and_heat_cap_the_swarm():
    """Mercury without recycling cannot hold more than rate x life."""
    q = one(recycle=0.0, life=20.0)
    r = M.years_to(0.01, "Mercury", q, horizon=1000)
    most = M.max_rate(q, "Mercury")[0] * 20 / (M.swarm_area(0.01) * 0.62)
    assert np.isinf(r["years"][0]) and 0.5 * most < r["reached"][0] <= most


def test_dimming_matches_theory():
    """Circles of one tilt: density at the plane is 2/(pi sin i) of the even spread."""
    for i in (30, 90):
        assert M.earth_dimming(0.01, i) == pytest.approx(0.01 * 2 / np.pi / np.sin(np.radians(i)), rel=0.03)


def test_hits():
    assert M.hit_years(1.0, r=1.0) == pytest.approx(0.16)                           # Lacki 2025, table 1, Sun-like star
    assert M.dead_time_allowed(0.01) < M.dead_time_allowed(0.001)


def test_black_body():
    assert M.surface_K(5.67e-8 * 300**4 * 7, 7) == pytest.approx(300)


def test_nearer_swarm_needs_less_area():
    assert M.swarm_area(0.01, 0.405) == pytest.approx(M.swarm_area(0.01) / 4)
