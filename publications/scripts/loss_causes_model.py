"""What ends the life of a collector, and does it depend on distance from the Sun? (A-049; rq-2-2, rq-1-19, CI-91)

  FLEETS, record_rates()  losses counted in satellite fleets, with ranges
  rates()                 yearly rate of random loss at a distance, split by how it depends on distance
  fate()                  competing risks of one collector: early failure, random loss, film wear
  orbit()                 the A-037 cost comparison with a random life in place of a fixed one
  allowed_rate()          failure rate at which film still ends most lives; duplex() what that asks of electronics

Screening model. INPUT holds ranges with a source each; "assumed" means judgement.
"""
from __future__ import annotations
from math import gamma, log
import numpy as np
import film_ageing_model as F
import swarm_debris_model as D
import swarm_orbit_model as O

REF, FAR = 0.70, 0.81
DELTA = log(1.05)                        # yearly interest of swarm_orbit_model.compare, continuous
T_BOX = 313.0                            # K, electronics near the Earth, assumed

# Counted in J. McDowell's tables (planet4589.org/space/con/{star,ow,iri,kp}/stats.html, data of 2026-12-25, CC-BY, opened).
# name: satellites, satellite-years since launch, lost before service, dead without control afterwards, deliberately lowered. "Lowered" mixes
# retirement with faults, so it is an upper bound. Launches with 8 or more early losses are left out of the first four rows (a storm, two
# launch faults), so are launch failures. Satellite-years count from mid-year of launch and run on after a satellite is lowered (rate a bit low).
FLEETS = {
    "Starlink 2019-2020": (953, 6295, 22, 105, 816),
    "Starlink 2021-2022": (2602, 12586, 33, 39, 1279),
    "Starlink 2023": (1984, 6904, 27, 18, 227),
    "Starlink 2024-2025": (5131, 9556, 25, 9, 158),
    "OneWeb 2020-2024": (650, 3232, 1, 2, 4),
    "Iridium Next": (80, 688, 0, 0, 0),
    "Iridium, first generation": (97, 1900, 2, 31, 64),      # about 20 years of service each until 2017-2019, assumed
    "Amazon Leo (Kuiper)": (458, 400, 2, 0, 4),
}
# Weibull fits to losses of whole satellites: shape, scale in years. All as given in Langer's thesis (TU Munich, full text), first-hand papers not opened
WEIBULL = {
    "1,584 satellites, 1990-2008 (Castet and Saleh)": (0.4521, 2607.0),
    "large, over 2,500 kg (Dubos et al.)": (0.6794, 291.4),
    "722 spacecraft (Fox et al.)": (0.65, 166.0),
    "small satellites, 1990-2010 (Monas, Guo and Gill)": (0.3134, 3062 / 365.25),
}

INPUT = {
    "early": (0.005, 0.03, 0.15, "share lost before service. 0.4-2.3% in the fleets above; 3-4% total failure in 30 days (Sullivan and Akin, in Langer); high end: 1 of 7 sails that reached the deployment step tore (arXiv 2411.12492)"),
    "random": (0.001, 0.010, 0.050, "per year near the Earth, all causes but wear. 0.06-0.3% modern fleets, 0.65% over 15 years (1,584 satellites), 1.7% Iridium and Fox et al.; high end from the bom-2-1 and rq-2-7 texts and 3.5-4.6% a year that left Starlink for any reason"),
    "sun_part": (0.05, 0.20, 0.34, "share of the random losses that grows with light and particles. 21.4% of anomalies, 26% of those with a known cause (Hecht 1985, 300 satellites); 24% of solar array anomalies with a known cause, 8% in low orbit (Lao 2024); high end 34% = 'environment' against design + environment + parts (Hecht)"),
    "heat_part": (0.10, 0.24, 0.45, "share from parts and electronics, which age faster when hot. 16.3% parts and 7.7% quality (Hecht 1985); ends assumed"),
    "follow": (0.0, 0.10, 0.50, "assumed: how much of the change in film temperature the electronics feel; their own radiator can hold them at a set temperature"),
    "ea_box": (0.3, 0.5, 0.7, "eV, wear of electronics with heat, assumed"),
    "dust_area": (5.0, 20.0, 100.0, "m2 in which one hit ends the unit (bus, wiring trunk), assumed"),
    "dust_gram": (0.001, 0.010, 0.100, "g, smallest particle that does so at 1 AU, assumed"),
    "dust_power": (1.3, 1.8, 3.0, "hits go with distance to minus this power: density -1.3 (Helios; Grun and Zook 1980, full text) and speed -0.5 give -1.8; -3 if faster grains also need less mass (assumed)"),
    "film_steady": (0.0, 0.10, 0.30, "share of the wear of the film itself that ignores distance: creases, folding, contacts; assumed"),
    "wear_shape": (2.0, 4.0, 8.0, "Weibull shape of film life from unit to unit, assumed; 4 is a spread of 28%"),
}
LOG = {"early", "random", "dust_area", "dust_gram"}
HIT = 0.8e-4                             # units a year lost to hits between units: limit of A-038 and further units lost per hit


