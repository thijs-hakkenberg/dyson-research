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

# (low, mode, high). The ends come from sources; where the mode is a judgement between them, SOURCE says so.
# Links and what each source measured: publications/data/earth-power-options/SOURCES-2026-12-24.md
STAGE = {
    "dc_to_laser": (0.30, 0.45, 0.65),
    "optical_path": (0.533, 0.676, 0.776),
    "short_hop": (0.75, 0.88, 0.95),
    "rx_fill": (0.85, 0.90, 0.95),
    "laser_pv": (0.40, 0.55, 0.69),
    "relay_derate": (0.656, 0.812, 0.954),
    "dc_dc": (0.85, 0.90, 0.96),
    "dc_to_rf": (0.50, 0.70, 0.80),
    "antenna": (0.85, 0.90, 0.96),
    "rf_collection": (0.84, 0.92, 0.95),
    "atmosphere_rf": (0.95, 0.98, 0.99),
    "rectenna": (0.60, 0.78, 0.85),
    "grid": (0.88, 0.92, 0.96),
    "clear_sky": (0.45, 0.65, 0.85),
    "atmosphere_opt": (0.70, 0.80, 0.88),
    "film_heat": (0.719, 0.851, 0.924),
}
SOURCE = {
    "dc_to_laser": "low: DARPA Excalibur, 30% for coherent fibre arrays (35.4% for a built 100 kW fibre laser, not one coherent beam); "
                   "DARPA states >50% for coherent diode arrays; high end above that and the mode assumed",
    "optical_path": "membrane_emitter_model.link_with_emitter, separate 120 m emitter sheet and 6.5 km receiver: P10/50/90 = 59/66/73%, "
                    "triangle fitted to those (rq-2-36, 2026-12-23). Most inputs of that model are assumed",
    "short_hop": "assumed: spill, pointing loss and optics where the beam does not cross 1.7 AU",
    "rx_fill": "share of the receiver covered with cells; 85% is the target in the MMR-SPS design; mode and high end assumed",
    "laser_pv": "at 20-25 C and 3-33 W/cm2: 39.8% (one junction, 1064 nm, RIT 2026), 55% (eight junctions, 1070 nm, 1 cm2, 2025), 68.9% (858 nm record, Fraunhofer ISE 2021)",
    "relay_derate": "computed: heat and weak light on the relay's cells at 10 GW, triangle fitted to earth_power_options.laser_step",
    "dc_dc": "NASA OTPS 2024: 90%; MMR-SPS: 89% including rotary joints and cables. Ends assumed",
    "dc_to_rf": "NASA OTPS 2024 and Mankins 2012: 70%; low: 50% Caltech tile goal; high: 80% Mankins advanced case. "
                "Built: 68.9% at 2.4 GHz (1975), 35.1% for a 5.8 GHz panel",
    "antenna": "NASA OTPS 2024: 90%; Caltech 96%; low end assumed",
    "rf_collection": "Caltech 84%, MMR-SPS 90%, NASA OTPS 2024 95%; mode a judgement",
    "atmosphere_rf": "MMR-SPS 95%, NASA OTPS 2024 98%; high end assumed",
    "rectenna": "78.7% measured (Raytheon 1975), NASA OTPS 2024 78%; Caltech 60-85%; 59% for a built 5.8 GHz array",
    "grid": "NASA OTPS 2024 and Caltech 90%, MMR-SPS 96%; low end and mode assumed",
    "clear_sky": "assumed: site diversity, no storage",
    "atmosphere_opt": "assumed, ~1 um clear sky",
    "film_heat": "computed: the collector's film at ~361 K against 298 K, triangle fitted to earth_power_options.film_output; not a link stage",
}
# kg/m2 (low, mode, high); the ends are sourced, the modes are judgements. Used by relay() and by earth_power_options.
AREAL_KG = {
    "rx": (0.25, 1.0, 2.0, "light receiver as a solar array: 0.25 (DOE/NASA 1978 design), 0.30 (MMR-SPS design), 2.0 (NASA ARM 26 kW wing, mass allocation); mode a judgement"),
    "tx": (1.5, 6.0, 17.0, "transmitter: 1.5 (Caltech tile built 2018, low power), 4 (MMR-SPS estimate, 1.5 kW/m2 of microwaves), 9.1 and 17 (DOE/NASA 1978: subarrays, whole antenna); mode a judgement"),
    "rad": (2.4, 4.2, 10.0, "radiator, per m2 of panel that radiates from both faces: 4.2 (carbon heat pipe built and tested by NASA, twice its 2.1 per radiating m2), 2.4 (same with a future fibre), 10 (upper end for current spacecraft radiators)"),
}
CHAINS = {
    # collector lasers straight to a relay in GEO, relay turns light into 5.8 GHz
    "direct_relay": ["dc_to_laser", "optical_path", "rx_fill", "laser_pv", "relay_derate", "dc_dc", "dc_to_rf", "antenna",
                     "rf_collection", "atmosphere_rf", "rectenna", "grid"],
    # collectors first beam to an aggregator station in the swarm, which sends the light on to the relay
    "aggregator_relay": ["dc_to_laser", "short_hop", "rx_fill", "laser_pv", "dc_to_laser", "optical_path", "rx_fill", "laser_pv", "relay_derate",
                         "dc_dc", "dc_to_rf", "antenna", "rf_collection", "atmosphere_rf", "rectenna", "grid"],
    # relay is a steering mirror, ground stations are laser PV
    "mirror_relay_optical_ground": ["dc_to_laser", "optical_path", "short_hop", "clear_sky", "atmosphere_opt", "rx_fill", "laser_pv", "grid"],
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


def _mode(*stages):
    return float(np.prod([STAGE[k][1] for k in stages]))


def relay(p_grid, stations=1, emitter=EMITTER, jitter=1e-9, t_rad=360.0, pv=None, rf=None, ground=None,
          kg_rx=AREAL_KG["rx"][1], kg_rad=AREAL_KG["rad"][1], kg_tx=AREAL_KG["tx"][1], joint=1.0, emit=0.88):
    """One GEO relay feeding `stations` stations of p_grid watts. Works on numbers or arrays.

    pv: light on the receiver to electricity; rf: that electricity to microwaves sent; ground: to the grid.
    The receiver sheds the heat of its cells from its own two faces; only what is too much for that needs a
    radiator. The electronics behind the transmitter always do. joint: structure and turning joint between the
    receiver, which looks at the swarm, and the transmitter, which looks at the Earth, times the receiver's mass.
    """
    pv = _mode("rx_fill", "laser_pv", "relay_derate") if pv is None else pv
    rf = _mode("dc_dc", "dc_to_rf", "antenna") if rf is None else rf
    ground = _mode("rf_collection", "atmosphere_rf", "rectenna", "grid") if ground is None else ground
    rf_out = stations * p_grid / ground
    dc = rf_out / rf
    light_in = dc / pv
    per_m2 = 2 * emit * SIGMA * t_rad**4
    rx_d = optical_spot(distances().max(), emitter, jitter)
    _, tx_d = microwave_pair(p_grid)
    rx_a, tx_a = np.pi / 4 * rx_d**2, stations * np.pi / 4 * tx_d**2
    rad_rf = (dc - rf_out) / per_m2
    extra = rad_rf + np.maximum(0.0, (light_in - dc) / per_m2 - rx_a)
    parts = dict(receiver=kg_rx * rx_a * joint, radiator=kg_rad * extra, transmitter=kg_tx * tx_a)
    return dict(light_in=light_in, waste=light_in - rf_out, rx_d=rx_d, radiator=(light_in - rf_out) / per_m2, extra_radiator=extra, tx_d=tx_d,
                mass=sum(parts.values()), parts=parts, flux=light_in / rx_a)


def relay_draws(stations, n=20_000, seed=1, p_grid=1e9):
    """relay() over the ranges of STAGE and AREAL_KG; masses drawn in log space. The joint is left out here."""
    rng = np.random.default_rng(seed)
    st = {k: tri(rng, k, n) for k in ("rx_fill", "laser_pv", "relay_derate", "dc_dc", "dc_to_rf", "antenna", "rf_collection", "atmosphere_rf", "rectenna", "grid")}
    kg = {k: np.exp(rng.triangular(*np.log(v[:3]), n)) for k, v in AREAL_KG.items()}
    r = relay(p_grid, stations, pv=st["rx_fill"] * st["laser_pv"] * st["relay_derate"], rf=st["dc_dc"] * st["dc_to_rf"] * st["antenna"],
              ground=st["rf_collection"] * st["atmosphere_rf"] * st["rectenna"] * st["grid"], kg_rx=kg["rx"], kg_rad=kg["rad"], kg_tx=kg["tx"])
    return r, {**st, **{"kg_" + k: v for k, v in kg.items()}}


def summary():
    out = {"gross_TW": GROSS_W / 1e12, "chains": {}}
    for c in CHAINS:
        e = chain_efficiency(c)
        p = np.percentile(e, [10, 50, 90])
        # what the film makes is less than GROSS_W, because it runs hot
        w = np.percentile(e * tri(np.random.default_rng(99), "film_heat", len(e)), [10, 50, 90]) * GROSS_W
        out["chains"][c] = dict(p10=p[0], p50=p[1], p90=p[2], delivered_TW_p10_p50_p90=[float(x / 1e12) for x in w], delivered_TW_p50=w[1] / 1e12,
                                units_for_1TW=1e12 / w[1] * UNITS, units_for_1TW_p10_p90=[1e12 / x * UNITS for x in (w[2], w[0])])
    d = distances()
    out["distance_AU"] = dict(min=d.min() / AU, mean=d.mean() / AU, max=d.max() / AU)
    out["spot_km"] = {f"{int(em)}m_{j:g}nrad": optical_spot(d.max(), em, j * 1e-9) / 1e3 for em in (10, 100, 120, 240) for j in (0, 1, 10)}
    out["microwave"] = {f"{g}GW": dict(zip(("rectenna_km", "transmitter_km"), (x / 1e3 for x in microwave_pair(g * 1e9)))) for g in (0.5, 1, 2, 5)}
    out["relay"] = {}
    for n in (1, 5, 10, 20, 30):
        r = relay(1e9, n)
        out["relay"][f"{n}GW"] = dict(mass_kt=r["mass"] / 1e6, fleet_Mt=r["mass"] * (1000 / n) / 1e9, receiver_km=r["rx_d"] / 1e3,
                                      transmitter_km=r["tx_d"] / 1e3, radiator_km2=r["radiator"] / 1e6, waste_GW=r["waste"] / 1e9, relays_for_1TW=-(-1000 // n),
                                      parts_kt={k: float(v) / 1e6 for k, v in r["parts"].items()})
        x, inputs = relay_draws(n)
        q = lambda v: [float(y) for y in np.percentile(v, [10, 50, 90])]
        rank = lambda v: np.argsort(np.argsort(v))
        d = {k: float(np.corrcoef(rank(v), rank(x["mass"]))[0, 1]) for k, v in inputs.items()}
        out["relay"][f"{n}GW"].update(mass_kt_p10_p50_p90=q(x["mass"] / 1e6), fleet_Mt_p10_p50_p90=q(x["mass"] * (1000 / n) / 1e9),
                                      drivers=dict(sorted(d.items(), key=lambda t: -abs(t[1]))[:5]))
    return out
