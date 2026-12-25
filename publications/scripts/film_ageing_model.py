"""How does the wear of thin solar film depend on distance from the Sun, and can a test measure it? (A-017; rq-1-1, rq-2-2, rq-1-9)

  dose(), protons()     what the film meets at a distance in a number of years
  life_ratio()          life at one distance against 0.70 AU, from separate ways of wearing out
  cost()                the A-037 comparison with that life
  error_of_test()         standard error of the test in publications/handover/film-ageing-test-protocol.md

Screening model. INPUT holds ranges with a source each; "assumed" means judgement.
"""
from __future__ import annotations
import numpy as np
import swarm_orbit_model as O

K_B = O.K_B
YEAR_H = 8766.0
RADII = (0.65, 0.70, 0.81, 1.0)
REF, FAR = 0.70, 0.81
UV_1AU = 120.0            # W/m2, 200-400 nm (Boeing/NASA 2001, NTRS 20010072172)
VUV_1AU = 0.10747         # W/m2, 40-200 nm (arXiv 1406.1607, table of cumulative irradiance)
WIND = 8e6 * 450e3        # solar wind protons per m2 s at 1 AU: 8 per cm3 at 450 km/s (ECSS-E-ST-10-04C)
# ESP model, solar active years, 1 AU: energy above (MeV), mean yearly fluence (per cm2), relative variance (ECSS-E-ST-10-04C, table B-7)
ESP = np.array([[1, 8.877e10, 0.940], [3, 3.297e10, 3.038], [5, 1.973e10, 5.250], [10, 9.089e9, 11.239], [20, 3.707e9, 24.351],
                [30, 2.034e9, 37.889], [50, 8.602e8, 63.674], [100, 2.109e8, 112.465]])
ACTIVE = 7 / 11           # share of years that are solar active
DENSITY = 1.42            # g/cm3, polyimide, assumed

INPUT = {
    "p": "62% of 223 cases obey reciprocity (p = 1); 97% of computed values lie in 0.5-1.0 (Martin et al. 2003, full text). Drawn as 1 with chance 0.62, else 0.5-1.0",
    "ea_light": (0.0, 0.25, 0.61, "eV, how heat speeds wear by light. 0.243 and 0.248 for CsPbI3 cells at 35-110 C (Orooji 2026 from Zhao 2022, full text); 0.27 and 0.50 (NIMS, full text); 0 = no help from heat, assumed low end; 0.61 seen in a search summary only"),
    "ea_dark": (0.25, 0.60, 1.10, "eV, wear by heat alone, such as diffusion of a contact metal; assumed, no source for our film"),
    "proton": (0.7, 2.0, 2.7, "fluence goes with distance to minus this power: 1.4-2.7 measured, 0.7-1.5 in an older model (ESA Solar Orbiter nugget, opened)"),
    "steady": (0.0, 0.3, 0.9, "share of the wear at 0.70 AU that ignores distance: failures, folding, dust. Assumed; no data"),
}


# --- environment ------------------------------------------------------------------------------------------------------

def dose(r, years):
    """Light and solar wind on a sheet that faces the Sun."""
    hours, s = years * YEAR_H / r**2, years * YEAR_H * 3600 / r**2
    return dict(suns=1 / r**2, sun_hours=hours, uv_GJ_m2=UV_1AU * s / 1e9, vuv_MJ_m2=VUV_1AU * s / 1e6, solar_wind_per_cm2=WIND * s / 1e4)


def fluence(years, z=0.0):
    """ESP fluence per cm2 above each energy of ESP at 1 AU. z: standard normal, 0 for the median, 1.2816 for 90%."""
    t = max(years * ACTIVE, 1e-9)
    s2 = np.log(1 + ESP[:, 2] / t)
    return np.exp(np.log(t * ESP[:, 1]) - s2 / 2 + z * np.sqrt(s2))


