"""Swing of a dead collector with a soft, damped hinge between film and boom (A-060; rq-2-30, rq-1-41). SI units.
The light pushes the film along its own direction; the bus hangs from it on the sunward side."""
from __future__ import annotations
import numpy as np
import sun_facing_model as S

FORCE = S.PRESSURE * S.AREA


def bodies(boom=20.0, film=S.FILM, bus=S.BUS):
    """Inertia of the film, of the boom with bus about the hinge (reduced), and the pull stiffness (N m) facing the Sun."""
    mb = bus + 0.5 * boom / 2
    return film * S.RADIUS**2 / 4, mb * film / (mb + film) * boom**2, FORCE * mb / (mb + film) * boom


def best_hinge(boom=20.0, ratio=1.0, **kw):
    """Hinge as stiff as the pull times ratio; damper at the strongest loss for the slow swing."""
    If, Ib, P = bodies(boom, **kw)
    k = ratio * P
    lo = P * k / (P + k)
    w = np.sqrt(np.sqrt(lo * P) / If)
    return k, np.sqrt(k * (P + k)) / w


def modes(boom=20.0, k=None, c=None, bend=None, outer=0.75):
    """Damping of the slow swing (share of critical) and its period (h). bend: stiffness (N m) between the inner film and the outer part that holds most of the inertia."""
    If, Ib, P = bodies(boom)
    if k is None:
        k, c = best_hinge(boom)
    if bend is None:
        I, K, C = np.diag([If, Ib]), np.array([[k, -k], [-k, k + P]]), c * np.array([[1, -1], [-1, 1.0]])
    else:
        I = np.diag([If * (1 - outer), Ib, If * outer])
        K = np.array([[k + bend, -k, -bend], [-k, k + P, 0], [-bend, 0, bend]])
        C = c * np.array([[1, -1, 0], [-1, 1, 0], [0, 0, 0.0]])
    n = len(I); Ii = np.linalg.inv(I)
    ev = np.linalg.eigvals(np.block([[np.zeros((n, n)), np.eye(n)], [-Ii @ K, -Ii @ C]]))
    osc = ev[ev.imag > 1e-9]
    s = osc[np.argmin(np.abs(osc))]
    slowest = -1 / ev.real.max()
    return dict(damping=float(-s.real / abs(s)), period_h=float(2 * np.pi / abs(s) / 3600), efold_h=float(slowest / 3600))


def fly(start_deg, spin=0.0, boom=20.0, ratio=1.0, damper=1.0, days=60, dt=20.0, offset=0.0, share=0.01, side=0.0):
    """From this tilt: harm added up (1 = allowance used), time to stay under 10 degrees, last tilt. offset: metres between middle of push and middle of film."""
    If, Ib, P = bodies(boom)
    k, c = best_hinge(boom, ratio); c *= damper
    m = S.body(boom)[0]
    most, slope = 1 / S.dead(1.0, m, share)["days"], 100 / S.dead(0.01, m, share)["days"]     # harm per day at full loss, and per unit of small loss: a unit that swings out of a thin rope is no worse
    n = int(days * 86400 / dt)
    th = ph = np.radians(start_deg); w = v = spin
    harm, last, TH = 0.0, 0.0, []
    for i in range(n):
        co = abs(np.cos(th))
        h = k * (ph - th) + c * (v - w)
        w += dt * (h + FORCE * co * offset * np.cos(th)) / If
        v += dt * (-P * co * np.sin(ph) - h) / Ib
        th += dt * w; ph += dt * v
        harm += min((1 - co) * slope, most) * dt / 86400
        if abs(np.degrees(th)) > 10: last = i * dt / 86400
        if i % 200 == 0: TH.append(np.degrees(th))
    return dict(harm=harm, days_to_10_deg=last, tilt_end=float(np.degrees(th)), path=TH)


def standing_tilt(uneven, boom=20.0, ratio=1.0):
    """Degrees of the film, if the push rises evenly from one edge to the other by this share (its middle moves uneven x R/8).
    The boom leans until the pull balances, and the hinge gives way on top of that. Small angles."""
    P = bodies(boom)[2]
    turn = FORCE * uneven * S.RADIUS / 8
    return float(np.degrees(turn / P * (1 + 1 / ratio)))
