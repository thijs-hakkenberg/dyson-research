"""Can a 240 m collector membrane act as one laser emitter toward a relay near Earth? (rq-2-36)

The membrane's back is covered with laser tiles. Each tile listens to a pilot beam sent by the relay and
returns the conjugate phase, so slow bending of the sheet cancels itself. What is left over is counted here:
  - bending inside one tile, and the tile's own tip/tilt error
  - motion between listening and sending (loop delay)
  - pilot photon noise and errors in the shared phase reference (these enter twice)
  - aiming ahead: the relay moves during the light's return trip, so the answer leaves at an angle to the
    pilot, and that angle has to be added from *measured* tile positions
It also counts how often the relay is on a side of the membrane that can emit at all.

Two builds are compared: lasers printed on the flexing film, and stiff tiles held at three points so the
film bends between them. Screening model. Ranges in RANGE marked "assumed" are judgement.
"""
from __future__ import annotations
import numpy as np
from scipy.special import j0, j1
from power_link_model import AU, C, SIGMA, UNIT_AREA, UNIT_AU, UNIT_EFF, chain_efficiency, CHAINS, STAGE

LAM = 1.064e-6
K = 2 * np.pi / LAM
MU = 1.327e20
D_EMIT = 240.0
D_RX = 3768.0               # relay receiver that fits the 240 m emitter; the recommended 120 m sheet needs 6.5 km
H_PLANCK = 6.626e-34
SRP0 = 4.56e-6 * 1.1        # N/m2 at 1 AU, near-black sheet

# (low, mode, high)
RANGE = {
    "tile": (0.03, 0.05, 0.10, "m, tile side; design choice"),
    "tension": (0.3, 0.5, 2.0, "N/m; 0.5 is Claude's collector spec"),
    "sag_cut": (1.0, 2.0, 5.0, "assumed: how far seams and sectors cut the free sag"),
    "ripple": (0.0005, 0.002, 0.01, "m rms, assumed: wrinkles and seams"),
    "ripple_len": (1.0, 3.0, 10.0, "m, assumed"),
    "vib": (0.0003, 0.002, 0.01, "m rms, assumed: leftover vibration"),
    "stiff_pass": (0.001, 0.003, 0.01, "assumed: share of the film's bend that reaches a stiff tile"),
    "tilt_err": (5e-8, 2e-7, 1e-6, "rad, assumed: tile tip/tilt error"),
    "ref_err": (5e-9, 1.5e-8, 4e-8, "m path, assumed: shared phase reference"),
    "metrology": (2e-5, 5e-5, 2e-4, "m, assumed: tile position relative to its neighbours"),
    "fill": (0.75, 0.85, 0.95, "assumed: share of the face that emits"),
    "dead": (0.01, 0.03, 0.10, "assumed: failed tiles"),
    "aim": (0.05e-9, 0.2e-9, 1e-9, "rad, assumed: error in where the relay will be"),
    "tile_flat": (1e-8, 2e-8, 5e-8, "m rms, assumed: tile optics"),
}


def draw(n, seed=1, **fixed):
    rng = np.random.default_rng(seed)
    p = {}
    for k, (lo, mo, hi, _) in RANGE.items():
        # wide ranges are drawn in log space
        p[k] = np.exp(rng.triangular(*np.log([lo, mo, hi]), n)) if hi / lo > 4 else rng.triangular(lo, mo, hi, n)
    p.update({k: np.full(n, float(v)) for k, v in fixed.items()})
    return p


# ---------- geometry ----------
def orbit(n=720, r=UNIT_AU):
    """Distance, angle between the anti-Sun direction and Earth, and lead angle, round the synodic cycle."""
    a = (np.arange(n) + 0.5) / n * 2 * np.pi                    # Earth minus collector longitude
    earth = np.stack([np.cos(a), np.sin(a)], -1)
    los = earth - np.array([r, 0.0])
    d = np.linalg.norm(los, axis=-1)
    u = los / d[:, None]
    alpha = np.arccos(np.clip(u[:, 0], -1, 1))                  # 0 = straight away from the Sun
    v_c, v_e = np.sqrt(MU / (r * AU)), np.sqrt(MU / AU)
    dv = np.stack([-np.sin(a), np.cos(a)], -1) * v_e - np.array([0.0, v_c])
    trans = np.abs(dv[:, 0] * -u[:, 1] + dv[:, 1] * u[:, 0])
    return dict(phase=a, dist=d * AU, alpha=alpha, lead=2 * trans / C)