def range_mg(e):
    """Range of protons in polyimide, mg/cm2. 0.52 um at 0.04 MeV (Boeing/NASA 2001); 2.1 at 1 MeV and power 1.78 above: assumed, rounded handbook values."""
    low = 2.1 * np.asarray(e, float) ** (np.log(2.1 / (0.052 * DENSITY)) / np.log(25))
    return np.where(np.asarray(e) < 1, low, 2.1 * np.asarray(e, float) ** 1.78)


E_GRID = np.geomspace(1e-3, 300, 4000)
R_GRID = range_mg(E_GRID)
STOP = np.gradient(E_GRID, R_GRID)          # MeV cm2/mg


def spectrum(years, z=0.0, slope=0.9, lowest=0.05):
    """Energies (MeV) and protons per cm2 in each step. Below 1 MeV the fluence is carried on with `slope` (assumed)."""
    e = np.geomspace(lowest, 300, 500)
    f = fluence(years, z)
    above = np.exp(np.interp(np.log(e), np.log(ESP[:, 0]), np.log(f)))
    last = np.log(f[-1] / f[-2]) / np.log(ESP[-1, 0] / ESP[-2, 0])
    above = np.where(e > 100, f[-1] * (e / 100) ** last, above)
    above = np.where(e < 1, f[0] * e**-slope, above)
    return np.sqrt(e[1:] * e[:-1]), -np.diff(above)


def protons(r, years, depth_um, z=0.0, power=2.0, thick_um=None, slope=0.9):
    """Dose (Mrad) at a depth under the front, protons from all sides in front, and from behind if thick_um is given."""
    e, n = spectrum(years, z, slope)
    c = (np.arange(40) + 0.5) / 40          # cosine of the angle
    out = 0.0
    for d in [depth_um] + ([thick_um - depth_um] if thick_um else []):
        left = range_mg(e)[:, None] - d * 1e-4 * DENSITY * 1e3 / c
        s = np.where(left > R_GRID[0], np.interp(left, R_GRID, STOP), 0.0)
        out += 0.5 * (n[:, None] * s).mean(1).sum()        # MeV/mg
    return out * r**-power * 1.602e-5 / 1e6                # 1 MeV/mg = 1.602e-13 J / 1e-6 kg = 1.602e-5 rad


# --- wear -------------------------------------------------------------------------------------------------------------

def tri(rng, lo, mo, hi, n):
    return rng.triangular(lo, mo, hi, n)


def evidence(n=20_000, seed=17):
    """Draws of INPUT, and of how the wear that does depend on distance is split over light, heat and protons (evenly spread, assumed)."""
    rng = np.random.default_rng(seed)
    p = np.where(rng.random(n) < 0.62, 1.0, rng.uniform(0.5, 1.0, n))
    split = rng.dirichlet([1, 1, 1], n).T
    return dict(p=p, split=split, **{k: tri(rng, *INPUT[k][:3], n) for k in ("ea_light", "ea_dark", "proton", "steady")})


def rates(v, t0, t, r):
    """Speed of each way of wearing out at r against 0.70 AU."""
    near, heat = REF / r, 1 / (K_B * t0) - 1 / (K_B * t)
    return dict(light=near ** (2 * v["p"]) * np.exp(v["ea_light"] * heat), light_only=near ** (2 * v["p"]), heat=np.exp(v["ea_dark"] * heat), protons=near ** v["proton"])


def life_ratio(v, t0, t, r, steady=None, split=None):
    """Life at r against life at 0.70 AU. steady: share of wear at 0.70 AU that ignores distance."""
    k = rates(v, t0, t, r)
    s = v["steady"] if steady is None else steady
    a, b, c = v["split"] if split is None else split
    return 1 / (s + (1 - s) * (a * k["light"] + b * k["heat"] + c * k["protons"]))


def heal_days(t, ea=1.1, t_ref=400.0, hours=0.5):
    """Days in which CIGS heals as much as in `hours` at 400 K. 1.1 eV and 400 K: Jasenek et al. 2001 (abstract); the half hour is assumed."""
    return hours / 24 * np.exp(ea / K_B * (1 / t - 1 / t_ref))


# --- cost -------------------------------------------------------------------------------------------------------------

