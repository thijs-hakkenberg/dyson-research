"""Three ways to power the Earth, on equal terms (rq-2-37): a swarm at 0.7 AU with laser relays, solar arrays in
geostationary orbit (GEO), and ground solar with storage.

Equal terms means: the same film (efficiency, mass and price per m2), the same transmitter, the same path from
electricity in GEO to the grid, the same way of counting heat, the same draw of every shared input. The routes
differ only where they really differ: sunlight, cell temperature, pointing, the laser step and the relay.

Screening model. Each input is a triangular range (low, mode, high). INPUT holds the ranges and says where each
comes from; "assumed" means judgement with no source. Results that hinge on an assumed input are a reason to
measure it, not a finding.
"""
from __future__ import annotations
import numpy as np
from power_link_model import AU, SIGMA, STAGE, EMITTER, UNIT_AREA, UNIT_AU, microwave_pair, optical_spot, distances
import membrane_emitter_model as M

S0 = 1361.0
T_REF = 298.0

INPUT = {
    # film
    "cell_eff": (0.25, 0.35, 0.42, "bom-2-1 consensus 25-42%, reference 35%; at 298 K"),
    "absorb": (0.80, 0.90, 0.95, "assumed: share of sunlight the sheet takes up"),
    "emit": (0.80, 0.88, 0.92, "assumed: heat emission, both faces"),
    "cell_beta": (0.0015, 0.0025, 0.0040, "relative loss per K; ~0.002 for GaAs/Ge under AM0, 0.003-0.005 for silicon (NASA NTRS 19950014125)"),
    "film_kg": (0.085, 0.20, 0.50, "kg/m2; rq-2-33 range for the consensus collectors, mode assumed"),
    "film_usd": (47.0, 75.0, 128.0, "$/m2; bom-2-1 + 2-2 + 2-3 (235 / 375 / 640 G$) over 100,000 units of 50,000 m2"),
    # fixed or tracking in GEO
    "rear": (0.70, 0.88, 0.95, "assumed: output of the rear face against the front, for a fixed two-sided array"),
    "track_kg": (1.05, 1.20, 1.60, "assumed: extra structure and turning joints of an array that follows the Sun, times film mass and price"),
    # laser step
    "dc_to_laser": (*STAGE["dc_to_laser"], "power_link_model"),
    "optical_path": (*STAGE["optical_path"], "membrane_emitter_model, 120 m emitter and 6.5 km receiver"),
    "laser_pv": (*STAGE["laser_pv"], "power_link_model; measured near 298 K"),
    "laser_beta": (0.0020, 0.0030, 0.0040, "relative loss per K; -0.197 points/K measured on a GaAs converter (Optics Express 2022, 10.1364/OE.470740)"),
    "relay_sun": (0.0, 0.5, 1.0, "assumed: how much of the sunlight on its area the relay receiver has to absorb"),
    "emitter_kg": (0.8, 1.5, 4.0, "kg/m2, assumed (rq-2-36 uses 1.5)"),
    # electricity in GEO to the grid: identical for every space route
    "dc_dc": (0.85, 0.90, 0.96, "NASA OTPS 2024: 90%. Missing from power_link_model"),
    "dc_to_rf": (0.65, 0.72, 0.85, "NASA OTPS 2024: 70%; power_link_model mode 75%"),
    "antenna": (0.85, 0.90, 0.97, "NASA OTPS 2024: 90%. Missing from power_link_model"),
    "rf_collection": (0.85, 0.93, 0.96, "NASA OTPS 2024: 95%; power_link_model mode 90%"),
    "atmosphere_rf": (*STAGE["atmosphere_rf"], "NASA OTPS 2024: 98%"),
    "rectenna": (0.75, 0.80, 0.88, "NASA OTPS 2024: 78%"),
    "grid": (0.88, 0.93, 0.98, "NASA OTPS 2024: 90% DC-DC on the ground"),
    # mass and price in GEO
    "rx_kg": (0.4, 1.0, 3.0, "kg/m2 of light receiver, assumed (rq-2-33 uses 1)"),
    "tx_kg": (3.0, 6.0, 12.0, "kg/m2 of transmitter, assumed (rq-2-33 uses 6)"),
    "rad_kg": (2.0, 3.0, 6.0, "kg/m2 of radiator, assumed (rq-2-33 uses 3)"),
    "space_usd_kg": (100.0, 340.0, 1000.0, "$/kg in orbit for relays, transmitters and emitters; bom-2-4, only if mostly made in space"),
    "rectenna_usd_w": (2.0, 3.2, 5.0, "$/W delivered; bom-2-5 (rq-2-20 conclusion)"),
    # ground solar with storage, $ per watt delivered round the clock
    "ground_best_usd_w": (4.5, 6.1, 7.5, "5.2 GW PV + 19 GWh for 1 GW round the clock, $6.1G at financial close (Masdar/EWEC, Abu Dhabi); spread assumed"),
    "ground_far_factor": (1.3, 1.8, 3.0, "assumed: extra panels, storage or long lines away from the best deserts"),
    # upkeep
    "film_life": (10.0, 20.0, 25.0, "yr, consensus"),
    "plant_life": (15.0, 25.0, 40.0, "yr, relays, transmitters and rectennas, assumed"),
    "ground_life": (18.0, 23.0, 30.0, "yr, panels and batteries together, assumed"),
    "om_space": (0.01, 0.02, 0.04, "share of capital per year, assumed"),
    "om_ground": (0.010, 0.015, 0.025, "share of capital per year, assumed"),
}
LOG = {"film_kg", "emitter_kg", "rx_kg", "tx_kg", "rad_kg", "space_usd_kg"}     # wide ranges, drawn in log space
DOWN = ("dc_dc", "dc_to_rf", "antenna", "rf_collection", "atmosphere_rf", "rectenna", "grid")
ROUTES = ("swarm", "geo_fixed", "geo_tracking")
GEO_SUNLIT = 0.991          # 80 h a year in the Earth's shadow
RELAY_GW = 10.0             # delivered per station


