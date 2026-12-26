import numpy as np
import pytest
import ring_shape_model as M


def test_centre_line_and_first_order():
    rho, z = M.orbit_radius_height(np.array(1e-4), np.array(0.0), np.array([0.0, np.pi / 2, np.pi]))
    assert rho - 1 == pytest.approx([1e-4, 0, -1e-4], abs=2e-8)
    assert z == pytest.approx([0, 1e-4, 0], abs=2e-8)


def test_thin_rope_keeps_its_distances():
    assert M.squeeze(1e-3)[0] == pytest.approx(1, abs=0.01)


def test_crossed_tilt_and_ellipse_do_touch():
    """Ellipses without tilt are a flat family that crosses: the check must notice."""
    assert M.squeeze(1e-2, tilt_over_ecc=0.0)[0] < 1e-3


def test_two_methods_agree():
    a, b = M.squeeze(0.05)[0], M.closest_pair(0.05)[0]
    assert b == pytest.approx(a, abs=0.05)


def test_kepler_elements_match_the_flown_orbit():
    e = M.elements(np.array([1.0]), np.array([0.02]), np.array([0.01]))
    T, X, V, _ = M.O.fly(**e, beta=0.0, rec=0.0, years=0.8, dt=0.1 * M.O.DAY, every=20, bodies=())
    th = np.arctan2(X[:, 1, 0], X[:, 0, 0])
    rho, z = M.orbit_radius_height(np.full_like(th, 0.02), np.full_like(th, 0.01), th)
    assert np.hypot(X[:, 0, 0], X[:, 1, 0]) == pytest.approx(rho * M.R, abs=1e-5)
    assert X[:, 2, 0] == pytest.approx(z * M.R, abs=1e-5)


def test_light_of_a_dense_rope_is_its_band():
    assert M.share_caught(0.01, 500) == pytest.approx(np.sin(0.01), rel=0.02)


def test_flown_without_planets_gives_the_formula():
    r = M.flown(0.05, places=60, years=1.0, planets=False)["without"]
    assert r["paths_closest"] == pytest.approx(M.squeeze(0.05)[0], abs=0.03)
    assert r["same_path_apart"] < 0.01
