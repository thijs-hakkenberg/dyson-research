"""Fifteenth batch: development cost of a small and a large factory (A-083), weight against size of real machines (A-084)."""
from __future__ import annotations
import numpy as np
import building_order_model as B
import first_step_model as F
import second_look_model as K

# ---------- A-084: (output, weight in t), from makers' tables opened on 27 December 2026 ----------
MACHINES = {
    # jaw crushers, range of m3/h, one maker (goldsupplier p110922389, PE types that stay in one shape)
    "crusher": [((0.2, 0.6), 0.16), ((0.6, 3), 0.81), ((3, 13.1), 2.8), ((10, 40), 6.5), ((28.5, 62.5), 10.3), ((30, 75), 15.5), ((72, 130), 29.3), ((87, 164), 50), ((197, 214), 50.6), ((250, 500), 82.3), ((281, 625), 122), ((870, 1500), 169)],
    # ball mills with overflow, range of t/h (crushersale.github.io)
    "ball mill": [((5.0, 22), 44.7), ((6.0, 28), 49.9), ((6.6, 34), 59.68), ((9.8, 50), 63.5), ((8.8, 108), 81.8), ((11.5, 144), 87.6), ((13, 180), 127), ((14.4, 164), 131), ((22, 228), 148.7), ((26, 233), 180), ((31.5, 260), 200), ((34, 280), 240), ((45, 400), 280)],
    # rotary kilns, range of t/h (hkrotarykiln)
    "kiln, small": [((0.9, 1.3), 47.5), ((1.2, 1.9), 52), ((1.9, 2.4), 78.2), ((1.65, 3), 77.59), ((2.5, 4), 119.1), ((3.4, 5.4), 128.3), ((6.9, 8.5), 196.29), ((10, 11), 198.5), ((12.5, 13.5), 201.58), ((12.3, 14.1), 310)],
    # cement kilns with preheater, t/d (goldsupplier p104901529); other kinds in that table left out
    "kiln, large": [((o, o), w) for o, w in ((700, 244), (1000, 257), (1200, 275), (1300, 283), (1500, 363), (2500, 510), (3000, 633), (3500, 583), (4000, 710.4), (5000, 899), (6000, 944), (8000, 1265), (10000, 1659))],
    # forging presses, kW of main motor as measure of output (Farina GLF, Schuler)
    "forging press": [((p, p), w) for p, w in ((45, 38), (75, 70), (90, 75), (110, 115), (132, 128), (132, 120), (160, 128), (200, 140), (200, 180), (250, 250), (315, 330), (315, 360), (355, 490), (355, 640), (450, 850), (800, 1750))],
}


def fit(points):
    """Exponent, standard error, range of output, spread of weight about the line."""
    x = np.log([np.sqrt(a * b) for (a, b), _ in points])
    y = np.log([w for _, w in points])
    (b, a), cov = np.polyfit(x, y, 1, cov=True)
    return dict(b=float(b), se=float(np.sqrt(cov[0, 0])), span=float(np.exp(x.max() - x.min())), scatter=float(np.std(y - a - b * x, ddof=2)))


def exponents(n, rng):
    """One kind drawn at random, with its own error."""
    f = [fit(p) for p in MACHINES.values()]
    k = rng.integers(0, len(f), n)
    return np.array([v["b"] for v in f])[k] + rng.normal(0, 1, n) * np.array([v["se"] for v in f])[k]


LINES = dict(steel=(1, 3), alumina=(2, 6), cars=(1, 3))        # machines side by side in the large plant, which do not get lighter per tonne; assumed


def whole(n=20_000, seed=86, e=None, parallel=True):
    """A-080 again: weight of our factory over our list by two routes, exponent e or drawn from the machines (one for the whole factory)."""
    rng = np.random.default_rng(seed)
    x = exponents(n, rng) if e is None else np.full(n, float(e))
    tri = lambda v: rng.triangular(*v, n)

    def at(name, mass, out):
        side = np.exp(rng.uniform(*np.log(LINES[name]), n)) if parallel else 1.0
        return mass / out * np.minimum(K.OURS * side / out, 1.0) ** (x - 1)
    steel, cars = at("steel", K.STEEL["t"], tri(K.STEEL["out"])), at("cars", K.CARS["t"], tri(K.CARS["out"]))
    alumina = at("alumina", K.ALUMINA["t"], tri(K.ALUMINA["out"])) * K.ALUMINA["per_t"]
    pot = K.plants(n, seed)["pot"]
    w = B.lines(n, seed)
    rest, tot = sum(w[k] for k in ("machining", "motors", "robots", "power")), sum(w.values())
    return dict(e=x, steel=(steel + cars + rest) / tot, aluminium=(pot + alumina + w["casting"] + w["rolling"] + cars + rest) / tot)


# ---------- A-083 ----------
PUBLISHED = (0.50, 0.55, 0.60)          # development cost of space hardware against mass: 0.55 for five kinds, 0.5 for instruments (University of Maryland, ENAE 483, 2024, NASA figures); +-0.05 assumed
FULL = 2400.0


def first_factory(size=500, way="larger", exp=PUBLISHED, light=1.0, n=400, seed=77):
    """Small start and full factory on equal terms.
    way: 'as before' (A-077: small pays for its own machines, large for large ones), 'larger' (both end with large machines; the small start pays for them on the way), 'copies' (both are built of the small machines).
    light: t of ordinary factory that one t of small machines is worth (below 1: small machines weigh more per tonne they make). With copies the imports on the way weigh more by the same factor."""
    p = F.money(n, seed)
    if exp:
        p["exp"] = np.random.default_rng(seed + 9).triangular(*exp, n)
    a = F.start(size * light, p, n=n)
    y = a["years"]
    small_dev = p["dev"] * F.FIRST * (size / F.FIRST) ** p["exp"]
    big_dev = p["dev"] * F.FIRST * (FULL / F.FIRST) ** p["exp"]
    later = (big_dev - small_dev) * (1 + F.RATE) ** (-y / 2) if way == "larger" else 0.0
    small = small_dev + F.built(p, 0.0, float(size)) + p["land"] * size + a["imports"] / (light if way == "copies" else 1.0) + a["ops"] + later
    mass = FULL / light if way == "copies" else FULL
    large = (small_dev if way == "copies" else big_dev) + F.built(p, 0.0, mass) + p["land"] * mass
    large = np.where(np.isfinite(y), large, np.nan)
    risk = small_dev + F.built(p, 0.0, float(size)) + p["land"] * size
    return dict(small=small, large=large, ratio=small / large, years=y, year_worth=(large - small) / np.maximum(y, 1e-9), before_first_output=risk, grows=float(np.isfinite(y).mean()))
