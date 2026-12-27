"""A dead collector that turns to the Sun like a weather vane, and the force that holds a rope of orbits (A-057; rq-2-30, rq-1-41).
Disc of film, heavy bus on a boom on the sunward side. The film swallows light (no mirror), so the push is along the light and acts at its middle.
SI units. "assumed" means judgement."""
from __future__ import annotations
import numpy as np
import ring_shape_model as RS
import swarm_orbit_model as O

AREA, R_AU = 5e4, 0.81
PRESSURE = 1361.0 / 299_792_458 / R_AU**2          # N/m2 on a surface that swallows the light
RADIUS = np.sqrt(AREA / np.pi)
FILM, BUS = 10_200.0, 1_500.0                      # kg: collector without laser sheet, middle of A-051
AUTHORITY = 3.3e-6                                 # m/s2 a collector can make with sunlight (A-037, for 31 t)


def body(boom, film=FILM, bus=BUS, boom_kg_m=0.5):
    """Mass, offset of the centre of mass from the film, moments of inertia about it (tilt)."""
    b = boom * boom_kg_m
    m = film + bus + b
    d = (bus * boom + b * boom / 2) / m
    I = film * (RADIUS**2 / 4 + d**2) + bus * (boom - d) ** 2 + b * (boom**2 / 12 + (boom / 2 - d) ** 2)
    return m, d, I


def torque(theta, boom, **kw):
    """Turning force back to the Sun at angle theta between film normal and light; lit from either side."""
    m, d, I = body(boom, **kw)
    return -PRESSURE * AREA * np.abs(np.cos(theta)) * d * np.sin(theta)


def catches(boom, **kw):
    """Fastest spin (rad/s) from which it is still caught, starting from facing the Sun; and time of a small swing in hours."""
    m, d, I = body(boom, **kw)
    F = PRESSURE * AREA
    depth = F * d                                                   # integral of |cos| sin over 0..pi = 1
    return np.sqrt(2 * depth / I), 2 * np.pi * np.sqrt(I / (F * d)) / 3600


def push_kept(swing, n=4000, boom=30.0, **kw):
    """Mean push toward the outside, as a share of full, over an undamped swing of this size (rad). One-axis swing, flown in small steps."""
    m, d, I = body(boom, **kw)
    k = PRESSURE * AREA * d / I
    dt = 2 * np.pi / np.sqrt(k) / 800
    th, w, s = swing, 0.0, []
    for _ in range(n):
        w += -0.5 * dt * k * abs(np.cos(th)) * np.sin(th)
        th += dt * w
        w += -0.5 * dt * k * abs(np.cos(th)) * np.sin(th)
        s.append(abs(np.cos(th)))                                   # light swallowed; all of its push is outward
    return float(np.mean(s))


def beta(mass):
    """Push of sunlight over pull of the Sun, light swallowed."""
    return PRESSURE * AREA / mass / (O.MU / (R_AU * O.AU) ** 2)


def dead(lost, mass, share=0.01, cover=1.0, fail=0.05, limit=1e-4):
    """Unit that lost this share of its push: speed through its neighbours and days until it must be gone (rule of A-045)."""
    r = RS.dead_unit(share, cover, beta=beta(mass) * lost, )
    return dict(speed_m_s=r["speed_m_s"], days=r["days_allowed"], years_to_a_hit=r["years_to_a_hit"])


def hold_force(mass, spread=0.05, tilt_error=np.radians(1.0), years=25.0, gap=61e3):
    """m/s2 needed along or across: unequal push between units, a wrong angle, and the slow slide along the path seen in A-045."""
    a = PRESSURE * AREA / mass
    return dict(push=a, unequal_ageing=a * spread, wrong_angle=a * np.sin(tilt_error), slide=2 * 2.5 * gap / (years * O.YEAR) ** 2)