def caught_airy(dist, beta, aim=0.0, d_emit=D_EMIT, d_rx=D_RX, m=48):
    """Share of a perfect beam that lands on the receiver. The emitter seen at angle beta is an ellipse."""
    dist, beta = np.broadcast_arrays(np.atleast_1d(dist).astype(float), np.atleast_1d(beta).astype(float))
    r = (np.arange(m) + 0.5) / m
    q = (np.arange(m) + 0.5) / m * 2 * np.pi
    x, y = (r[:, None] * np.cos(q)).ravel(), (r[:, None] * np.sin(q)).ravel()
    w = np.repeat(r, m) * 2 / m / m * np.pi * 1.0
    out = np.empty(dist.shape)
    for i in np.ndindex(dist.shape):
        cb = np.cos(beta[i])
        s = np.pi * d_emit / LAM * (d_rx / 2) / dist[i]
        off = aim * dist[i] / (d_rx / 2)
        v = s * np.hypot((x + off) * cb, y)
        out[i] = np.sum(w * (2 * j1(v) / np.maximum(v, 1e-9)) ** 2) * s * s * cb / (4 * np.pi)
    return out


def pointing(side="back", beta_max=np.radians(60), n=180, m=40, d_emit=D_EMIT, d_rx=D_RX):
    """Best membrane turn at each point of the orbit: sunlight lost by turning against beam caught.

    side: 'back' emits only from the shaded face; 'both' from either face; 'separate' is a second,
    freely turning sheet that carries the lasers.
    """
    o = orbit(n)
    turn = np.radians(np.linspace(0, 85, 86))
    sun = np.zeros(n); beam = np.zeros(n)
    for i in range(n):
        if side == "separate":
            sun[i], beam[i] = 1.0, caught_airy(o["dist"][i], 0.0, d_emit=d_emit, d_rx=d_rx, m=m)[0]
            continue
        b = np.abs(o["alpha"][i] - turn)
        if side == "both":
            b = np.minimum(b, np.pi - b)
        ok = b <= beta_max
        if not ok.any():
            continue
        c = np.zeros_like(turn)
        c[ok] = caught_airy(o["dist"][i], b[ok], d_emit=d_emit, d_rx=d_rx, m=m)
        j = np.argmax(np.cos(turn) * c)
        sun[i], beam[i] = np.cos(turn[j]), c[j]
    return dict(o, sun=sun, beam=beam)


# ---------- phase errors ----------
PILOT = (10.0, 2.0)         # W and mirror diameter (m) per collector; design choice
LOOPS = np.logspace(-5, -1, 25)


def pilot_photons(dist, tile, loop, power=PILOT[0], d_pilot=PILOT[1], eta=0.5):
    """Photons one tile detects per loop from a pilot of `power` watts sent through a `d_pilot` mirror."""
    spot = np.pi / 4 * (1.22 * 2 * LAM * dist / d_pilot) ** 2
    return eta * power * 0.84 / spot * tile**2 * loop / (H_PLANCK * C / LAM)


def path_errors(p, dist, lead, stiff=True, d_emit=D_EMIT, pilot=PILOT):
    """Leftover optical path error (m rms) by cause. The loop time is tuned for each draw:
    a longer loop gathers more pilot light but lets the sheet move further."""
    srp = SRP0 / UNIT_AU**2
    R = d_emit / 2
    kap_sag = srp / (2 * p["tension"]) / p["sag_cut"]            # curvature of the sagging sheet
    kap_rip = (2 * np.pi / p["ripple_len"]) ** 2 * p["ripple"]
    kap = np.hypot(kap_sag, kap_rip)
    f1 = 2.405 / (np.pi * d_emit) * np.sqrt(p["tension"] / 0.2)  # lowest mode at 200 g/m2
    if stiff:
        kap = kap * p["stiff_pass"]
    drift = 2 * np.pi * f1 * 3 * p["vib"]                        # m/s; motion spread over modes, ~3x the lowest
    per_s = pilot_photons(dist, p["tile"], 1.0, *pilot)
    err = lambda t: np.hypot(drift * t, 1 / np.sqrt(per_s * t) / K)
    loop = LOOPS[np.argmin([err(t) for t in LOOPS], axis=0)]
    e = {
        "bend in tile": 0.0373 * np.sqrt(2) * kap * p["tile"] ** 2,
        "tile tilt": p["tilt_err"] * p["tile"] / np.sqrt(6),
        "tile optics": p["tile_flat"],
        "loop delay": drift * loop,
        "pilot noise": 1 / np.sqrt(per_s * loop) / K,
        "phase reference": 2 * p["ref_err"],
        "lead angle": lead * p["metrology"],
    }
    return e, dict(sag=srp * R * R / (4 * p["tension"]) / p["sag_cut"], f1=f1, photons=per_s * loop, loop=loop)


