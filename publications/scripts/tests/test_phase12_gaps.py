import sys
from pathlib import Path

import numpy as np
import pytest

sys.path.insert(0, str(Path(__file__).parent.parent))
import lunar_catch_model as lc
import power_link_model as pl
import swarm_buildup_model as sb


# ── power link ──
def test_gross_power_is_4_9_TW():
    assert pl.GROSS_W / 1e12 == pytest.approx(4.86, abs=0.01)


def test_chain_is_product_of_stages_and_bounded():
    lo = np.prod([pl.STAGE[s][0] for s in pl.CHAINS["direct_relay"]])
    hi = np.prod([pl.STAGE[s][2] for s in pl.CHAINS["direct_relay"]])
    e = pl.chain_efficiency("direct_relay", 4000)
    assert lo < e.min() and e.max() < hi
    assert np.median(e) > np.median(pl.chain_efficiency("aggregator_relay", 4000)) * 3


def test_optics_stage_follows_the_emitter_model():
    """STAGE['optical_path'] and the build-up model's link range are fits to membrane_emitter_model; catch drift."""
    import membrane_emitter_model as me
    rx = pl.optical_spot(pl.distances().max(), pl.EMITTER, 1e-9)
    r = me.link_with_emitter(8000, d_emit=pl.EMITTER, d_rx=rx)
    q = lambda x: np.percentile(x, [10, 50, 90])
    assert q(pl.tri(np.random.default_rng(0), "optical_path", 20_000)) == pytest.approx(q(r["optics"]), rel=0.02)
    chain = q(pl.chain_efficiency("direct_relay"))
    assert chain == pytest.approx(q(r["eff"]), rel=0.03)
    heat = pl.tri(np.random.default_rng(99), "film_heat", 20_000)
    assert q(np.random.default_rng(0).triangular(*sb.RANGES["eff"], 20_000)) == pytest.approx(q(pl.chain_efficiency("direct_relay") * heat), rel=0.03)


def test_smaller_emitter_needs_a_larger_heavier_receiver():
    a, b = pl.relay(1e9, 10), pl.relay(1e9, 10, emitter=240)
    assert a["rx_d"] == pytest.approx(6520, abs=20) and b["rx_d"] == pytest.approx(3768, abs=20)
    # by hand: 33.4 km2 x 1 kg + 10 x 0.778 km2 x 6 kg = 80 kt, and radiators for the transmitters' heat
    assert (a["parts"]["receiver"] + a["parts"]["transmitter"]) / 1e6 == pytest.approx(80, abs=1)
    rf = 10e9 / np.prod([pl.STAGE[k][1] for k in ("rf_collection", "atmosphere_rf", "rectenna", "grid")])
    heat = rf * (1 / np.prod([pl.STAGE[k][1] for k in ("dc_dc", "dc_to_rf", "antenna")]) - 1)
    assert a["extra_radiator"] >= heat / (2 * 0.88 * pl.SIGMA * 360**4) * 0.999


def test_emitter_sheet_slows_the_build_up():
    a, b = (sb.study(300, target_nodes=1280, station_lead=20, extra_area=x)["1000GW"]["never"] for x in (0, 11_310))
    assert b > a


def test_every_stage_has_a_source_note():
    assert set(pl.STAGE) == set(pl.SOURCE) and all(a <= b <= c for a, b, c in pl.STAGE.values())


def test_distance_range():
    d = pl.distances() / pl.AU
    assert d.min() == pytest.approx(0.3, abs=1e-3) and d.max() == pytest.approx(1.7, abs=1e-3)


def test_microwave_pair_respects_beam_limit_and_diffraction():
    rect, tx = pl.microwave_pair(1e9)
    w = rect / 2 / np.sqrt(-np.log(0.1) / 2)
    assert 2 * 1e9 / 0.8 / (np.pi * w**2) == pytest.approx(pl.P_LIMIT, rel=1e-6)
    r2, t2 = pl.microwave_pair(4e9)
    assert r2 == pytest.approx(2 * rect) and t2 == pytest.approx(tx / 2)


def test_relay_energy_balance():
    r = pl.relay(1e9, 3)
    assert r["light_in"] * np.prod([pl.STAGE[k][1] for k in pl.CHAINS["direct_relay"][2:]]) == pytest.approx(3e9)
    assert r["waste"] < r["light_in"]


# ── build-up ──
def mode(**kw):
    return {**{k: np.array([v[1]], float) for k, v in sb.RANGES.items()}, **{k: np.array([v], float) for k, v in kw.items()}}


def test_more_factories_help_1TW_but_delay_the_first_100GW():
    """Copying uses capacity that would otherwise make collectors, so a bigger target delays first power.
    With the link of 2026-12-23; with the sourced one neither fleet reaches 1 TW (next test)."""
    a = sb.run(mode(eff=0.097), target_nodes=640, station_lead=20)[0]
    b = sb.run(mode(eff=0.097), target_nodes=1280, station_lead=20)[0]
    assert b[1000][0] < a[1000][0] and b[100][0] >= a[100][0]


def test_sourced_link_needs_more_than_1280_factories_for_1TW():
    assert np.isinf(sb.run(mode(), target_nodes=1280, station_lead=20)[0][1000][0])
    assert np.isfinite(sb.run(mode(), target_nodes=5120, station_lead=20)[0][1000][0])


def test_steady_state_matches_replacement_balance():
    p = mode()
    _, _, end = sb.run(p, target_nodes=320, station_lead=20, years=200)
    made = 320 * p["film"] * 365 * p["uptime"] / 5e4 * (1 - p["fail"] * p["t_copy"])
    assert end["collectors"][0] == pytest.approx((made * p["life"])[0], rel=0.02)


def test_five_factories_that_never_copy_never_reach_100GW():
    assert np.isinf(sb.run(mode(), copies=False, station_lead=20)[0][100][0])


def test_step_size_does_not_matter():
    a = sb.run(mode(), target_nodes=1280, station_lead=20)[0][100][0]
    b = sb.run(mode(), target_nodes=1280, station_lead=20, dt=0.05)[0][100][0]
    assert a == pytest.approx(b, abs=0.6)


# ── catching ──
@pytest.fixture(scope="module")
def shot():
    return lc.aim("EML2", 2, 0.0, 1)


def test_aimed_shot_hits_and_is_converged(shot):
    tp, _ = lc.target("EML2", 2 * lc.DAY, 0.0)
    for tol in (1e-10, 1e-12):
        y = lc.fly((shot["theta"], shot["v"]), 2 * lc.DAY, 0.0, 1, tol)
        assert np.hypot(*(y[:2] - tp)) < 20


def test_l2_arrival_speed_near_the_published_200_m_s(shot):
    assert 0.15 < shot["arrive"] < 0.35


def test_miss_is_linear_in_speed_error(shot):
    k = lc.sensitivity("EML2", shot)["km_per_cm_s"]
    y0 = lc.fly((shot["theta"], shot["v"]), 2 * lc.DAY, 0.0, 1)[:2]
    y1 = lc.fly((shot["theta"], shot["v"] + 5e-5), 2 * lc.DAY, 0.0, 1)[:2]
    assert np.hypot(*(y1 - y0)) == pytest.approx(5 * k, rel=0.1)


def test_catcher_load():
    r = lc.catcher_load(20, 100, 200)
    assert r["newton"] == pytest.approx(111.1, abs=0.1) and r["cargo_t_yr"] == pytest.approx(17532)
