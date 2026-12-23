import numpy as np, pytest
import membrane_emitter_model as M


def test_airy_matches_closed_form():
    d = 1.7 * M.AU
    v = np.pi * M.D_EMIT / M.LAM * (M.D_RX / 2) / d
    assert M.caught_airy(d, 0.0)[0] == pytest.approx(1 - M.j0(v) ** 2 - M.j1(v) ** 2, abs=0.005)


def test_slanted_beam_is_wider():
    a, b = M.caught_airy(1.7 * M.AU, np.radians([0, 60]))
    assert b < a


@pytest.mark.parametrize("rms,dead,fill", [(0, 0, 1), (50e-9, 0, 1), (100e-9, 0, 1), (50e-9, 0.1, 0.8)])
def test_formula_matches_tile_by_tile_sum(rms, dead, fill):
    perfect = M.direct_sum()
    got = np.mean([M.direct_sum(path_rms=rms, dead=dead, fill=fill, seed=s) for s in range(4)])
    assert got / perfect == pytest.approx(M.strehl(rms) * (1 - dead) * fill, rel=0.03)


def test_geometry():
    o = M.orbit(3600)
    # Earth is behind the collector only within acos(r) of alignment
    assert (o["alpha"] < np.pi / 2).mean() == pytest.approx(np.arccos(0.7) / np.pi, abs=0.002)
    assert o["dist"].min() / M.AU == pytest.approx(0.3, abs=1e-3)
    v = np.sqrt(M.MU / M.AU)
    assert o["lead"].max() == pytest.approx(2 * (v + v / np.sqrt(0.7)) / M.C, rel=0.01)


def test_layouts_are_ordered():
    g = {s: (lambda r: (r["sun"] * r["beam"]).mean())(M.pointing(s, n=24, m=24)) for s in ("back", "both", "separate")}
    assert g["back"] < g["both"] < g["separate"] <= 1


def test_smaller_tiles_forgive_bending():
    a, b = (M.path_errors(M.draw(10, tile=t), 1.7 * M.AU, 4e-4, stiff=False)[0]["bend in tile"] for t in (0.05, 0.1))
    assert np.allclose(b / a, 4)


def test_repeatable():
    assert np.array_equal(M.draw(5)["tile"], M.draw(5)["tile"])


def test_stiff_tiles_beat_film_and_stronger_pilot_helps():
    p, far = M.draw(2000), 1.7 * M.AU
    q = lambda **k: np.median(M.strehl(M.delivered(p, far, 4e-4, **k)[1]))
    assert q(stiff=False) < q(stiff=True)
    assert q(pilot=(1, 1)) < q(pilot=(100, 2))


def test_mass_trade_has_a_minimum_inside_the_range():
    m = [(lambda t: t["emitters_kt"] + t["receiver_kt"])(M.mass_trade(d)) for d in (40, 110, 240)]
    assert m[1] < min(m[0], m[2])


def test_aim_error_costs_light():
    a = M.aim_loss(np.array([0, 1e-9, 4e-9]))
    assert a[0] == 1 and a[0] > a[1] > a[2]