def draw(n=20_000, seed=1, **fixed):
    rng = np.random.default_rng(seed)
    p = {}
    for k, (lo, mo, hi, _) in INPUT.items():
        u = rng.random(n)                                  # one stream per input, so fixing one leaves the others alone
        a, b, c = np.log([lo, mo, hi]) if k in LOG else (lo, mo, hi)
        f = (b - a) / (c - a)
        x = np.where(u < f, a + np.sqrt(u * (c - a) * (b - a)), c - np.sqrt((1 - u) * (c - a) * (c - b)))
        p[k] = np.exp(x) if k in LOG else x
    for k, v in fixed.items():
        if k not in INPUT:
            raise KeyError(k)
        p[k] = np.full(n, float(v))
    return p


def cell(flux, eff, beta, absorb, emit, extra_heat=0.0):
    """Temperature (K) and efficiency of a two-faced sheet in `flux` W/m2; the two depend on each other."""
    t = np.full(np.broadcast(flux, eff).shape, 330.0)
    for _ in range(60):
        e = eff * np.clip(1 - beta * (t - T_REF), 1e-3, 1.15)
        t = 0.5 * t + 0.5 * (np.maximum(absorb * flux + extra_heat - e * flux, 1.0) / (2 * emit * SIGMA)) ** 0.25
    return t, eff * np.clip(1 - beta * (t - T_REF), 1e-3, 1.15)


def fixed_share(rear, n=720):
    """Yearly mean of |cos| on an array that always faces the Earth, against one that follows the Sun."""
    tilt = 23.44 * np.sin((np.arange(n) + 0.5) / n * 2 * np.pi)
    season = np.cos(np.radians(tilt)).mean()
    return season * (1 + rear) / np.pi


