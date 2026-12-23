"""Checks on sheet_motion_model (A-010): exact results, a time-domain simulation, a published case, limits."""
import sys
from pathlib import Path
import numpy as np
import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import membrane_emitter_model as M
import sheet_motion_model as S


def test_lowest_mode_hand_calculation():
    assert S.frequencies(0.5, 1.5, 60.0)[0] == pytest.approx(2.4048 / (2 * np.pi * 60) * np.sqrt(1 / 3), rel=1e-4)


def test_step_energy_adds_up():
    """After a sudden uniform push a, mean speed^2 must equal a^2 R^2 / (16 c^2): half the static energy moves."""
    lam = S.jn_zeros(0, 200)
    assert (S.shape_rms(0, lam) ** 2 / lam**2 / 2).sum() == pytest.approx(1 / 16, rel=1e-4)


def test_shapes_are_complete():
    # parts of a flat 1 and of r cos(theta) must add up to their own mean squares, 1 and 1/4
    assert (S.shape_rms(0, S.jn_zeros(0, 4000)) ** 2).sum() == pytest.approx(1, abs=1e-3)
    assert (S.shape_rms(1, S.jn_zeros(1, 4000)) ** 2).sum() == pytest.approx(1 / 4, abs=1e-3)


def test_against_time_domain_simulation():
    """Second method: finite-difference membrane pushed by regular thruster steps far apart; compare with ringing()."""
    R, kg, T, z, a0 = 60.0, 1.5, 10.0, 0.03, 1e-5
    c, n = np.sqrt(T / kg), 150
    dr = R / n; r = (np.arange(n) + 0.5) * dr; rf = np.arange(n + 1) * dr
    dt = 0.4 * dr / c; w1 = 2.4048 * c / R; wait = 6 / (z * w1)
    u = np.zeros(n); v = np.zeros(n); e2 = 0.0
    for _ in range(int(wait / dt)):
        g = np.empty(n + 1); g[0] = 0; g[1:-1] = np.diff(u) / dr; g[-1] = -u[-1] / (dr / 2)
        # one damping rate for all modes here, so compare with the same rule below
        v += dt * (c**2 * np.diff(rf * g) / (r * dr) + a0 - 2 * z * w1 * v); u += dt * v
        e2 += (v**2 * r).sum() / r.sum() * dt
    lam = S.jn_zeros(0, 60)
    want = (S.shape_rms(0, lam) ** 2 / lam**2).sum() * (a0 * R / c) ** 2 / (4 * z * w1)
    assert e2 == pytest.approx(want, rel=0.05)
    p = S.draw(1, tension=T, zeta=z, thrust=1.0, firings=100.0, tile=0.05, arm=1e-9)
    mass = 0.2 * M.UNIT_AREA + 1.5 * np.pi * 3600
    got = S.ringing(p, R, kg)["by_cause"]["thrusters"][1][0] ** 2
    own = 100 / S.DAY * ((S.shape_rms(0, lam) / lam) ** 2 / lam).sum() * (R / mass / c) ** 2 * R / c / (4 * z)
    assert got == pytest.approx(own, rel=1e-3)


@pytest.mark.parametrize("shear_mm, wavelength_mm, height_mm", [(0.25, 32.5, 0.15), (0.75, 25.0, 0.25), (1.5, 22.0, 0.31), (2.85, 20.5, 0.38)])
def test_wrinkle_slope_against_published_measurement(shear_mm, wavelength_mm, height_mm):
    """Wong & Pellegrino 2006 part I, figure 8, 25 um polyimide strip 128 mm high, read off the plot. Wrinkles run at 45 degrees."""
    measured = np.sqrt(2) * np.pi * height_mm / (wavelength_mm / np.sqrt(2))
    excess = shear_mm / 128 / 2 * (1 - 0.31)
    assert S.wrinkle_slope(excess) == pytest.approx(measured, rel=0.3)


def test_loop_lag_against_a_simulated_loop():
    speed, t = 1e-3, 7e-5
    z = est = 0.0
    for _ in range(20_000):
        z += speed * t / 100; est += (z - est) / 100
    assert z - est == pytest.approx(speed * t, rel=0.02)


def test_limits():
    p = S.draw(500, build="built for it")
    assert np.all(S.shape(dict(p, tension=np.full(500, 1e4)), 60.0, 1.5)["wrinkle"] == 0)
    still = S.ringing(dict(p, thrust=p["thrust"] * 0, slip=p["slip"] * 0, joint_step=p["joint_step"] * 1e-12), 60.0, 1.5)
    assert np.all(still["v"] < 1e-3 * S.ringing(p, 60.0, 1.5)["v"].max())
    stiff = S.tile_errors(dict(p, D_tile=np.full(500, 1e9)))["by_cause"]
    assert stiff["sheet bending in tile"].max() < 1e-12


def test_more_damping_less_motion_and_same_draws():
    a, b = S.draw(300, zeta=0.002), S.draw(300, zeta=0.02)
    assert np.array_equal(a["thrust"], b["thrust"])
    assert np.allclose(S.ringing(a, 60.0, 1.5)["v"] / S.ringing(b, 60.0, 1.5)["v"], np.sqrt(10))


def test_mode_blocks_match_full_sum():
    """Blocks of high modes must give the same as many modes one by one."""
    p = S.draw(50, build="built for it")
    a = S.ringing(p, 60.0, 1.5)["v"]
    keep = S.MODE_M, S.MODE_L, S.MODE_W
    try:
        S.MODE_M, S.MODE_L, S.MODE_W = S._nodes(exact=300)
        assert np.allclose(S.ringing(p, 60.0, 1.5)["v"], a, rtol=0.02)
    finally:
        S.MODE_M, S.MODE_L, S.MODE_W = keep


def test_order_of_options():
    m = {}
    for k, o in S.OPTIONS.items():
        o = dict(o); m[k[0]] = np.median(S.tile_errors(S.draw(1000, 1, o.pop("build")), **o)["path"])
    assert m["1"] > m["3"] > m["4"] > m["5"]


def test_unknown_input_is_refused():
    with pytest.raises(KeyError):
        S.draw(5, tensoin=1)
