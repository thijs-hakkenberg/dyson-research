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


# --- the test ---------------------------------------------------------------------------------------------------------

def contrast(t0=375.0, t1=345.0):
    """ln(wear at 0.70 / wear at 0.81) = c . (1, p, Ea)."""
    return np.array([0.0, 2 * np.log(FAR / REF), (1 / t1 - 1 / t0) / K_B])


def error_of_test(temps, suns, n, hours, spread=0.15, run_error=0.10, repeats=1, life_years=20.0, reading=0.5):
    """Standard error of that logarithm. One chamber run holds one light level and all temperatures; n samples of one kind at each temperature.

    spread: sample to sample, in ln(rate); run_error: light dose of a whole run; reading: repeatability of one power measurement (% of start).
    life_years: time to 20% loss at 0.70 AU and 375 K, which sets how large the loss is by the end (even loss, assumed)."""
    rows, var, run = [], [], []
    for j, (s, h) in enumerate([(s, h) for s in suns for h in [hours] * repeats]):
        for t in temps:
            loss = 20 * (s * h) / (life_years * YEAR_H / REF**2) * np.exp(0.25 / K_B * (1 / 375 - 1 / t))
            rows.append([1, np.log(s), -1 / (K_B * t)]); run.append(j)
            var.append((spread**2 + (reading / loss) ** 2) / n)
    x, run = np.array(rows), np.array(run)
    v = np.diag(var) + run_error**2 * (run[:, None] == run[None, :])
    cov = np.linalg.inv(x.T @ np.linalg.solve(v, x))
    c = contrast()
    return float(np.sqrt(c @ cov @ c)), cov


def power(se, ratio, tie=1.11, z=1.645):
    """Chance that the test shows life at 0.81 AU is more than `tie` times that at 0.70 (one-sided 5%), if it is `ratio` times."""
    from math import erf
    return 0.5 * (1 + erf(((np.log(ratio) - np.log(tie)) / se - z) / 2**0.5))
