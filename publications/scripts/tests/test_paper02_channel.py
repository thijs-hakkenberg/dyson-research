"""The channel of the Paper 02 models advances with time only, and the sizing agrees with ns-3 (A-034)."""
from __future__ import annotations

import json

import numpy as np
import pytest

import analyse_ns3_tdma_study as ns3
import packet_level_tdma as pkt
import tdma_slot_sim as slot

EXPECTED_LOSSES = 99 * (0.05 / 0.55 * 0.90 + 0.50 / 0.55 * 0.01)  # hand calculation: 9.0 of 99 members


def extra_slots(result: dict) -> float:
    """Mean number of retry slots per cycle, read from the airtime."""
    return result["ingress_mean_ms"] / result["slot_duration_ms"] - 99


# These three use nothing that the models lacked before the repair, so they can be run on the old files. They fail there.
def test_packet_model_loses_the_long_run_share_of_first_sends():
    r = pkt.run_packet_level_simulation(pkt.PacketLevelConfig(phy_rate_bps=30_000, n_retransmissions=1), 4000)
    assert extra_slots(r) == pytest.approx(EXPECTED_LOSSES, abs=0.25)  # was 6.8


def test_slot_model_loses_the_long_run_share_of_first_sends():
    r = slot.run_tdma_simulation(slot.TDMAConfig(n_retransmissions=1, ge_coherence_slots=1), 4000)
    assert extra_slots(r) == pytest.approx(EXPECTED_LOSSES, abs=0.25)


def test_thirty_kbps_with_one_retry_misses_what_ns3_and_the_binomial_count_say():
    r = pkt.run_packet_level_simulation(pkt.PacketLevelConfig(phy_rate_bps=30_000, n_retransmissions=1), 4000)
    assert r["deadline_miss_rate"] == pytest.approx(0.6828, abs=0.04)  # was 0.37
    assert r["deadline_miss_rate"] == pytest.approx(ns3.binomial_miss(30), abs=0.04)


def test_channel_path_does_not_depend_on_what_happens_to_packets():
    import gilbert_elliott as ge

    paths = []
    for loss in (0.0, 0.5, 1.0):
        rng, good, path = np.random.default_rng(1), np.ones(50, dtype=bool), []
        for _ in range(200):
            good, _, _ = ge.run_cycle(good, rng, p_G=loss, p_B=loss, p_GB=0.05, p_BG=0.5, retries=2,
                                      p_step_per_retry=0.3)
            path.append(good.copy())
        paths.append(np.array(path))
    assert (paths[0] == paths[1]).all() and (paths[0] == paths[2]).all()


@pytest.mark.parametrize("retries,fresh", [(0, False), (1, False), (1, True), (2, False), (2, True)])
def test_simulated_delivery_is_the_exact_one(retries, fresh):
    import gilbert_elliott as ge

    cfg = pkt.PacketLevelConfig(phy_rate_bps=35_000, n_retransmissions=retries, step_per_retry=fresh)
    assert pkt.run_packet_level_simulation(cfg, 4000)["delivery_rate"] == pytest.approx(
        ge.delivery(retries, fresh), abs=0.003)


def test_recovery_time_limits_and_hand_calculation():
    import gilbert_elliott as ge

    # one state, no retry: a geometric wait
    assert ge.recovery_cdf(0, 3, p_G=0.5, p_B=0.5) == pytest.approx([0.5, 0.75, 0.875])
    # no retry, first cycle: P(lost and lost again) / P(lost)
    b = 1 / 11
    twice = b * 0.9 * (0.5 * 0.9 + 0.5 * 0.01) + (1 - b) * 0.01 * (0.05 * 0.9 + 0.95 * 0.01)
    assert 1 - ge.recovery_cdf(0, 1)[0] == pytest.approx(twice / (b * 0.9 + (1 - b) * 0.01))


def test_sizing_by_hand_at_35_kbps():
    import tdma_sizing as ts

    # slot 2460/35 + 9.7 = 79.986 ms; rest (4800 + 704 + 32 + 99 * 16) / 35 + 4 = 207.4 ms
    assert ts.COLD.slot(35) == pytest.approx(79.986, abs=1e-3)
    assert ts.COLD.margin(35) == pytest.approx(10_000 - 99 * 79.9857 - 207.43, abs=0.1)
    assert ts.TRACKING.gamma(30) == pytest.approx(68.267 / 86.7, abs=1e-4)


def test_old_rate_formula_is_an_identity():
    import tdma_sizing as ts

    assert [ts.heuristic_rate(r) for r in (24, 30, 80)] == pytest.approx([24, 30, 80])


def test_both_slot_programs_agree():
    import tdma_alternative_designs as alt
    import tdma_sizing as ts

    rows = alt.generate_comparison_table()
    for row, s in zip(rows, (ts.COLD, ts.BURST, ts.TRACKING, ts.BITMAP)):
        assert row["min_phy_rate_kbps"] == pytest.approx(s.min_rate(False), abs=0.02)
        assert row["gamma_per_rate"][35.0] == pytest.approx(s.gamma(35))
        assert row["margin_at_35kbps_pct"] == pytest.approx(s.margin(35) / 100, abs=0.01)


def test_stored_results_support_the_paper():
    with open(ns3.ROOT / "data" / "paper02-model-check" / "results.json") as f:
        res = json.load(f)
    for r in res["against_ns3"]:
        # 31 kbps sits on a slot boundary: ns-3 sends whole bytes and has one spare slot fewer
        assert r["python_miss"] == pytest.approx(r["ns3_miss"], abs=0.11 if r["rate_kbps"] == 31 else 0.025)
        assert r["python_delivery"] == pytest.approx(r["ns3_delivery"], abs=0.003)
    slow = {(r["rate_kbps"], r["acq_ms"]): r["ns3_miss"] for r in res["sizing_against_ns3"]
            if r["setting"] == "slow-acquisition"}
    assert slow[35, 10] < 0.01 < slow[35, 10.5] and slow[35, 19] > 0.8 and slow[40, 15] == 0
    des = res["recovery"]["des"]
    assert [round(des[p]["p95"]) for p in ("0.5", "0.2", "0.1")] == [4, 7, 10]
