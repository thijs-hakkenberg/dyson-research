"""Hand-size recalculation of the printed figures of Paper 04, version B (A-032).

The paper has no code of its own: smelting_sim.py is a later model of another question (rq-0-56).
Every figure here follows from the paper's own equations. Melt properties are assumed, typical for
liquid iron and slag; the ranges are in PROPS.
    python paper04_recheck.py
"""
import json
from pathlib import Path

import numpy as np

G = 9.80665
OUT = Path(__file__).resolve().parents[1] / 'data/paper04-references/results.json'
# low, middle, high. The paper prints the density difference; the others it does not give.
PROPS = dict(drho=(3000.0, 3000.0, 4200.0), mu=(0.007, 0.006, 0.005), rho=(7000.0, 7000.0, 7000.0),
             beta=(0.8e-4, 1.2e-4, 1.6e-4))
MASS = {  # tonnes, table "Mass breakdown for Architecture C"
    'core': (80, 100), 'arm': (15, 20), 'bearings': (3, 5), 'furnaces': (20, 30), 'zone refining': (5, 8),
    'electrolysis': (8, 12), 'power': (40, 60), 'thermal': (15, 25), 'habitat': (30, 40), 'feedstock': (10, 15),
    'docking': (10, 15), 'counter-rotation': (5, 8), 'contingency': (50, 70)}


def stokes(g, d, drho=3000.0, mu=0.006):
    """Equation 1 of the paper; d is the droplet diameter in m, g in Earth gravities."""
    return 2 * (d / 2) ** 2 * drho * g * G / (9 * mu)


def with_drag(g, d, drho=3000.0, mu=0.006, rho=7000.0):
    """Same balance with the Schiller-Naumann drag, for droplets too fast for Stokes."""
    v = stokes(g, d, drho, mu)
    for _ in range(200):
        re = rho * v * d / mu
        v = 0.5 * v + 0.5 * stokes(g, d, drho, mu) / (1 + 0.15 * re ** 0.687)
    return v


def grashof(g, length=0.5, dt=100.0, beta=1.2e-4, mu=0.006, rho=7000.0):
    return g * G * beta * dt * length ** 3 / (mu / rho) ** 2


def g_needed(v, d, drho=3000.0, mu=0.006):
    return v / stokes(1.0, d, drho, mu)


def analyse():
    lo, mid, hi = ({k: v[i] for k, v in PROPS.items()} for i in range(3))
    vel = lambda f, g, d, q: f(g, d, q['drho'], q['mu'])
    total = [sum(m[i] for m in MASS.values()) for i in (0, 1)]
    dry = [sum(m[i] for k, m in MASS.items() if k != 'contingency') for i in (0, 1)]
    return dict(
        slag_mm_per_s={f'{g} g, {d * 1e3:g} mm': dict(stokes=[1e3 * vel(stokes, g, d, q) for q in (lo, mid, hi)],
                                                     drag=[1e3 * vel(with_drag, g, d, q) for q in (lo, mid, hi)])
                       for g in (0.01, 0.05, 0.1, 1.0) for d in (1e-4, 1e-3, 2e-3)},
        g_for_half_mm_per_s={f'{d * 1e6:g} um': g_needed(5e-4, d) for d in (5e-5, 1e-4, 2e-4, 5e-4, 1e-3)},
        grashof_001g=[grashof(0.01, beta=q['beta'], mu=q['mu']) for q in (lo, mid, hi)],
        rpm_for_01g_50m=float(np.sqrt(0.1 * G / 50) * 30 / np.pi), g_at_14rpm_50m=float((1.4 * np.pi / 30) ** 2 * 50 / G),
        mass_table=dict(sum=total, printed=[340, 430], contingency_share=[MASS['contingency'][i] / dry[i] for i in (0, 1)],
                        rotation_parts=[sum(MASS[k][i] for k in ('arm', 'bearings', 'counter-rotation')) for i in (0, 1)]),
        roadmap=dict(sum=[100 + 300 + 150, 160 + 400 + 250], share_of_50B=[0.55 / 50, 0.81 / 50],
                     share_of_10_to_15B=[0.55 / 15, 0.81 / 10]),
        levitated_volume_cm3=[float(np.pi / 6 * d ** 3 / 1e3) for d in (6.0, 8.0)])


if __name__ == '__main__':
    r = analyse()
    OUT.write_text(json.dumps(r, indent=1) + '\n')
    print(json.dumps(r, indent=1))
