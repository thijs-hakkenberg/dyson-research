import json
import sys
from pathlib import Path

import numpy as np
import pytest

sys.path.insert(0, str(Path(__file__).parent.parent))
import factory_fleet_model as F
import swarm_buildup_model as B

DATA = Path(__file__).parent.parent.parent / "data"


@pytest.fixture(scope="module")
def p():
    return F.draw(4000)


def mode(**kw):
    m = {k: v[1] for k, v in F.INPUT.items()}
    m.update({k: v[1] for k, v in B.RANGES.items()})
    m.update(life=27.0, t_beam=31.0, t_load=12.0, local_beam_rock_new=0.55, local_load_rock_new=0.72)
    m.update(kw)
    return {k: np.array([float(v)]) for k, v in m.items()}


def test_old_build_up_model_still_gives_its_archived_result():
    old = json.loads((DATA / "phase12-gaps" / "results.json").read_text())["buildup"]["factories_1280"]
    assert json.loads(json.dumps(B.study(target_nodes=1280, station_lead=20))) == old


def test_wear_alone_agrees_with_the_film_ageing_study():
    """1,680 (950-2,910) at 0.81 AU, when film is made at the consensus rate and nothing else is counted."""
    p = F.draw(20_000)
    n = F.units_for(p, 1000) / p["life"] / (p["film"] * 365 * p["uptime"] / F.AREA)
    assert np.percentile(n, [10, 50, 90]) == pytest.approx([950, 1680, 2910], rel=0.08)


def test_work_and_copy_time_by_hand():
    p = mode()
    w = F.work(p)
    assert w["film"][0] == pytest.approx(50_000 / 1100)
    assert w["coating"][0] == pytest.approx(11_310 / 1100, rel=1e-3)
    assert w["placing"][0] == pytest.approx(3.845e6 * 10 / 5e7, rel=1e-3)          # 3.9 million tiles
    assert w["chips"][0] == pytest.approx(3.845e6 * 2.1e-6 / 0.5 / 3, rel=1e-3)
    assert F.build_time(p)[0] == pytest.approx(0.94 / 0.7)


def test_source_figures():
    s = F.PV_SITE
    t = [s["ingot"][i] + s["wafer"] + s["cell"] + s["panel"] + s["facilities"] for i in (0, 1)]
    assert [s["modules_m2"] / x for x in t] == pytest.approx([1175, 1052], abs=2)


def test_steady_state_is_the_balance_of_making_and_wear():
    p = mode(eff=0.03, mw=0)
    r = F.run(p, 1000, years=400)
    lost = p["fail"] + 1 / p["fac_life"]
    made = F.per_factory(p) * 1000 * (1 - (lost + p["spares"]) * F.build_time(p))
    assert r["factories"][0] == pytest.approx(1000, rel=0.03)
    assert r["collectors"][0] == pytest.approx((made * p["life"])[0], rel=0.03)


def test_need_for_wear_is_what_holds_the_swarm():
    p = mode(mw=0)
    n = float(F.need_for_wear(p, F.units_for(p, 1000))[0][0])
    assert np.isinf(F.run(p, 0.9 * n, years=600)["hit"][1000][0])
    assert np.isfinite(F.run(p, 1.15 * n, years=600)["hit"][1000][0])


def test_fleet_doubles_in_one_build_time_without_losses():
    p = mode(fail=0, fac_life=1e9, spares=0, r=1.0, uptime=0.94)                    # build time one year with the whole factory
    r = F.run(p, 1e9, share=1.0, years=10, dt=0.01)
    assert r["factories"][0] == pytest.approx(5 * 2**10, rel=0.03)


def test_factories_that_cannot_outrun_their_losses_die_out():
    p = mode(r=0.05)
    assert F.run(p, 1280)["factories"][0] < 5


def test_no_machine_output_no_power_and_no_sheet_is_never_slower(p):
    assert (F.per_factory(p, False) > F.per_factory(p, True)).all()
    a, b = F.run(p, 2560), F.run(p, 2560, beam=False)
    assert (b["hit"][100] <= a["hit"][100]).all()


def test_cap_on_launches_is_respected():
    p = mode()
    r = F.run(p, 5120, cap=1000)
    spare = 5120 * p["spares"][0] * F.imports(p)[1][0] * F.LEO / 100
    assert r["peak"][0] <= 1000 + spare
    assert r["collectors"][0] < F.run(p, 5120)["collectors"][0]


def test_imports_add_up():
    p = mode()
    u, f = F.imports(p)
    assert u[0] == pytest.approx(31 * 0.45) and f[0] == pytest.approx(144)


def test_step_size():
    p = mode(eff=0.03)
    a, b = (F.run(p, 5120, dt=d)["hit"][1000][0] for d in (0.25, 0.05))
    assert a == pytest.approx(b, abs=0.8)


def test_quality():
    assert F.quality(0.05)[9] == pytest.approx(0.95**9)                              # Kowald's S = q^n
    for eps in (0.01, 0.02, 0.05):
        f = F.inspection_needed(eps)
        assert F.quality(eps, f, 400)[-1] == pytest.approx(0.95, abs=1e-3)
    assert F.quality(0.05, 1.0)[-1] == 1
    assert F.quality(0.05, 0.3, 200, True)[-1] < F.quality(0.05, 0.3, 200)[-1]


def test_inputs_have_sources():
    assert all(len(v) == 4 and v[0] <= v[1] <= v[2] and len(v[3]) > 5 for v in F.INPUT.values())


def test_import_cost_by_hand():
    p = mode(launch=400, to_high=1.6, hw=700, import_usd=2, insurance=0.1)
    assert F.import_cost(p, np.array([1.0]))[0] == pytest.approx((1400 + 640) * 1.1 * 1000)