def strehl(path_rms):
    return np.exp(-(K * path_rms) ** 2)


def delivered(p, dist, lead, **kw):
    e, _ = path_errors(p, dist, lead, **kw)
    tot = np.sqrt(sum(v**2 for v in e.values()))
    return p["fill"] * (1 - p["dead"]) * strehl(tot), tot


def direct_sum(n_side=60, path_rms=0.0, dead=0.0, fill=1.0, dist=1.7 * AU, seed=0, m=24):
    """Check on the formulas: add up the field of every tile of a round array over the receiver."""
    rng = np.random.default_rng(seed)
    g = (np.arange(n_side) + 0.5) / n_side * D_EMIT - D_EMIT / 2
    X, Y = np.meshgrid(g, g); keep = X**2 + Y**2 < (D_EMIT / 2) ** 2
    X, Y = X[keep], Y[keep]
    d = D_EMIT / n_side
    amp = (rng.random(X.size) >= dead).astype(float)
    ph = K * path_rms * rng.standard_normal(X.size)
    r = (np.arange(m) + 0.5) / m * D_RX / 2; q = np.arange(m) / m * 2 * np.pi
    x, y = (r[:, None] * np.cos(q)).ravel(), (r[:, None] * np.sin(q)).ravel()
    w = np.repeat(r, m) * (D_RX / 2 / m) * (2 * np.pi / m)
    a = d * np.sqrt(fill)                                       # emitting side of each tile
    F = np.exp(1j * (K / dist * (np.outer(x, X) + np.outer(y, Y)) + ph)) @ amp
    el = (np.sinc(a * x / LAM / dist) * np.sinc(a * y / LAM / dist)) ** 2
    I = np.abs(F * a * a) ** 2 * el / (LAM * dist) ** 2
    return float(np.sum(I * w) / (amp.sum() * a * a))


# ---------- results ----------
def aim_loss(aim, d_emit=D_EMIT, d_rx=D_RX):
    """Light lost, at the greatest distance, when the beam lands `aim` radians off centre."""
    g = np.linspace(0, 5e-9, 21)
    far = orbit()["dist"].max()
    c = np.array([caught_airy(far, 0.0, aim=a, d_emit=d_emit, d_rx=d_rx, m=32)[0] for a in g])
    return np.interp(aim, g, c / c[0])


def link_with_emitter(n=20_000, seed=1, side="separate", phases=24, d_emit=D_EMIT, d_rx=D_RX, **kw):
    """Relay chain with the assumed optical_path stage replaced by this model."""
    pt = pointing(side, n=phases, m=32, d_emit=d_emit, d_rx=d_rx)
    p = draw(n, seed + 7)
    pick = np.random.default_rng(seed + 9).integers(0, phases, n)
    good, tot = delivered(p, pt["dist"][pick], pt["lead"][pick], d_emit=d_emit, **kw)
    good = good * aim_loss(p["aim"], d_emit, d_rx)
    rng = np.random.default_rng(seed); e = np.ones(n)
    for s in CHAINS["direct_relay"]:
        if s != "optical_path":
            e *= rng.triangular(*STAGE[s], n)
    geo = float((pt["sun"] * pt["beam"]).mean())
    return dict(optics=good * geo, path=tot, geometry=geo, eff=e * good * geo, sending=float((pt["beam"] > 0).mean()))


def temperature(watts_per_m2, eps=0.88):
    """Temperature (K) of a sheet that radiates from both faces."""
    return (watts_per_m2 / (2 * eps * SIGMA)) ** 0.25