def film_output(route, p, r=UNIT_AU, heat=True):
    """Electricity per m2 of film (W), after heat, before anything is sent."""
    beta = p["cell_beta"] if heat else 0.0
    if route == "swarm":
        t, e = cell(S0 / r**2, p["cell_eff"], beta, p["absorb"], p["emit"])
        return S0 / r**2 * e, t
    t, e = cell(S0, p["cell_eff"], beta, p["absorb"], p["emit"])
    k = GEO_SUNLIT * (fixed_share(p["rear"]) if route == "geo_fixed" else 1.0)
    return S0 * e * k, t


def downlink(p, stages=DOWN):
    return np.prod([p[s] for s in stages], axis=0)


def laser_step(p, r=UNIT_AU, heat=True, power_gw=RELAY_GW):
    """Electricity at the collector to electricity at the relay."""
    if not heat:
        return p["dc_to_laser"] * p["optical_path"] * p["laser_pv"], np.full_like(p["laser_pv"], T_REF)
    rx = np.pi / 4 * receiver(r) ** 2
    light = power_gw * 1e9 / downlink(p) / p["laser_pv"] / rx
    warm = p["relay_sun"] * p["absorb"] * S0 * 0.5         # the receiver follows the swarm, near the Sun's direction or away from it
    t, e = cell(light, p["laser_pv"], p["laser_beta"], 1.0, p["emit"], extra_heat=warm)
    return p["dc_to_laser"] * p["optical_path"] * e, t


def receiver(r=UNIT_AU):
    return optical_spot(distances(r=r).max(), EMITTER, 1e-9)


def route(name, p, r=UNIT_AU, heat=True, power_gw=RELAY_GW, film_premium=1.0):
    """Delivered watts per m2 of film, kg and $ per delivered watt."""
    out, t = film_output(name, p, r, heat)
    down = downlink(p)
    step, t_relay = laser_step(p, r, heat, power_gw) if name == "swarm" else (1.0, None)
    w = out * step * down                                  # W on the grid per m2 of film
    pw = power_gw * 1e9
    # transmitter and the radiators for its losses: the same for all
    tx = power_gw * np.pi / 4 * microwave_pair(1e9)[1] ** 2 * p["tx_kg"]
    rf_waste = pw / down * (1 - p["dc_dc"] * p["dc_to_rf"] * p["antenna"])
    rad = rf_waste / (2 * p["emit"] * SIGMA * 360.0**4) * p["rad_kg"]
    hub = (tx + rad) / pw
    film_kg, film_usd = p["film_kg"] / w, p["film_usd"] / w
    if name == "geo_tracking":
        film_kg, film_usd = film_kg * p["track_kg"], film_usd * p["track_kg"]
    if name != "swarm":
        film_usd = film_usd * film_premium
    extra = 0.0
    if name == "swarm":
        # the emitter grows with sunlight, so that its heat per m2 stays what it is at 0.7 AU
        emitter = p["emitter_kg"] * np.pi / 4 * EMITTER**2 / UNIT_AREA * out / film_output(name, p, UNIT_AU, heat)[0]
        extra = emitter / w + p["rx_kg"] * np.pi / 4 * receiver(r) ** 2 / pw
    kg = film_kg + hub + extra
    plant_usd = (hub + extra) * p["space_usd_kg"] + p["rectenna_usd_w"]
    usd = film_usd + plant_usd
    crf = lambda life, i=0.05: i / (1 - (1 + i) ** -life)
    mwh = (film_usd * (crf(p["film_life"]) + p["om_space"]) + plant_usd * (crf(p["plant_life"]) + p["om_space"])) / 8.766e-3
    return dict(w_per_m2=w, kg_per_w=kg, usd_per_w=usd, usd_per_mwh=mwh, film_K=t, relay_K=t_relay, step=step, link=step * down)


def ground(p, far=False):
    usd = p["ground_best_usd_w"] * (p["ground_far_factor"] if far else 1.0)
    i = 0.05
    return dict(usd_per_w=usd, usd_per_mwh=usd * (i / (1 - (1 + i) ** -p["ground_life"]) + p["om_ground"]) / 8.766e-3)


