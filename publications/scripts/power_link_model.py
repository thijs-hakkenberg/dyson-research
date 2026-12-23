"""Power link from a 0.7 AU swarm to the grid: efficiency, apertures, relay size (rq-2-23, rq-1-11, rq-2-20).

Screening model. Each stage efficiency is a triangular range (low, mode, high). `SOURCE` says where a
range comes from; "assumed" means engineering judgement with no source found, so results that hinge on
it are a reason to go and measure, not a finding.
"""
from __future__ import annotations
import numpy as np

C = 2.998e8
AU = 1.496e11
SIGMA = 5.67e-8
GEO_RANGE = 3.75e7          # m, GEO to a mid-latitude station
P_LIMIT = 230.0             # W/m2 at beam centre, NASA reference-system limit (23 mW/cm2)
UNIT_AREA, UNIT_AU, UNIT_EFF, UNITS = 5e4, 0.7, 0.35, 100_000
EMITTER = 120.0              # m, separate laser sheet on each collector; lightest with its receiver (rq-2-36)
GROSS_W = 1361 / UNIT_AU**2 * UNIT_AREA * UNIT_EFF * UNITS

# (low, mode, high)
STAGE = {
    "dc_to_laser": (0.40, 0.50, 0.65),
    "optical_path": (0.533, 0.676, 0.776),
    "short_hop": (0.75, 0.88, 0.95),
    "laser_pv": (0.50, 0.55, 0.69),
    "dc_to_rf": (0.65, 0.75, 0.85),
    "rf_collection": (0.85, 0.90, 0.95),
    "atmosphere_rf": (0.95, 0.98, 0.99),
    "rectenna": (0.75, 0.82, 0.88),
    "grid": (0.93, 0.96, 0.98),
    "clear_sky": (0.45, 0.65, 0.85),
    "atmosphere_opt": (0.70, 0.80, 0.88),
}
SOURCE = {
    "dc_to_laser": "rq-1-11: 40-60% for fibre lasers; top end assumed for diode arrays",
    "optical_path": "membrane_emitter_model.link_with_emitter, separate 120 m emitter sheet and 6.5 km receiver: P10/50/90 = 59/66/73%, "
                    "triangle fitted to those (rq-2-36, 2026-12-23). Most inputs of that model are assumed. Before: 75-95%, assumed",
    "short_hop": "assumed: spill, pointing loss and optics where the beam does not cross 1.7 AU",
    "laser_pv": "55% at 1,070 nm (8-junction InGaAsP/InP); 68.9% record GaAs cell under laser light (Fraunhofer ISE 2021)",
    "dc_to_rf": "assumed; EPRI 2024 block diagram uses 90% as a theoretical figure",
    "rf_collection": "assumed: Gaussian beam cut at the rectenna edge",
    "atmosphere_rf": "assumed, 5.8 GHz",
    "rectenna": "60% measured in the 1970s, ~85-90% claimed for single diodes",
    "grid": "assumed",
    "clear_sky": "assumed: site diversity, no storage",
    "atmosphere_opt": "assumed, ~1 um clear sky",
}
CHAINS = {
    # collector lasers straight to a relay in GEO, relay turns light into 5.8 GHz
    "direct_relay": ["dc_to_laser", "optical_path", "laser_pv", "dc_to_rf", "rf_collection", "atmosphere_rf", "rectenna", "grid"],
    # collectors first beam to an aggregator station in the swarm, which sends the light on to the relay
    "aggregator_relay": ["dc_to_laser", "short_hop", "laser_pv", "dc_to_laser", "optical_path", "laser_pv", "dc_to_rf", "rf_collection", "atmosphere_rf", "rectenna", "grid"],
    # relay is a steering mirror, ground stations are laser PV
    "mirror_relay_optical_ground": ["dc_to_laser", "optical_path", "short_hop", "clear_sky", "atmosphere_opt", "laser_pv", "grid"],
}


def tri(rng, key, n):
    return rng.triangular(*STAGE[key], n)


def chain_efficiency(name, n=20_000, seed=1):
    rng = np.random.default_rng(seed)
    e = np.ones(n)
    for s in CHAINS[name]:
        e *= tri(rng, s, n)
    return e


