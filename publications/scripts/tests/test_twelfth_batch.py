"""Checks for the twelfth batch: A-074 to A-076."""
import os, sys
import numpy as np
import pytest
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))
import moon_growth_model as G
import site_model as S

ZERO = (1e-6, 2e-6, 3e-6)
med = np.median


def test_a_night_without_costs_is_the_figure_of_a061():
    f, added, _ = G.night('freeze', restart=ZERO, warm=ZERO)
    assert med(f) == pytest.approx(med(S.factory('mare', night='stands still at night')), rel=0.01) and added.max() < 0.1


def test_battery_by_hand():
    """1 kW through 354 hours at 0.2 kWh per kg is 1.8 t."""
    f, added, kw = G.night('battery')
    assert med(added / kw) == pytest.approx(354.4 / 0.2 / 1e3, rel=0.25)


def test_longer_restarts_cost_more_and_two_weeks_cost_nearly_all():
    out = [med(G.night('freeze', restart=(0.99 * d, d, 1.01 * d))[0]) for d in (1, 5, 10, 13.5)]
    assert out == sorted(out, reverse=True) and out[-1] < 0.1


def test_propellant_by_hand():
    """Rocket equation: 200 t at 6.0 km/s and 380 s needs 200 (e^1.61 - 1) = 800 t."""
    w = G.lander()['ship stays on the Moon']
    assert med(w['propellant']) == pytest.approx(200 * (np.exp(6000 / (9.80665 * 380)) - 1), rel=0.06)


def test_oxygen_from_the_pole_saves_launches_and_staying_is_cheapest_in_launches():
    a, b, c = (med(v['launches']) for v in G.lander().values())
    assert a < c < b


def test_shipments_add_up_to_growth_and_wear():
    t, m, r = G.shipments(0.03, years=5, n=50)
    end = m[:, -1] * np.exp(r)
    wear = G.P.WEAR * (end - 2400) / r                          # wear over the growing mass, integrated
    assert t.sum(1) == pytest.approx(0.03 * (end - 2400 + wear), rel=1e-6)


def test_sharing_makes_plants_lighter_per_factory():
    a, b = G.extra(1), G.extra(5)
    for k in G.PLANTS:
        assert (b[k]['percent'] <= a[k]['percent'] * 1.0001).all() and b[k]['needed'] == pytest.approx(5 * a[k]['needed'])


def test_imports_with_all_plants_are_class_a():
    import pole_import_model as Q
    _, imp = G.growth(list(G.PLANTS))
    assert imp == pytest.approx(Q.total(Q.imports(2000)[1], 'A') / 100)
