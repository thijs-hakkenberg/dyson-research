"""Tests for swarm_orbit_model.py: hand calculations, limits, conservation, an independent integrator, the older model."""
import numpy as np
import pytest
from scipy.integrate import solve_ivp
import earth_power_options as E
import steering_swarm_model as S
import swarm_orbit_model as O

P = O.draw(4000)


def test_light_pressure_by_hand():
    p = S.draw(1, 1, film_kg=0.2, emitter_kg=1.5, bus_kg=1500, mirror=0.1, laser_eff=0.14)
    m = 10_000 + 1.5 * np.pi * 3600 + 1500
    beta, rec = O.light_share(p)
    assert beta[0] == pytest.approx(1361 / 299792458 * 5e4 / m * 1.1 / 5.930e-3, rel=1e-3)     # the Sun pulls with 5.93 mm/s2 at 1 AU
    assert rec[0] == pytest.approx(1361 * 5e4 * 0.14 / 299792458 / m)


def test_free_ring_without_planets_stays_a_circle():
    # what is left is the error of the step: 11,000 km at half a day, four times less at half the step
    e = [np.ptp(np.linalg.norm(O.fly(0.7, np.linspace(0, 6, 5), 0.0, 0.0, years=20, dt=h * O.DAY, bodies=())[1], axis=1)) for h in (0.5, 0.25)]
    assert e[0] < 1e-4 and e[1] == pytest.approx(e[0] / 4, rel=0.05)
    T, X, V, mu = O.fly(0.7, 0.3, 0.0, 0.0, years=20, bodies=(), ecc=0.03, peri=1.0)
    rad = np.linalg.norm(X, axis=1)
    assert rad.min() == pytest.approx(0.679, abs=2e-4) and rad.max() == pytest.approx(0.721, abs=2e-4)
    en = (V**2).sum(1) / 2 - mu / (rad * O.AU)
    assert np.ptp(en) < 2e-5 * abs(en.mean())


def test_tilt_and_plane():
    T, X, V, mu = O.fly(0.7, np.linspace(0, 6, 7), 0.0, 0.0, years=2, bodies=(), tilt=np.radians(10), node=0.4)
    assert np.abs(X[:, 2]).max() == pytest.approx(0.7 * np.sin(np.radians(10)), rel=2e-3)


def test_light_pressure_makes_the_year_longer():
    T, X, V, mu = O.fly(0.7, 0.0, [0.0, 2e-3], 0.0, years=10, bodies=())
    lon = np.unwrap(np.arctan2(X[:, 1], X[:, 0]), axis=0)[-1]
    assert lon[1] / lon[0] == pytest.approx(np.sqrt(1 - 2e-3), rel=1e-6)


def test_against_another_integrator():
    beta, rec, t = 1.4e-3, 1.0e-6, 12 * O.YEAR
    ang = np.array([0.5, 3.0])
    coarse, fine = (O.fly(0.7, ang, beta, rec, years=12, dt=h * O.DAY, every=int(5 / h)) for h in (0.25, 0.125))
    T, X, V, mu = fine
    for i, a in enumerate(ang):
        v0 = np.sqrt(mu[()] if np.ndim(mu) == 0 else mu[i]) / np.sqrt(0.7 * O.AU)

        def f(t, y):
            x = y[:3]
            g = -O.MU * (1 - beta) * x / np.linalg.norm(x) ** 3
            for b in ("venus", "earth", "jupiter"):
                Q = S.planet(b, t); m = O.MU * S.PLANETS[b][6]
                g = g + m * ((Q - x) / np.linalg.norm(Q - x) ** 3 - Q / np.linalg.norm(Q) ** 3)
            d = x - S.planet("earth", t)
            return np.r_[y[3:], g + rec * O.AU**2 / (x @ x) * d / np.linalg.norm(d)]
        y0 = np.r_[0.7 * O.AU * np.array([np.cos(a), np.sin(a), 0]), v0 * np.array([-np.sin(a), np.cos(a), 0])]
        s = solve_ivp(f, (0, T[-1]), y0, rtol=1e-11, atol=[1.0] * 3 + [1e-6] * 3, method="DOP853")
        e = [np.linalg.norm(s.y[:3, -1] / O.AU - k[1][-1, :, i]) for k in (coarse, fine)]
        print(e); assert e[1] < 3e-4 and e[1] == pytest.approx(e[0] / 4, rel=0.1)      # the difference is the step, not the physics


