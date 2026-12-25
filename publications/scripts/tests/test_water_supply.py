"""Tests of the water comparison A-042 (water_trips.py, water_supply_model.py)."""
import csv
import os

import numpy as np
import pytest

import water_supply_model as M
import water_trips as W

N = 4000


@pytest.fixture(scope='module')
def d():
    return M.prepare(M.draws(N))


@pytest.fixture(scope='module')
def legs():
    return W.load_legs(W.WATER_LEGS)


def one(**kw):
    """One draw with every input at a round value."""
    v = {k: np.array([0.0]) for k in M.INPUTS}
    v |= {k: np.array([float(x)]) for k, x in dict(
        r=0.05, launch=2900, z_plant=40e3, z_vehicle=10e3, learning=0.999999, dev_plant=4e9, dev_vehicle=1e9, ops=100e6, a_rock=8, a_water=8, a_prop=40,
        s_power=18, availability=0.85, spares=0.05, plant_life=10, m_min=2, efficiency=0.7, e_purify=1, grade_A=0.07, recovery_A=0.7, dT_A=650, power_A=1.6,
        tug_payload=225, tug_dry=50, tug_isp=2500, tug_life=15, iodine=50, setup_A=1, grade_M=0.03, recovery_M=0.7, overburden_M=1, dT_M=140, power_M=2,
        e_prop=7.5, dv_M=2.6, isp_M=450, lander_f=0.12, lander_payload=25, lander_flights=4.5, lander_life=25, k_moon=2.5, tank=0.08, z_tank=3000,
        dev_E=0.12e9, ops_E=20e6, reserve=0.12).items()}
    v |= {k: np.array([float(x)]) for k, x in kw.items()}
    return M.prepare(v)


def test_hand_calculation():
    """The sums of the SUMMARY without interest, item by item ($ per kg over 10,000 t)."""
    x = one(r=1e-6)
    a = M.asteroid(x, 500, 20, M.fixed_trip(5.0, 1, 4.5)[0])
    p = {k: v[0] for k, v in a['parts'].items()}
    assert a['rock_t'][0] == pytest.approx(500 / 0.049)          # 10,200 t of rock
    assert a['vehicles'][0] == np.ceil(500 * 5 * 1.12 / 225)     # 13 tugs
    assert p['fleet'] == pytest.approx(13 * (20 / 15) * 50e3 * (10e3 * (500 * 5 * 1.12 / 225 / 13) ** 0.6 + 2900 * 500 * 5 * 1.12 / 225 / 13) / 1e7, rel=1e-3)
    assert 1000 < p['propellant'] < 1250                         # 0.34 t of iodine per t at $3,180/kg
    assert 1200 < p['plant'] < 1500                              # 100 t at $43,500/kg, two lives and 5% spares
    m = M.moon(x, 500, 20)
    assert m['cost'][0] > 8000
    assert m['mined'][0] == pytest.approx(3.05, abs=0.1)
    assert M.earth(x, 500, 20)['cost'][0] == pytest.approx(3300, rel=0.05)
    # interest: development is paid eight years before the first delivery
    assert M.asteroid(one(), 500, 20, M.fixed_trip(5.0, 1, 4.5)[0])['cost'][0] == pytest.approx(7526, rel=0.01)


def test_lander_mass_balance(d):
    """Fly it forward: up with the load, down empty, nothing left over."""
    m0, prop = M.lander(d)
    R = np.exp(d['dv_M'] * 1e3 / (M.G0 * d['isp_M']))
    dry = d['lander_f'] * m0
    at_node = m0 / R
    assert np.allclose((at_node - 1.0) / R, dry)
    assert np.allclose(m0 - 1.0 - dry, prop)
    assert (m0 > 0).all()


def test_tug_mass_balance():
    t = W.Tug()
    start, back, p_out, p_in = W.leg_masses(t, 4.5, 4.6)
    ve = W.G0 * t.isp_s
    assert start * np.exp(-4500 / ve) == pytest.approx(t.dry_t + p_in)
    assert back * np.exp(-4600 / ve) == pytest.approx(t.dry_t + t.payload_t)
    assert t.thrust_n == pytest.approx(73.4, abs=0.2)


