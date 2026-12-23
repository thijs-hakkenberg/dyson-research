import numpy as np, pytest
import earth_power_options as E


@pytest.fixture(scope="module")
def p():
    return E.draw(4000, 2)


def test_sunlight_alone_sets_the_break_even_before_heat(p):
    # twice the light at 0.7 AU: 0.49 against an array that tracks the Sun
    assert np.allclose(E.break_even(p, heat=False), 0.7**2 * E.GEO_SUNLIT)
    fixed = np.median(E.break_even(p, "geo_fixed", heat=False))
    assert 0.25 < fixed < 0.30


def test_heat_raises_the_break_even(p):
    assert (E.break_even(p) > E.break_even(p, heat=False)).all()


def test_break_even_is_where_the_routes_tie(p):
    b = E.break_even(p)
    down = E.downlink(p)
    assert np.allclose(E.film_output("swarm", p)[0] * b * down, E.route("geo_tracking", p)["w_per_m2"])


def test_cell_balance_closes():
    t, e = E.cell(2778.0, 0.35, 0.0025, 0.9, 0.88)
    assert 2 * 0.88 * E.SIGMA * t**4 == pytest.approx((0.9 - e) * 2778.0, rel=1e-4)
    assert 350 < t < 375 and e < 0.35


def test_fixed_array_limits():
    assert E.fixed_share(1.0) == pytest.approx(2 / np.pi * 0.958, abs=0.005)
    assert E.fixed_share(0.0) == pytest.approx(1 / np.pi * 0.958, abs=0.005)


def test_same_terms_for_the_space_routes(p):
    # without the laser step, the relay and the pointing difference the swarm would simply get 2.04 times more
    q = dict(p, dc_to_laser=np.ones(4000), optical_path=np.ones(4000), laser_pv=np.ones(4000))
    a, b = E.route("swarm", q, heat=False), E.route("geo_tracking", q, heat=False)
    assert np.allclose(a["w_per_m2"] / b["w_per_m2"], 1 / 0.49 / E.GEO_SUNLIT)


def test_draw_stays_in_range_and_fixing_one_leaves_the_rest(p):
    for k, (lo, _, hi, _) in E.INPUT.items():
        assert p[k].min() >= lo * 0.999 and p[k].max() <= hi * 1.001
    z = E.draw(4000, 2, dc_to_laser=0.7)
    assert np.array_equal(z["laser_pv"], p["laser_pv"]) and (z["dc_to_laser"] == 0.7).all()
    with pytest.raises(KeyError):
        E.draw(10, nonsense=1)


def test_every_input_has_a_source_or_says_assumed():
    assert all(len(v[3]) > 10 for v in E.INPUT.values())


def test_shadow_shrinks_with_distance_and_has_the_right_limit():
    near, far = E.shadowed(61.0), E.shadowed(2000.0)
    assert near > 0.5 and far < 0.05
    assert near < 1 - (E.M.orbit()["alpha"] < np.pi / 2).mean()     # never more than the time Earth is on the sunny side


def test_tiles_have_to_steer():
    slope, lobe, kept = E.tile_steering(4000)
    assert np.median(slope) > 50 * np.median(lobe) and kept < 0.01


def test_swarm_does_not_win_on_the_project_figures(p):
    a, b = E.route("swarm", p), E.route("geo_tracking", p)
    assert (a["usd_per_w"] < b["usd_per_w"]).mean() < 0.01