def cost(p, r, ratio, **kw):
    """Cost per MWh and collectors built a year at r against 0.70 AU, if film there lasts `ratio` times as long."""
    a, b = O.compare(p, REF, life=1.0, **kw), O.compare(p, r, life=ratio, **kw)
    return b["usd_per_mwh"] / a["usd_per_mwh"], b["built_a_year"] / a["built_a_year"]


def cost_fading(p, r, ratio, left=0.8, ages=np.geomspace(1, 120, 60)):
    """Second method: output fades evenly to `left` at the end of life, and the unit is replaced at the age that is cheapest for each orbit.
    Before, output was steady and the unit was replaced at its rated life. Returns the cost ratio and both ages."""
    best = []
    for q, l in ((REF, 1.0), (r, ratio)):
        k = -np.log(left) / (p["film_life"] * l)
        c = []
        for y in ages:
            i = np.log(1.05)
            mean = (1 - np.exp(-(k + i) * y)) / (k + i) / ((1 - np.exp(-i * y)) / i)     # output over the age, discounted at 5%
            c.append(O.compare(p, q, life=y / p["film_life"])["usd_per_mwh"] / mean)
        c = np.array(c)
        best.append((c.min(0), ages[c.argmin(0)]))
    return best[1][0] / best[0][0], best[0][1], best[1][1]


def cost_of_lives(p, wear_life, ratio, other_life, r=FAR, **kw):
    """Cost per MWh at r against 0.70 AU, with real years: film wears out in wear_life years at 0.70 AU and ratio times that at r, and
    something that ignores distance ends the unit after other_life years on average."""
    y = [1 / (1 / l + 1 / other_life) for l in (wear_life, wear_life * ratio)]
    a, b = (O.compare(p, q, life=l / p["film_life"], **kw)["usd_per_mwh"] for q, l in zip((REF, r), y))
    return b / a


def tie_power(p, r=FAR, base=REF):
    """Life goes with distance to this power: value at which r and base cost the same at the median."""
    c = lambda a: float(np.median(O.compare(p, r, life=(r / REF) ** a)["usd_per_mwh"] / O.compare(p, base, life=(base / REF) ** a)["usd_per_mwh"])) - 1
    lo, hi = -2.0, 4.0
    for _ in range(20):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if c(mid) > 0 else (lo, mid)
    return (lo + hi) / 2


# Tests that were run: Sun hours of ultraviolet and power lost (%)
TESTED = {"CIGS, bare": (2000, 30.0), "CIGS under clear polyimide": (1578, 13.5), "CIGS under clear polyimide with cerium oxide": (1578, 8.4),
          "III-V film (IMM), bare": (2000, 1.5), "III-V film (IMM) under clear polyimide": (2000, 19.2)}      # NASA LISA-T, NTRS 20170005334, full text


def tested_years(hours, lost, r, power=1.0):
    """Years to 20% loss at r if the loss grows evenly (power 1) or with the square root of the dose (0.5). Room for heat is not included."""
    return hours * (20 / lost) ** (1 / power) * r**2 / YEAR_H


# --- the test ---------------------------------------------------------------------------------------------------------

def contrast(t0=375.0, t1=345.0):
    """ln(wear at 0.70 / wear at 0.81) = c . (1, p, Ea)."""
    return np.array([0.0, 2 * np.log(FAR / REF), (1 / t1 - 1 / t0) / K_B])