def test_dated_payments_give_the_same_cost(d):
    trip = M.fixed_trip(6.0, N)[0]
    closed = M.asteroid(d, 300, 20, trip)['cost']
    for i in range(25):
        assert M.asteroid_by_dates(d, i, 300, 20, trip) == pytest.approx(closed[i], rel=1e-3)


def test_purchases_against_a_loop():
    pv, count = M.purchases(np.array([7.0]), 20, np.array([0.05]))
    assert count[0] == pytest.approx(20 / 7)
    assert pv[0] == pytest.approx(1 + np.exp(-0.35) + np.exp(-0.7) * 6 / 7)


def test_limits(d):
    """Zero interest: cost is plain spending over plain kilograms. Longer trips never help. Leaner ore costs more in both places."""
    trip = lambda T: M.fixed_trip(T, N)[0]
    assert (M.asteroid(d, 500, 20, trip(4))['cost'] < M.asteroid(d, 500, 20, trip(8))['cost']).all()
    poor = {**d, 'grade_A': d['grade_A'] / 2, 'grade_M': d['grade_M'] / 2}
    assert (M.asteroid(poor, 500, 20, trip(5))['cost'] > M.asteroid(d, 500, 20, trip(5))['cost']).all()
    assert (M.moon(poor, 500, 20)['cost'] > M.moon(d, 500, 20)['cost']).all()
    assert M.annuity(np.array([1e-9]), 20)[0] == pytest.approx(20, rel=1e-6)


def test_free_launch_makes_earth_water_nearly_free(d):
    assert np.median(M.earth({**d, 'launch': d['launch'] * 0}, 1000, 20)['cost']) < 150


def test_pilot_plant_costs_what_the_plan_says(d):
    """bom-0-6 prices a 10-30 t/yr pilot at $120-315M; our smallest plant should fall there without having been fitted to more than its mass."""
    a = M.asteroid(d, 20, 20, M.fixed_trip(5.0, N)[0])
    price = np.median(a['plant_t'] * 1000 * (d['z_plant'] + d['launch']))
    assert 100e6 < price < 400e6


def test_same_draw_when_one_input_changes():
    a, b = M.draws(100), M.draws(100, inputs={**M.INPUTS, 'launch': ('u', 1, None, 2, '')})
    assert all(np.array_equal(a[k], b[k]) for k in a if k != 'launch')


def test_windows_repeat():
    assert W.repeat_years(1.126) == 6      # Bennu, 5.02 revolutions
    assert W.repeat_years(1.191) == 13     # Ryugu, 10.00
    assert W.repeat_years(0.9148) == 7     # 1989 UQ, 8.00


def test_schedule_never_leaves_early(legs):
    f = W.flyable(W.tile(legs['162173'], 13, 4), W.Tug(), 5.75)
    t = 31 * W.YEAR
    for _ in range(3):
        r = W.next_trip(f, t, 100, 45)
        assert r['wait'] >= 0 and r['at_asteroid'] * W.YEAR >= 100 - 1e-6
        assert r['interval'] == pytest.approx(r['wait'] + r['round'] + 45 / W.YEAR)
        t = r['finish']


def test_new_legs_agree_with_the_archive(legs):
    """Same solver, same dates: legs in both files have the same velocity change."""
    old = W.load_legs()
    for t in ('101955', '162173'):
        a = {tuple(x[:3].round(1)): x[3] for x in old[t]['in']}
        b = {tuple(x[:3].round(1)): x[3] for x in legs[t]['in']}
        both = set(a) & set(b)
        assert len(both) > 40
        assert np.median([abs(a[k] - b[k]) for k in both]) < 0.01


def test_bennu_round_trip_against_the_archive(legs):
    """The shortest single round must match rq-0-52: 4.16 years at a 5.75 km/s cap (its rule: 60 days of stay, no charge for the Moon's gravity)."""
    r = next(x for x in csv.DictReader(open(os.path.join(W.DATA, 'targets-flyby-3d.csv'))) if x['pdes'] == '101955')
    f = W.flyable(legs['101955'], W.Tug(), 5.75, moon_dv=0.0, margin=9)
    best = min((i[0] + i[1] + i[2] - o[0] + o[2]) / W.YEAR for o in f['out'] for i in f['in'] if i[0] >= o[0] + o[1] + 60)
    assert best <= float(r['cycle_halo_leg5.75']) + 0.03
