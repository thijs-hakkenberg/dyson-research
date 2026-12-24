"""The stored ns-3 results agree with what Paper 02 says about them, and with an independent count."""
from __future__ import annotations

import csv

import pytest

import analyse_ns3_tdma_study as study

ROWS = {(r["label"], r["rate_kbps"]): r for r in study.summary()}


def test_summary_file_is_current():
    with open(study.DATA / "summary.csv") as f:
        stored = list(csv.DictReader(f))
    assert stored == [{k: str(v) for k, v in r.items()} for r in study.summary()]


def test_formula_matches_the_paper():
    assert [round(study.formula_gamma(r), 3) for r in (24, 30, 35)] == [0.761, 0.744, 0.732]


@pytest.mark.parametrize("rate", [20, 24, 28, 30, 32, 35, 40, 50])
def test_slot_efficiency_is_within_two_per_cent_of_the_formula(rate):
    for bits in (88, 104):
        for kind in ("fixed", "random-grid", "random-follow"):
            assert -1.5 < ROWS[f"gamma-{kind}-{bits}", rate]["gamma_difference_pct"] < 0


def test_feasibility_boundary():
    assert ROWS["loss-retx1", 24]["miss_rate"] == 1
    assert ROWS["loss-retx1", 35]["misses"] == 0 and ROWS["loss-retx1", 35]["cycles"] == 5000


def test_thirty_kbps_with_one_retry_misses_most_cycles():
    assert 0.6 < ROWS["loss-retx1", 30]["miss_rate"] < 0.75
    assert ROWS["loss-retx1", 33]["miss_rate"] < 0.01 < ROWS["loss-retx1", 32]["miss_rate"]


def test_two_retry_rounds_do_not_fit_at_35():
    assert ROWS["loss-retx2", 35]["miss_rate"] > 0.01


def test_simulated_misses_follow_the_binomial_count():
    for (label, rate), row in ROWS.items():
        if label == "loss-retx1":
            assert row["miss_rate"] == pytest.approx(study.binomial_miss(rate), abs=0.03), rate