def draw(n=20_000, seed=49, **fixed):
    rng = np.random.default_rng(seed)
    x = {}
    for k, (lo, mo, hi, _) in INPUT.items():
        t = rng.triangular(*(np.log([lo, mo, hi]) if k in LOG else (lo, mo, hi)), n)
        x[k] = np.exp(t) if k in LOG else t
    x.update({k: np.full(n, float(v)) for k, v in fixed.items()})
    return x


def everything(n=20_000, seed=0, **fixed):
    """Draws of the cost model, the film and this study, and film temperature at each distance."""
    p, v, x = O.draw(n, 1 + seed), F.evidence(n, 17 + seed), draw(n, 49 + seed, **fixed)
    return p, v, x


# --- records ----------------------------------------------------------------------------------------------------------

def poisson_range(k, exposure, lo=0.1, hi=0.9, seed=5, n=200_000):
    """Rate from k losses, 80% range (Jeffreys)."""
    g = np.random.default_rng(seed).gamma(k + 0.5, 1 / exposure, n)
    return [float(np.quantile(g, a)) for a in (lo, 0.5, hi)]


def record_rates():
    out = {}
    for k, (n, years, early, dead, lowered) in FLEETS.items():
        out[k] = dict(satellites=n, satellite_years=years, early=early / n, dead_a_year=poisson_range(dead, years), dead_or_lowered_a_year=(dead + lowered) / years)
    return out


def weibull_loss(shape, scale, years):
    return 1 - np.exp(-(years / scale) ** shape)


# --- one collector ----------------------------------------------------------------------------------------------------

def rates(x, r, t_film, t_film_1au):
    """Random losses a year at r, by dependence on distance. Failures of parts count as fixed at their rate at 1 AU; only what heat adds counts as heat."""
    box = T_BOX + x["follow"] * (t_film - t_film_1au)
    fixed = x["random"] * (1 - x["sun_part"]) + HIT
    heat = x["random"] * x["heat_part"] * (np.exp(x["ea_box"] / F.K_B * (1 / T_BOX - 1 / box)) - 1)
    sun = x["random"] * x["sun_part"] / r**2
    dust = 2 * D.grun(x["dust_gram"]) * O.YEAR * x["dust_area"] * r ** -x["dust_power"]
    return dict(fixed=fixed, sun=sun, heat=heat, dust=dust)


def fate(early, rate, film_years, shape, record=None, steps=400, retire=None):
    """Competing risks. rate: yearly random loss. film_years: mean life of the film alone. record: (shape, scale) of a falling failure rate that
    replaces early + rate. retire: age at which any unit is replaced by plan, whatever its state. Returns shares of units ended by each cause, mean life and discounted output (years)."""
    early, rate, w, k = [np.atleast_1d(np.asarray(a, float)) for a in np.broadcast_arrays(early, rate, film_years, shape)]
    eta = w / np.array([gamma(1 + 1 / a) for a in k])
    end = eta * 20 ** (1 / k)                                 # exp(-20) of the film left
    if record is None:
        end = np.minimum(end, 20 / np.maximum(rate, 1e-12))
    if retire is not None:
        end = np.minimum(end, retire)
    edge = np.linspace(0, 1, steps + 1)[:, None] ** 3 * end   # fine steps at the start
    hr = rate * edge if record is None else (edge / record[1]) ** record[0]
    hw = (edge / eta) ** k
    s = np.exp(-hr - hw)
    lost = s[:-1] - s[1:]
    dr, dw = np.diff(hr, axis=0), np.diff(hw, axis=0)
    a = dr / np.maximum(dr + dw, 1e-300)
    rnd = (lost * a).sum(0)
    dt = np.diff(edge, axis=0)
    mid = lambda f: ((f[1:] + f[:-1]) / 2 * dt).sum(0)
    ok = 1 - early
    old = s[-1] if retire is not None else 0 * s[-1]
    return dict(early=early, random=ok * rnd, retired=ok * old, wear=ok * (1 - rnd - old), life=ok * mid(s), output=ok * mid(s * np.exp(-DELTA * edge)))