def distances(n=2000, r=UNIT_AU):
    """Swarm-to-Earth distance (m), units spread evenly round a circle of radius r."""
    a = (np.arange(n) + 0.5) / n * 2 * np.pi
    return AU * np.sqrt(1 + r * r - 2 * r * np.cos(a))


def optical_spot(d, emitter, jitter=0.0, lam=1.064e-6):
    """Diameter (m) holding the central lobe plus +/-2 sigma of pointing jitter (rad)."""
    return 2.44 * lam * d / emitter + 4 * jitter * d


def microwave_pair(p_grid, eff_ground=0.80, f=5.8e9, rng_m=GEO_RANGE, collect=0.90):
    """Rectenna and transmitter diameters (m) for one station with the beam centre at P_LIMIT.

    Gaussian beam: peak = 2P/(pi w^2); 90% falls inside 1.07 w. The transmitter is cut at 1.5 waists.
    """
    p = p_grid / eff_ground
    w = np.sqrt(2 * p / (np.pi * P_LIMIT))
    rect = 2 * w * np.sqrt(-np.log(1 - collect) / 2)
    w0 = C / f * rng_m / (np.pi * w)
    return rect, 3 * w0


def relay(p_grid, stations=1, emitter=EMITTER, jitter=1e-9, t_rad=360.0, pv=0.55, rf=0.75, ground=0.80 * 0.90,
          kg_rx=1.0, kg_rad=3.0, kg_tx=6.0):
    """One GEO relay feeding `stations` stations of p_grid watts. Areal masses (kg/m2) are assumed."""
    rf_out = stations * p_grid / ground
    light_in = rf_out / (pv * rf)
    waste = light_in - rf_out
    rx_d = optical_spot(distances().max(), emitter, jitter)
    rad = waste / (2 * 0.88 * SIGMA * t_rad**4)
    _, tx_d = microwave_pair(p_grid)
    rx_a, tx_a = np.pi / 4 * rx_d**2, stations * np.pi / 4 * tx_d**2
    # the receiver's own two faces radiate too, once it is that large
    extra = max(0.0, rad - rx_a)
    m = kg_rx * rx_a + kg_rad * extra + kg_tx * tx_a
    return dict(light_in=light_in, waste=waste, rx_d=rx_d, radiator=rad, extra_radiator=extra, tx_d=tx_d, mass=m,
                flux=light_in / rx_a)


def summary():
    out = {"gross_TW": GROSS_W / 1e12, "chains": {}}
    for c in CHAINS:
        e = chain_efficiency(c)
        p = np.percentile(e, [10, 50, 90])
        out["chains"][c] = dict(p10=p[0], p50=p[1], p90=p[2], delivered_TW_p50=p[1] * GROSS_W / 1e12,
                                p_reach_1TW=float((e * GROSS_W >= 1e12).mean()), units_for_1TW=1e12 / p[1] / (GROSS_W / UNITS),
                                units_for_1TW_p10_p90=[1e12 / x / (GROSS_W / UNITS) for x in (p[2], p[0])])
    d = distances()
    out["distance_AU"] = dict(min=d.min() / AU, mean=d.mean() / AU, max=d.max() / AU)
    out["spot_km"] = {f"{int(em)}m_{j:g}nrad": optical_spot(d.max(), em, j * 1e-9) / 1e3 for em in (10, 100, 120, 240) for j in (0, 1, 10)}
    out["microwave"] = {f"{g}GW": dict(zip(("rectenna_km", "transmitter_km"), (x / 1e3 for x in microwave_pair(g * 1e9)))) for g in (0.5, 1, 2, 5)}
    out["relay"] = {}
    for n in (1, 5, 10, 20, 30):
        r = relay(1e9, n)
        out["relay"][f"{n}GW"] = dict(mass_kt=r["mass"] / 1e6, fleet_Mt=r["mass"] * (1000 / n) / 1e9, receiver_km=r["rx_d"] / 1e3,
                                      transmitter_km=r["tx_d"] / 1e3, radiator_km2=r["radiator"] / 1e6, waste_GW=r["waste"] / 1e9, relays_for_1TW=-(-1000 // n))
    return out
