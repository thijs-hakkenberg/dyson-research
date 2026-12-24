"""Tests for steering_swarm_model.py and depot_model.py: hand calculations, limits, published cases, second methods."""
import numpy as np
import pytest
from scipy.integrate import solve_ivp
import depot_model as D
import steering_swarm_model as S

REF = S.UNITS["reference"]


def one(**fixed):
    p = S.draw(1, 1, **fixed)
    k = S.accelerations(p, REF)
    return {a: b[0] for a, b in p.items()}, {a: b[0] for a, b in k.items()}


# --- forces

def test_light_pressure_by_hand():
    _, k = one(film_kg=0.2, emitter_kg=1.5, bus_kg=1500)
    m = 10_000 + 1.5 * np.pi * 60**2 + 1500
    assert k["mass"] == pytest.approx(m)
    assert k["light"] == pytest.approx(1361 / 0.49 / 299792458 * 50_000 / m, rel=1e-9)
    assert 1.4e-5 < k["light"] < 1.8e-5


def test_push_limits():
    assert S.push(0.0, 0.0)[0] == 1 and S.push(0.0, 1.0)[0] == 2          # black sheet, perfect mirror
    assert S.push(np.pi / 2, 0.3)[0] == pytest.approx(0, abs=1e-12)       # edge-on
    assert S.push(0.3, 0.0)[1] == 0                                       # a black sheet cannot push sideways


def test_slew_by_hand():
    # 27 t disc of 252 m: I = m r2/4 = 1.07e8 kg m2; 0.5 N at 126 m; 70 degrees
    I = 27e3 * 126**2 / 4
    assert S.slew_hours(27e3, 252, 70, 0.5) == pytest.approx(2 * np.sqrt(np.radians(70) * I / 63) / 3600)


# --- healthy units

def test_no_disturbance_needs_nothing():
    p = S.draw(20, 1, unequal=1e-9, unequal_beam=1e-9, nav=1e-3)
    h = S.hold(p, REF, spacing=1.0, actuator="thrust", days=20)
    assert h["effort"].max() < 0.01 and h["error"].max() < 1


def test_steady_push_costs_what_it_is():
    p = S.draw(200, 1, nav=0.01, unequal=0.01, unequal_beam=1e-9, thrust=0.4)
    h = S.hold(p, REF, actuator="thrust")
    # the day-to-day part (0.3 of the push on each axis) comes on top
    assert np.median(h["effort"]) < 1.5 * np.median(h["need"]) and np.median(h["effort"]) > 0.9 * np.median(h["need"])


def test_touch_rate_falls_steeply():
    assert S.touch_rate(1620, 1620 / 7, 0.01) < 1e-6 < S.touch_rate(1620, 1620 / 4, 0.01)


# --- failed units

def test_paths_against_exact_solution():
    """Steady outward force only: Hill's equations have a closed form."""
    p, k = one(nav=1e-9, share_still=1.0, share_stuck=0.0, laser_eff=1e-12)
    k = dict(k, beam=3e-6)
    rng = np.random.default_rng(1)
    t, x, _ = S.paths(p, k, REF, 1, rng, still_error=0.0, start_speed=0.0)
    n = S.mean_motion(0.7)
    psi = np.arctan2(x[40, 1, 0], x[40, 0, 0])                            # direction of the constant push, from the first hours
    ax, ay = 3e-6 * np.cos(psi), 3e-6 * np.sin(psi)
    c, s = np.cos(n * t), np.sin(n * t)
    ex = ax / n**2 * (1 - c) + 2 * ay / n**2 * (n * t - s)
    ey = -2 * ax / n**2 * (n * t - s) + ay / n**2 * (4 * (1 - c) - 1.5 * (n * t) ** 2)
    far = np.hypot(ex, ey)[-1]
    assert np.hypot(ex - x[:, 0, 0], ey - x[:, 1, 0]).max() < 0.02 * far


def straight_paths(n, rng):
    """Failed units leaving in straight lines in random directions within the sheet (y-z plane)."""
    a = rng.uniform(0, 2 * np.pi, n)
    s = np.linspace(0, 40, 200)[:, None] ** 2
    return np.stack([np.zeros((200, n)), s * 100 * np.cos(a), s * 100 * np.sin(a)], 1)


def test_hits_on_a_line_by_geometry():
    """From the middle of a line, a unit leaving in a random direction in the plane hits neighbour j with chance 2 asin(R/jd)/2pi."""
    n, d, R = 40_000, 5000.0, 380.0
    path = straight_paths(n, np.random.default_rng(2))
    place = np.stack([np.full(n, 50), np.zeros(n, int), np.zeros(n, int)])
    got = len(S.near_misses(path, d, R, "line", place)) / n
    want = sum(2 * np.arcsin(R / (j * d)) / np.pi for j in range(1, 32))   # both sides; paths end after 160 km
    assert got == pytest.approx(want, rel=0.05)


def test_near_misses_against_brute_force():
    p, k = one(share_still=0.5)
    rng = np.random.default_rng(3); n, d, R = 300, 2000.0, 380.0
    t, path, _ = S.paths(p, k, REF, n, rng)
    place = np.stack([rng.integers(0, 10, n), rng.integers(0, 10, n), np.zeros(n, int)])
    fast = {tuple(q) for q in S.near_misses(path, d, R, "sheet", place)}
    slow = set()
    for iy in range(-9, 10):
        for iz in range(-9, 10):
            if iy or iz:
                r = path - np.array([0, iy * d, iz * d])[None, :, None]
                for j in np.nonzero(S.segment(r[:-1].transpose(0, 2, 1), r[1:].transpose(0, 2, 1)).min(0) < R)[0]:
                    if 0 <= place[0, j] + iy < 10 and 0 <= place[1, j] + iz < 10:
                        slow.add((j, 0, iy, iz))
    assert fast == slow and len(slow) > 5