def lives(p, v, x, r, film=1.0, steady=None, ratio=None, record=None, retire=None):
    """Fate of a collector at r. film: factor on film life at 0.70 AU. ratio: life of the film at r against 0.70, instead of the film model."""
    t0, t, t1 = (O.film(p, q)[1] for q in (REF, r, 1.0))
    if ratio is None:
        ratio = F.life_ratio(v, t0, t, r, steady=x["film_steady"] if steady is None else steady)
    k = rates(x, r, t, t1)
    total = sum(k.values())
    f = fate(x["early"] if record is None else 0 * x["early"], total, p["film_life"] * film * ratio, x["wear_shape"], record, retire=retire)
    f["film_years"] = p["film_life"] * film * ratio
    f["rate"] = total
    f["ignores"] = f["early"] + f["retired"] + f["random"] * k["fixed"] / total
    for q in ("sun", "heat", "dust"):
        f[q] = f["random"] * k[q] / total
    return f


def years_equal(output):
    """Fixed life that gives the same discounted output, for compare()."""
    return -np.log(1 - DELTA * np.minimum(output, (1 - 1e-9) / DELTA)) / DELTA


def orbit(p, v, x, r=FAR, base=REF, what=False, cost=None, **kw):
    """Cost per MWh and units built a year at r against base. Cost of a unit over its expected discounted output (renewal)."""
    out = []
    for q in (base, r):
        f = lives(p, v, x, q, **kw)
        c = O.compare(p, q, life=years_equal(f["output"]) / p["film_life"], **(cost or {}))
        out.append((c["usd_per_mwh"], c["collectors"] / f["life"], f))
    a, b = out
    res = b[0] / a[0], b[1] / a[1]
    return (*res, a[2], b[2]) if what else res


def simulate(early, rate, film_years, shape, n=400_000, seed=8):
    """Check of fate(): draw units one by one."""
    rng = np.random.default_rng(seed)
    dead = rng.random(n) < early
    a, b = rng.exponential(1 / rate, n), film_years / gamma(1 + 1 / shape) * rng.weibull(shape, n)
    t = np.where(dead, 0, np.minimum(a, b))
    return dict(early=dead.mean(), random=(~dead & (a < b)).mean(), wear=(~dead & (a >= b)).mean(), life=t.mean(), output=((1 - np.exp(-DELTA * t)) / DELTA).mean())


# --- what it asks of the unit -------------------------------------------------------------------------------------------

def allowed_rate(film_years, share=0.5, shape=4.0, early=0.03):
    """Highest random rate a year at which film still ends `share` of all units."""
    if 1 - early < share:
        return 0.0
    lo, hi = 0.0, 5.0
    for _ in range(50):
        m = (lo + hi) / 2
        lo, hi = (m, hi) if fate(early, m, film_years, shape)["wear"][0] > share else (lo, m)
    return lo


def spare_rate(target, years, functions=3, copies=2, common=0.1):
    """Failure rate a year allowed for each box, if each of `functions` jobs has `copies` boxes, `common` of the failures strike all copies, and
    the unit may be lost at `target` a year over `years`."""
    goal = 1 - np.exp(-target * years)
    lose = lambda q: 1 - (1 - ((1 - common) * q) ** copies) ** functions * (1 - common * q) ** functions
    lo, hi = 0.0, 1.0
    for _ in range(60):
        m = (lo + hi) / 2
        lo, hi = (m, hi) if lose(m) < goal else (lo, m)
    return -log(1 - lo) / years


FIT = 1e9 / 8766                          # failures per 1e9 hours for a rate of 1 a year
