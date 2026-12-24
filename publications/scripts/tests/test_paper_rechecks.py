"""Rechecks of Paper 01 (A-029) and Paper 05 (A-033)."""
import numpy as np
import pytest
import isru_recheck as R
import water_recheck as W
from isru_mc import run_mc_loop, sample_mc_params
from isru_model import BASELINE, find_crossover
from water_extraction_mc import run_mc
from water_extraction_model import ASTEROID_BASELINE, LUNAR_BASELINE, npv_cost_per_kg

H = 40_000


@pytest.fixture(scope="module")
def arrays():
    return sample_mc_params(np.random.default_rng(3), 40)


@pytest.mark.parametrize("common", [False, True])
def test_fast_isru_model_agrees_with_archived_one(arrays, common):
    ns = np.arange(1, H + 1.0)
    old, _, _ = run_mc_loop(arrays, 0.05, H, common_schedule=common)
    for i in range(40):
        q = {k: float(v[i]) for k, v in arrays.items()}
        new = R.first_crossing(*R.compare(q, ns, R.unit_costs(q, ns), common=common), ns)
        assert min(new, H) == old[i]


def test_default_still_gives_the_printed_crossover():
    assert find_crossover(BASELINE, H, discount=True, phased_k_years=5) == 3749
    assert find_crossover(BASELINE, H) == 3733


def test_dates_do_not_matter_without_discounting():
    assert find_crossover({**BASELINE, "r": 0.0}, H, discount=True, common_schedule=True) == find_crossover(BASELINE, H)


def test_equal_dates_never_help_local_production(arrays):
    own, _, _ = run_mc_loop(arrays, 0.05, H)
    same, _, _ = run_mc_loop(arrays, 0.05, H, common_schedule=True)
    assert (same >= own).all()


def test_free_plant_and_free_work_cross_at_once():
    ns = np.arange(1, 101.0)
    q = {**BASELINE, "K": 0.0, "n_break_earth": 500, "eta_earth": 0.5, "vitamin_decay_n": 5000, "vitamin_frac_floor": 0.02}
    earth, _ = R.unit_costs(q, ns)
    assert R.first_crossing(*R.compare(q, ns, (earth, 0 * ns), common=True), ns) == 1


@pytest.mark.parametrize("source,base", [("nea", ASTEROID_BASELINE), ("lunar", LUNAR_BASELINE)])
def test_water_archived_setting_equals_archived_model(source, base):
    assert float(np.squeeze(W.cost_per_kg(W.baseline(source), **W.ARCHIVED))) == pytest.approx(npv_cost_per_kg(base))
    u = np.random.default_rng(1).random((20, len(W.CODE_RANGE[source])))
    p = W.draw(source, u)
    for i in range(20):
        one = {**base, **{k: float(p[k][i]) for k in W.CODE_RANGE[source]}}
        assert W.cost_per_kg(p, **W.ARCHIVED)[i] == pytest.approx(npv_cost_per_kg(one))


@pytest.mark.parametrize("name", ["water_fraction", "extraction_energy_kWh_per_kg"])
def test_two_sampled_inputs_never_reach_the_water_cost(name):
    for base in (ASTEROID_BASELINE, LUNAR_BASELINE):
        assert npv_cost_per_kg({**base, name: base[name] * 3}) == npv_cost_per_kg(base)


def test_printed_transit_equation_adds_thirty_percent():
    p = W.baseline("nea")
    late, now = (float(np.squeeze(W.cost_per_kg(p, transit=t))) for t in ("printed", "none"))
    assert late / now == pytest.approx(1.05 ** 5.347, rel=1e-3)


def test_payload_forms_are_complements_and_text_uses_exp():
    ve = 2500 * W.G0
    assert np.exp(-4500 / ve) == pytest.approx(0.832, abs=5e-4)      # the 83.2% in the text
    assert 1 - np.exp(-4500 / ve) == pytest.approx(0.168, abs=5e-4)  # what the printed equation gives


def test_round_trips_that_fit_in_the_programme():
    # hand calculation: 30 yr / (2 x 5.35 yr) = 2.8 round trips, against 20 in the code
    assert 30 / (2 * W.trip_years(ASTEROID_BASELINE)) == pytest.approx(2.8, abs=0.05)