def mass_trade(d, kg_emit=1.5, kg_rx=1.0, units_per_relay=1500, dc_to_laser=0.5):
    """Separate emitter of diameter d against the relay receiver it needs (kg per relay). kg/m2 are assumed."""
    rx = 2.44 * LAM * 1.7 * AU / d + 4 * 1e-9 * 1.7 * AU
    area = np.pi / 4 * d**2
    dc = 1361 / UNIT_AU**2 * UNIT_AREA * UNIT_EFF
    return dict(receiver_km=rx / 1e3, emitter_t=kg_emit * area / 1e3, emitters_kt=units_per_relay * kg_emit * area / 1e6,
                receiver_kt=kg_rx * np.pi / 4 * rx**2 / 1e6, temperature_K=float(temperature(dc * (1 - dc_to_laser) / area)))


def summary(n=20_000):
    q = lambda x: [float(v) for v in np.percentile(x, [10, 50, 90])]
    o = orbit()
    gross = 1361 / UNIT_AU**2 * UNIT_AREA * UNIT_EFF
    s = 1361 / UNIT_AU**2
    far, lead = o["dist"].max(), o["lead"].max()
    p = draw(n)
    out = {"lead_angle_urad": [float(o["lead"].min() * 1e6), float(o["lead"].max() * 1e6)],
           "earth_on_shaded_side": float((o["alpha"] < np.pi / 2).mean()),
           "sheet_temperature_K": float(temperature(0.9 * s - s * UNIT_EFF * 0.5)), "builds": {}, "layouts": {}}
    for name, stiff in (("lasers on the film", False), ("stiff tiles", True)):
        e, info = path_errors(p, far, lead, stiff=stiff)
        d, tot = delivered(p, far, lead, stiff=stiff)
        out["builds"][name] = dict(path_error_nm=[v * 1e9 for v in q(tot)], beam_quality=q(strehl(tot)), sent_well=q(d),
                                   chance_half_quality=float((strehl(tot) > 0.5).mean()),
                                   by_cause_nm={k: [v * 1e9 for v in q(x)] for k, x in e.items()})
    out["sheet"] = dict(sag_m=q(info["sag"]), lowest_mode_Hz=q(info["f1"]), loop_ms=[1e3 * v for v in q(info["loop"])], pilot_photons=q(info["photons"]))
    for side in ("back", "both", "separate"):
        r = link_with_emitter(n, side=side)
        out["layouts"][side] = dict(sending_share=r["sending"], geometry=r["geometry"], optics_p10_50_90=q(r["optics"]), link_p10_50_90=q(r["eff"]),
                                    units_for_1TW=[float(1e12 / v / gross) for v in q(r["eff"])[::-1]])
    out["tolerance"] = {f"{x}nm": float(strehl(x * 1e-9)) for x in (10, 25, 50, 75, 100, 141, 200)}
    out["by_tile_size"] = {f"{t:g}m": dict(on_film=q(strehl(delivered(draw(n, tile=t), far, lead, stiff=False)[1])), stiff=q(strehl(delivered(draw(n, tile=t), far, lead)[1])),
                                           tiles_per_unit=float(np.pi / 4 * D_EMIT**2 * 0.85 / t**2)) for t in (0.01, 0.02, 0.05, 0.1, 0.2)}
    out["by_metrology"] = {f"{int(round(x * 1e6))}um": q(strehl(delivered(draw(n, metrology=x), far, lead)[1])) for x in (1e-5, 5e-5, 1e-4, 2e-4, 5e-4)}
    out["by_aim_error"] = {f"{a:g} nrad": float(aim_loss(a * 1e-9)) for a in (0.1, 0.5, 1, 2, 3, 5)}
    out["by_pilot"] = {f"{w:g} W, {m:g} m": q(strehl(delivered(p, far, lead, pilot=(w, m))[1])) for w, m in ((1, 1), (10, 1), (10, 2), (100, 2))}
    out["by_emitter_diameter"] = {}
    for d in (60, 80, 100, 120, 160, 240):
        t = mass_trade(d); r = link_with_emitter(n, d_emit=float(d), d_rx=t["receiver_km"] * 1e3)
        out["by_emitter_diameter"][f"{d}m"] = dict(t, total_kt=t["emitters_kt"] + t["receiver_kt"], link_p50=float(np.median(r["eff"])))
    return out