def break_even(p, rival="geo_tracking", r=UNIT_AU, heat=True):
    """Laser-step efficiency at which a m2 of film delivers as much from the swarm as from GEO."""
    return film_output(rival, p, r, heat)[0] / film_output("swarm", p, r, heat)[0]


# ---------- checks on the emitter branch ----------
def shadowed(gap, r_film=np.sqrt(UNIT_AREA / np.pi), r=UNIT_AU, m=24, n=720):
    """Share of the orbit's light lost because the film stands between its own emitter sheet and the Earth.

    gap: distance (m) from film to emitter centre on the anti-Sun side. The emitter disc faces the Earth.
    """
    al = M.orbit(n, r)["alpha"]
    q = (np.arange(m) + 0.5) / m * 2 * np.pi; s = np.sqrt((np.arange(m) + 0.5) / m) * EMITTER / 2
    a, b = (s[:, None] * np.cos(q)).ravel(), (s[:, None] * np.sin(q)).ravel()
    lost = np.empty(n)
    for i, x in enumerate(al):
        ux, uy = np.cos(x), np.sin(x)                      # x away from the Sun, film in the plane x = 0
        px, py, pz = gap - a * uy, a * ux, b
        with np.errstate(divide="ignore", invalid="ignore"):
            d = -px / ux
        hit = (d > 0) & ((py + d * uy) ** 2 + pz**2 < r_film**2)
        lost[i] = hit.mean()
    return float(lost.mean())


def tile_steering(n=20_000, seed=1):
    """Slope (rad) of the sheet under each tile, against the width of one tile's own beam."""
    p = M.draw(n, seed)
    slope_rip = 2 * np.pi / p["ripple_len"] * p["ripple"]
    sag = M.SRP0 / UNIT_AU**2 / (2 * p["tension"]) / p["sag_cut"] * (EMITTER / 2)      # at the rim
    slope = np.hypot(slope_rip, sag / np.sqrt(2))
    lobe = M.LAM / p["tile"]
    # light a tile without steering still sends the right way: sinc^2 over Gaussian slopes in two directions
    g = np.random.default_rng(seed + 1).standard_normal((2, n)) * slope / lobe
    return slope, lobe, float((np.sinc(g[0]) ** 2 * np.sinc(g[1]) ** 2).mean())


# ---------- results ----------
def q(x):
    return [float(v) for v in np.percentile(x, [10, 50, 90])]


