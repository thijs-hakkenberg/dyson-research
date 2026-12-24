import numpy as np, pytest
import earth_power_options as E
import power_link_model as pl


@pytest.fixture(scope="module")
def p():
    return E.draw(4000, 2)


def test_sunlight_alone_sets_the_break_even_before_heat(p):
    # twice the light at 0.7 AU: 0.49 against an array that tracks the Sun, less what a one-axis array misses
    assert np.allclose(E.break_even(p, heat=False), 0.7**2 * E.GEO_SUNLIT * p["track_sun"])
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
    q = dict(p, dc_to_laser=np.ones(4000), optical_path=np.ones(4000), laser_pv=np.ones(4000), rx_fill=np.ones(4000), light_slope=np.zeros(4000),
             track_sun=np.ones(4000))
    a, b = E.route("swarm", q, heat=False), E.route("geo_tracking", q, heat=False)
    assert np.allclose(a["w_per_m2"] / b["w_per_m2"], 1 / 0.49 / E.GEO_SUNLIT)


def test_draw_stays_in_range_and_fixing_one_leaves_the_rest(p):
    for k, (lo, _, hi, *_) in E.INPUT.items():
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


def test_old_ranges_give_the_old_answer():
    """Medians published on 2026-12-23: 61 and 188 W/m2, $10.5 and $6.3 per W."""
    z = E.draw(20_000, 1, E.OLD)
    a, b = E.route("swarm", z), E.route("geo_tracking", z)
    assert np.median(a["w_per_m2"]) == pytest.approx(60.80, abs=0.01) and np.median(b["w_per_m2"]) == pytest.approx(187.87, abs=0.01)
    assert np.median(a["usd_per_w"]) == pytest.approx(10.529, abs=0.001) and np.median(b["usd_per_w"]) == pytest.approx(6.259, abs=0.001)


def test_stages_shared_by_both_routes_move_the_ratio_only_through_the_relay_cells(p):
    # better rectennas help both routes; the swarm gains a little more because its relay cells run cooler
    lo, hi = (E.versus(E.draw(4000, 2, rectenna=x))["w_per_m2"][1] for x in (0.6, 0.85))
    assert lo < hi < 1.15 * lo


def test_weak_light_follows_the_diode_law():
    # 1 kT/q per factor e at 298 K over 0.88 V per junction
    assert E.INPUT["light_slope"][1] == pytest.approx(8.617e-5 * 298 / 0.88, abs=5e-4)


def test_link_model_and_route_model_agree(p):
    """power_link_model carries the same link as one chain, with relay heat and weak light as a fitted stage."""
    q = lambda x: np.percentile(x, [10, 50, 90])
    z = E.draw(20_000, 3)
    step, _ = E.laser_step(z)
    fit = lambda k: q(E.np.random.default_rng(0).triangular(*pl.STAGE[k], 20_000))
    assert fit("relay_derate") == pytest.approx(q(step / (z["dc_to_laser"] * z["optical_path"] * z["rx_fill"] * z["laser_pv"])), rel=0.02)
    assert fit("film_heat") == pytest.approx(q(E.film_output("swarm", z)[0] / E.film_output("swarm", z, heat=False)[0]), rel=0.02)
    assert q(pl.chain_efficiency("direct_relay")) == pytest.approx(q(E.route("swarm", z)["link"]), rel=0.08)


def test_relay_mass_is_the_same_in_both_models(p):
    step, _ = E.laser_step(p)
    pv = step / (p["dc_to_laser"] * p["optical_path"])
    r = pl.relay(1e9, 10, pv=pv, rf=p["dc_dc"] * p["dc_to_rf"] * p["antenna"], ground=p["rf_collection"] * p["atmosphere_rf"] * p["rectenna"] * p["grid"],
                 kg_rx=p["rx_kg"], kg_tx=p["tx_kg"], kg_rad=p["rad_kg"], joint=1 + p["relay_joint"] * (p["track_kg"] - 1), emit=p["emit"])
    a = E.route("swarm", p)
    film = p["film_kg"] / a["w_per_m2"]
    sheet = p["emitter_kg"] * np.pi / 4 * E.EMITTER**2 / E.UNIT_AREA / a["w_per_m2"]
    ours = (a["kg_per_w"] - film - sheet) * 1e10
    # the route model lets the relay cells run hotter than 360 K where relay() adds a radiator
    ok = r["extra_radiator"] <= (r["light_in"] * pv - 1e10 / (p["rf_collection"] * p["atmosphere_rf"] * p["rectenna"] * p["grid"])) / (2 * p["emit"] * E.SIGMA * 360.0**4) + 1
    assert ok.mean() > 0.3 and np.allclose(ours[ok], r["mass"][ok]) and (r["mass"] >= ours * 0.999).all()


def test_a_perfect_laser_step_leaves_the_relay_and_the_emitter(p):
    a = E.versus(p, laser=np.ones(4000))
    assert a["more_per_m2"] == 1 and a["usd_per_w"][1] > 1