def test_dodging_helps_and_no_answer_changes_nothing():
    f = S.failures([2000.0], sets=2, n=2000)
    assert (f["per_failure"]["best"] <= f["per_failure"]["turn"]).all() and (f["per_failure"]["turn"] < f["per_failure"]["none"]).all()
    g = S.failures([2000.0], sets=2, n=2000, detect=1e6)
    assert np.array_equal(g["per_failure"]["best"], g["per_failure"]["none"])


def test_shift_limits():
    assert S.shift(np.array([5.0]), 10, 5, 1.0)[0] == 0
    assert S.shift(np.array([100.0]), 0, 0, 2.0)[0] == pytest.approx(100.0**2, rel=0.03)


def test_spacing_for():
    assert S.spacing_for([1, 10, 100], [1e-2, 1e-4, 1e-6], 1e-3) == pytest.approx(10**0.5)
    assert S.spacing_for([1, 10], [1, 1], 1e-3) == np.inf


# --- planets

def test_ring_without_planets_stays():
    q = S.ring(units=4, years=5, bodies=())                               # leapfrog itself is off by ~(n dt)2 / 4 = 5e-5
    assert q["wander_au"].max() < 1e-4 and q["sep_max"].max() / q["sep_min"].min() < 1.0002


def test_ring_against_other_integrator():
    """Same start, SciPy's DOP853 instead of leapfrog, through the first years with Venus."""
    years = 10
    q = S.ring(units=1, years=years, light_share=0.0)
    mu, r = S.MU, 0.7 * S.AU

    def f(t, y):
        x = y[:3]; a = -mu * x / (x @ x) ** 1.5
        for b in S.PLANETS:
            p = S.planet(b, t); m = mu * S.PLANETS[b][6]
            a = a + m * (p - x) / np.linalg.norm(p - x) ** 3 - m * p / np.linalg.norm(p) ** 3
        return np.concatenate([y[3:], a])

    sol = solve_ivp(f, (0, years * S.YEAR), [r, 0, 0, 0, np.sqrt(mu / r), 0], method="DOP853", rtol=1e-10, atol=1e-3, t_eval=np.linspace(0, years * S.YEAR, 2000))
    wander = np.abs(np.linalg.norm(sol.y[:3], axis=0) / S.AU - 0.7).max()
    assert q["wander_au"][0] == pytest.approx(wander, rel=0.03)


def test_venus_place():
    """Venus's distance from the Sun stays between its perihelion and aphelion."""
    d = [np.linalg.norm(S.planet("venus", t)) / S.AU for t in np.linspace(0, 224.7 * S.DAY, 200)]
    assert min(d) == pytest.approx(0.71843, abs=2e-4) and max(d) == pytest.approx(0.72824, abs=2e-4)


# --- depots

def test_old_formula_gives_the_old_numbers():
    assert D.old_formula(150e3)[2] == 620_334 and D.old_formula(200e3)[2] == 347_726     # stored rerun


def test_short_and_long_trip_limits():
    P = D.period()
    assert D.least_dv(0.01 * P, 1.0) * 0.01 * P == pytest.approx(2, rel=0.03)           # there and stop, coasting
    # whole orbits, short burns: 2/3 s/T. Thrust-limited straight trip: 4 s/T
    assert D.least_dv(1.0 * P, 1.0) * P == pytest.approx(2 / 3, rel=0.02)
    T = 0.01 * P; a = 4.02 / T**2
    assert D.least_dv(T, 1.0, accel=a) * T == pytest.approx(4, rel=0.08)


def test_more_time_fewer_depots():
    p = D.draw(200)
    n = [np.median(D.depots_for(d, p)) for d in (7, 30, 90, 365)]
    assert n == sorted(n, reverse=True) and n[0] > 1000 and n[-1] < 30


def test_reach_by_hand():
    p = {k: np.array([v[1]]) for k, v in D.INPUT.items()}
    dv = D.tank(p)[0] / 2
    assert D.reach(30 * D.DAY, p)[0] <= dv / 2 * 30 * D.DAY
    m, g = 210 + 28 + 50, D.G0
    assert dv * 2 == pytest.approx(1800 * g * np.log(m / 260) * 0.8)


@pytest.mark.parametrize("days", [14, 30, 60, 120, 180])
def test_reach_against_linear_programme(days):
    """The range formula against the least-propellant trip with the real thrust limit."""
    p = {k: np.array([v[1]]) for k, v in D.INPUT.items()}
    s = D.reach(days * D.DAY, p)[0]
    a = 0.16 / (210 + 28 + 50)
    need = D.least_dv(days * D.DAY, s * 0.97, accel=a)
    have = D.tank(p)[0] / 2
    assert 0.6 * have < need < 1.1 * have, need / have


# --- L4 and L5: published studies give 5.25 and 4.65 km/s from low orbit in one orbit; EASCO ~0.95 km/s after a C3 of 1 km2/s2 for 2 years

def test_l45_against_published():
    assert D.to_l45("L4", 1)["from_leo"] == pytest.approx(5250, rel=0.03)
    assert D.to_l45("L5", 1)["from_leo"] == pytest.approx(4650, rel=0.03)
    easco = D.to_l45("L5", 2)
    assert 2.0 < easco["years"] < 2.4 and easco["at_arrival"] + easco["after_escape"] == pytest.approx(950 + 1000, rel=0.25)
    assert D.from_leo(0) == pytest.approx(3200, rel=0.01)