def summary(n=20_000, seed=1):
    p = draw(n, seed)
    R = {k: route(k, p) for k in ROUTES}
    cool = {k: route(k, p, heat=False) for k in ROUTES}
    best, far = ground(p), ground(p, True)
    keys = ("w_per_m2", "kg_per_w", "usd_per_w", "usd_per_mwh")
    out = {"routes": {k: {m: q(R[k][m]) for m in keys} for k in ROUTES}}
    out["routes"]["ground_best"] = {m: q(best[m]) for m in best}
    out["routes"]["ground_far"] = {m: q(far[m]) for m in far}
    out["per_m2_before_heat"] = {k: q(cool[k]["w_per_m2"]) for k in ROUTES}
    out["temperature_K"] = dict(film_swarm=q(R["swarm"]["film_K"]), film_geo=q(R["geo_tracking"]["film_K"]), relay_cells=q(R["swarm"]["relay_K"]))
    out["heat_factor_film"] = q(film_output("swarm", p)[0] / film_output("swarm", p, heat=False)[0])
    out["swarm_link"] = dict(laser_step=q(R["swarm"]["step"]), down=q(downlink(p)), whole=q(R["swarm"]["link"]),
                             without_two_stages=q(R["swarm"]["link"] / p["dc_dc"] / p["antenna"]),
                             nasa_values_on_old_link=0.101 * (0.9 * 0.7 * 0.9 * 0.98 * 0.95 * 0.78 * 0.9) / (0.75 * 0.9 * 0.98 * 0.82 * 0.96))
    out["delivered_TW_100000_units"] = q(R["swarm"]["w_per_m2"] * UNIT_AREA * 1e5 / 1e12)
    ref = draw(n, seed, cell_eff=0.35)
    out["delivered_TW_100000_units_35pct_cells"] = q(route("swarm", ref)["w_per_m2"] * UNIT_AREA * 1e5 / 1e12)
    out["units_for_1TW_35pct_cells"] = q(1e12 / (route("swarm", ref)["w_per_m2"] * UNIT_AREA))
    out["break_even_laser_step"] = {f"{k}_{'after' if h else 'before'}_heat": q(break_even(p, k, heat=h)) for k in ("geo_tracking", "geo_fixed") for h in (False, True)}
    top = np.prod([INPUT[k][2] for k in ("dc_to_laser", "optical_path", "laser_pv")])
    out["laser_step_all_stages_at_best"] = float(top)
    out["ratio_swarm_to"] = {k: {m: q(R["swarm"][m] / R[k][m]) for m in keys} for k in ("geo_fixed", "geo_tracking")}
    chance = lambda a, b: float((a < b).mean())
    out["chance_cheaper_per_w"] = {
        "swarm_vs_geo_tracking": chance(R["swarm"]["usd_per_w"], R["geo_tracking"]["usd_per_w"]),
        "swarm_vs_geo_fixed": chance(R["swarm"]["usd_per_w"], R["geo_fixed"]["usd_per_w"]),
        "swarm_vs_ground_best": chance(R["swarm"]["usd_per_w"], best["usd_per_w"]),
        "swarm_vs_ground_far": chance(R["swarm"]["usd_per_w"], far["usd_per_w"]),
        "geo_tracking_vs_ground_best": chance(R["geo_tracking"]["usd_per_w"], best["usd_per_w"]),
        "geo_tracking_vs_ground_far": chance(R["geo_tracking"]["usd_per_w"], far["usd_per_w"])}
    out["use_on_site_0p7_vs_1AU"] = q(film_output("swarm", p)[0] / film_output("swarm", p, r=1.0)[0])

    # what would change it
    out["by_orbit"] = {f"{r:g}AU": dict(film_K=q(film_output("swarm", p, r)[1])[1], laser_step_needed=q(break_even(p, r=r)),
                                        ratio_w_per_m2=q(route("swarm", p, r)["w_per_m2"] / R["geo_tracking"]["w_per_m2"]),
                                        ratio_usd_per_w=q(route("swarm", p, r)["usd_per_w"] / R["geo_tracking"]["usd_per_w"]),
                                        chance_more_per_m2=float((route("swarm", p, r)["w_per_m2"] > R["geo_tracking"]["w_per_m2"]).mean())) for r in (0.2, 0.3, 0.4, 0.5, 0.6, 0.7, 0.8)}
    hot = draw(n, seed, cell_beta=0.0005, laser_beta=0.0005)
    out["by_orbit_heat_proof_cells"] = {f"{r:g}AU": dict(laser_step_needed=q(break_even(hot, r=r)),
                                                         ratio_w_per_m2=q(route("swarm", hot, r)["w_per_m2"] / route("geo_tracking", hot)["w_per_m2"]),
                                                         ratio_usd_per_w=q(route("swarm", hot, r)["usd_per_w"] / route("geo_tracking", hot)["usd_per_w"]),
                                                         chance_cheaper_than_geo=chance(route("swarm", hot, r)["usd_per_w"], route("geo_tracking", hot)["usd_per_w"])) for r in (0.2, 0.3, 0.5, 0.7)}
    # a better laser step, stage by stage, at 0.7 AU
    lift = {"today": {}, "lasers 70%": dict(dc_to_laser=0.70), "lasers 70%, relay cells 70%": dict(dc_to_laser=0.70, laser_pv=0.70),
            "lasers 80%, optics 85%, relay cells 80%": dict(dc_to_laser=0.80, optical_path=0.85, laser_pv=0.80)}
    out["by_laser_step"] = {}
    for k, f in lift.items():
        z = draw(n, seed, **f); a, b = route("swarm", z), route("geo_tracking", z)
        out["by_laser_step"][k] = dict(step=q(a["step"]), ratio_w_per_m2=q(a["w_per_m2"] / b["w_per_m2"]), usd_per_w=q(a["usd_per_w"]),
                                       chance_cheaper_than_geo=chance(a["usd_per_w"], b["usd_per_w"]), chance_cheaper_than_ground_best=chance(a["usd_per_w"], best["usd_per_w"]))
    # film in GEO priced higher than film in the swarm: how much higher before the swarm wins?
    a, g = R["swarm"], R["geo_tracking"]
    g_film = p["film_usd"] * p["track_kg"] / g["w_per_m2"]
    out["geo_film_price_premium_to_tie"] = q(1 + (a["usd_per_w"] - g["usd_per_w"]) / g_film)
    # the project's prices in space assume that most of it is made there; what if they are too low?
    out["by_space_price"] = {}
    for f in (0.3, 1, 3, 10):
        z = dict(p, film_usd=p["film_usd"] * f, space_usd_kg=p["space_usd_kg"] * f)
        a, b = route("swarm", z), route("geo_tracking", z)
        out["by_space_price"][f"x{f:g}"] = dict(swarm_usd_per_w=q(a["usd_per_w"]), geo_tracking_usd_per_w=q(b["usd_per_w"]), geo_tracking_usd_per_mwh=q(b["usd_per_mwh"]),
                                                swarm_beats_geo=chance(a["usd_per_w"], b["usd_per_w"]), geo_beats_ground_best=chance(b["usd_per_w"], best["usd_per_w"]),
                                                geo_beats_ground_far=chance(b["usd_per_w"], far["usd_per_w"]), swarm_beats_ground_far=chance(a["usd_per_w"], far["usd_per_w"]))
    # size of the station
    out["by_station_GW"] = {f"{s}GW": dict(ratio_kg=q(route("swarm", p, power_gw=s)["kg_per_w"] / route("geo_tracking", p, power_gw=s)["kg_per_w"]),
                                           array_km2=q(s * 1e9 / g["w_per_m2"] / 1e6), receiver_km2=float(np.pi / 4 * receiver() ** 2 / 1e6)) for s in (1, 10, 30)}
    ring = 2 * np.pi * 4.2164e7
    out["geo_ring_TW"] = {f"slot_{int(km)}km": {"10GW": ring / (km * 1e3) * 10 / 1e3, "30GW": ring / (km * 1e3) * 30 / 1e3} for km in (37, 74, 147)}
    slope, lobe, kept = tile_steering(n, seed)
    out["emitter_checks"] = dict(shadowed_share={f"{g}m_behind": shadowed(float(g)) for g in (61, 87, 126, 250, 500, 1000)},
                                 tile_slope_mrad=[1e3 * v for v in q(slope)], tile_beam_mrad=[1e3 * v for v in q(lobe)], light_kept_without_tile_steering=kept)
    out["drivers_of_swarm_usd_per_w"] = drivers(p, R["swarm"]["usd_per_w"])
    out["drivers_of_swarm_to_geo_w_per_m2"] = drivers(p, R["swarm"]["w_per_m2"] / R["geo_tracking"]["w_per_m2"])
    out["inputs"] = {k: dict(low=v[0], mode=v[1], high=v[2], source=v[3], assumed="assumed" in v[3]) for k, v in INPUT.items()}
    return out


def drivers(p, y, top=6):
    rank = lambda x: np.argsort(np.argsort(x))
    c = {k: float(np.corrcoef(rank(x), rank(y))[0, 1]) for k, x in p.items()}
    return dict(sorted(c.items(), key=lambda t: -abs(t[1]))[:top])