def test_film_by_hand():
    p = O.draw(1, cell_eff=0.35, cell_beta=0.0025, absorb=0.90, front=0.72, back=0.86)
    out, t = O.film(p, 0.70)
    e = 0.35 * (1 - 0.0025 * (t[0] - 298))
    assert (0.90 - e) * 1361 / 0.49 == pytest.approx((0.72 + 0.86) * 5.67e-8 * t[0] ** 4, rel=1e-3)      # energy in = energy out
    assert 365 < t[0] < 375 and out[0] == pytest.approx(e * 1361 / 0.49)
    assert O.faces_differ(p, 0.70)[0] < 0.5


def test_temperature_limit():
    out, t = O.film(P, 0.55, cap=360.0)
    assert t.max() <= 360 + 1e-9
    far = O.film(P, 0.60, cap=360.0)
    hot = (O.film(P, 0.60)[1] > 360)
    assert np.allclose(out[hot], far[0][hot])                  # at the limit a closer orbit gives nothing
    assert np.allclose(O.film(P, 0.7, cap=1000.0)[0], O.film(P, 0.7)[0])


def test_wear():
    assert np.allclose(O.wear(P, O.REF), 1)
    w = [np.median(O.wear(P, r)) for r in (0.55, 0.65, 0.7, 0.81)]
    assert w == sorted(w, reverse=True)
    none = dict(P, share_heat=0 * P["share_heat"], share_proton=0 * P["share_proton"])
    assert np.allclose(O.wear(none, 0.55), 1)


def test_transfers():
    assert O.spiral(0.70) == pytest.approx(29785 * (1 / np.sqrt(0.7) - 1), rel=1e-3)
    assert O.two_burns(0.723) == pytest.approx(5.2e3, rel=0.02)       # Earth to Venus, textbook: 2.5 + 2.7 km/s
    assert O.spiral(1.0) == 0 and O.spiral(0.7, tilt_deg=10) > O.spiral(0.7)
    assert O.visit(1e9, 90) == pytest.approx(86, rel=0.01)


def test_view_by_hand():
    v = O.view(0.70)
    assert v["shaded_side"] == pytest.approx(np.arccos(0.7) / np.pi, abs=1e-5)
    # behind the Sun: half-width angle seen from the Earth 0.267 deg, unit 1.7 AU away on a circle of 0.7
    assert v["blocked"] == pytest.approx(2 * 0.00465 * 1.7 / 0.7 / (2 * np.pi), rel=0.02)
    assert O.venus_blocks(0.70) < 1e-4 and O.venus_blocks(0.81) < 1e-4


def test_sheet():
    s = O.sheet(0.70)
    assert s["one_row"] == int(2 * np.pi * 0.7 * O.AU / 25e3)
    assert O.sheet(0.8)["half_height_km"] / s["half_height_km"] == pytest.approx((0.8 / 0.7) ** 3)


def test_same_as_the_older_cost_model():
    p = O.draw(3000, bus_kg=0.0, isp=1e12, propellant_usd_kg=0.0)
    for r in (0.6, 0.7, 0.81):
        a, b = O.compare(p, r), E.route("swarm", p, r)
        assert np.allclose(a["w_m2"], b["w_per_m2"]) and np.allclose(a["usd_per_w"], b["usd_per_w"]) and np.allclose(a["kg_per_w"], b["kg_per_w"])


def test_tie_is_a_tie():
    p = O.draw(500)
    x = O.life_to_tie(p, 0.65)
    assert np.allclose(O.compare(p, 0.65, life=x)["usd_per_mwh"], O.compare(p, 0.70)["usd_per_mwh"], rtol=1e-6)


def test_same_draw_same_answer():
    a, b = O.draw(100), O.draw(100)
    assert all(np.array_equal(a[k], b[k]) for k in a)
    assert np.array_equal(O.draw(100, ea=0.5)["share_heat"], a["share_heat"])