def error_of_test(temps=(345, 375, 395), suns=(1.5, 2.4, 5.0), n=8, hours=YEAR_H, runs=2, mesh=True, spread=0.15, run_error=0.10, level_error=0.03,
                  life_years=20.0, reading=0.5):
    """Standard error of that logarithm, from the design matrix of ln(rate) = a + p ln(Suns) - Ea/kT.

    mesh: every run holds all light levels, made from one beam with wire meshes, so an error in the beam moves them together. Without it every
    level is a run of its own. n: samples of one kind at each combination in each run. spread: sample to sample, in ln(rate); run_error: light
    dose of a run; level_error: transmission of a mesh; reading: repeatability of one power measurement (% of start). life_years: time to 20%
    loss at 0.70 AU and 375 K, which sets how large the loss is by the end (even loss, assumed)."""
    rows, var, run, lev = [], [], [], []
    for k in range(runs):
        for j, s in enumerate(suns):
            for t in temps:
                rows.append([1, np.log(s), -1 / (K_B * t)]); run.append(k if mesh else (k, j)); lev.append((k, j))
                var.append((spread**2 + (reading / loss(s, t, hours, life_years)) ** 2) / n)
    same = lambda q: np.array([[a == b for b in q] for a in q], float)
    x = np.array(rows)
    v = np.diag(var) + run_error**2 * same(run) + (level_error**2 * same(lev) if mesh else 0)
    cov = np.linalg.inv(x.T @ np.linalg.solve(v, x))
    c = contrast()
    return float(np.sqrt(c @ cov @ c)), cov


def loss(suns, t, hours, life_years=20.0, ea=0.25):
    """Loss of power (%) at the end of a run, for film that loses 20% in life_years at 0.70 AU and 375 K."""
    return 20 * suns * hours / (life_years * YEAR_H / REF**2) * np.exp(ea / K_B * (1 / 375 - 1 / t))


def error_of_pair(n=36, hours=YEAR_H, spread=0.15, level_error=0.03, life_years=20.0, reading=0.5):
    """The two orbits copied side by side: 2.04 Suns at 375 K and 1.52 Suns at 345 K, no fit and no speeding up."""
    v = [spread**2 + (reading / loss(s, t, hours, life_years)) ** 2 for s, t in ((1 / REF**2, 375), (1 / FAR**2, 345))]
    return float(np.sqrt(sum(v) / n + 2 * level_error**2))


def simulate_test(p=0.9, ea=0.10, reps=400, seed=4, temps=(345, 375, 395), suns=(1.5, 2.4, 5.0), n=8, runs=2, spread=0.4, run_error=0.10,
                  level_error=0.03, hours=YEAR_H, life_years=20.0, reading=0.5):
    """Check of error_of_test: draw whole tests as losses in %, with an error in every reading, and fit the loss itself (not its logarithm,
    which fails when a reading is below zero). Returns mean and spread of ln(life at 0.81 / life at 0.70), and its true value."""
    rng = np.random.default_rng(seed)
    g = [(k, j, s, t) for k in range(runs) for j, s in enumerate(suns) for t in temps for _ in range(n)]
    k, lev = np.array([a[0] for a in g]), np.array([a[0] * len(suns) + a[1] for a in g])
    x = np.array([[1, np.log(s) - np.log(1 / REF**2), 1 / K_B * (1 / 375 - 1 / t)] for _, _, s, t in g])
    start = 20 * hours / REF**2 / (life_years * YEAR_H / REF**2)      # loss at 0.70 AU and 375 K by the end of the run
    true, got = np.array([np.log(start), p, ea]), []
    for _ in range(reps):
        wob = rng.normal(size=runs)[k] * run_error + rng.normal(size=runs * len(suns))[lev] * level_error + rng.normal(size=len(g)) * spread - spread**2 / 2
        y = np.exp(x @ true + wob) + rng.normal(size=len(g)) * reading
        b = np.array([np.log(start), 0.9, 0.2])
        for _ in range(12):
            m = np.exp(x @ b)
            w = 1 / np.sqrt((spread * m) ** 2 + reading**2)
            b = b + np.clip(np.linalg.lstsq((x * m[:, None]) * w[:, None], (y - m) * w, rcond=None)[0], -0.5, 0.5)
        got.append(contrast()[1:] @ b[1:])
    return float(np.mean(got)), float(np.std(got, ddof=1)), float(contrast()[1:] @ true[1:])


def power(se, ratio, tie=1.11, z=1.645):
    """Chance that the test shows life at 0.81 AU is more than `tie` times that at 0.70 (one-sided 5%), if it is `ratio` times."""
    from math import erf
    return 0.5 * (1 + erf(((np.log(ratio) - np.log(tie)) / se - z) / 2**0.5))
