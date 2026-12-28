"""Checks for the eighteenth batch: A-089."""
import os, sys
import numpy as np
import pytest
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))
import launcher_catcher_model as M
import lunar_package_model as L


def test_halo_orbit_is_the_published_one():
    """About 6.5 days, 71,000 km at the top, 3,233 to 3,500 km at the bottom (NASA papers)."""
    _, T, d, err = M.orbit(40)
    assert T == pytest.approx(6.5, abs=0.15) and d.max() == pytest.approx(71_000, rel=0.02) and 3_100 < d.min() < 3_600 and err < 1e-10


def test_throw_agrees_with_the_model_with_the_sun():
    """Second method: lunar_package_model, frame at rest with the Sun's pull. Same level throw, distance and angle after the same time."""
    a = L.level_from_pole(2.38)
    y = M.fly(M.level_from_north(2.38, 0.0), a['days'] * M.DAY).y[:3, -1] - M.MOON
    assert np.linalg.norm(y) * M.LU == pytest.approx(64_515, rel=0.02)
    assert np.degrees(np.arccos(y[2] / np.linalg.norm(y))) == pytest.approx(a['angle'], abs=2)


def test_energy_is_kept():
    y = M.fly(M.level_from_north(2.36, 1.0), 2 * M.DAY).y
    def jacobi(s):
        r1, r2 = np.linalg.norm(s[:3] - [-M.MU, 0, 0]), np.linalg.norm(s[:3] - M.MOON)
        return s[0] ** 2 + s[1] ** 2 + 2 * (1 - M.MU) / r1 + 2 * M.MU / r2 - s[3:] @ s[3:]
    assert jacobi(y[:, -1]) == pytest.approx(jacobi(y[:, 0]), abs=1e-6)


def test_open_share_by_hand():
    """Heading runs evenly once round in ten steps; 50 m/s at 2,400 m/s is 1.19 degrees to each side: 2.4 of 360."""
    rows = [dict(heading=36.0 * i, v=2.4) for i in range(10)]
    assert M.open_share(rows, 1.0)[0] == pytest.approx(2.39 / 360, abs=0.003)


def test_haul_by_hand():
    """2,600 km one way at 10 km/h, 60% of the time: 10 trips a year of 15 t; 17,500 t take some 115 trucks."""
    assert np.median(M.haul()['trucks']) == pytest.approx(115, rel=0.3)
