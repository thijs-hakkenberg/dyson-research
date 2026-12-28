"""How pure silicon for solar cells must be, and what the purifier weighs (A-092; rq-0-15, rq-1-45, rq-2-14; CI-110).
Ranges are low, middle, high of a log-triangular draw; assumed unless a source is named."""
from __future__ import annotations
import json
import os
import numpy as np

MASS = dict(Si=28.086, Fe=55.845, Ti=47.867, Al=26.982)
# at%: soil before and after 12 hours of electrolysis (NASA 20250004626, table 3, imitation highland soil; read in full)
BEFORE = dict(Si=18.17, Fe=1.01, Al=11.68, Ti=0.23)
AFTER = dict(Si=15.23, Fe=0.00, Al=12.95, Ti=0.17)
# ppm by weight in the melt for the last ingot, loss of about 2% at 90% of its height (Coletti and others 2011, table 3; read in full)
LIMIT = dict(Cr=8.0, Fe=11.0, Ti=0.11, Ni=13.0, Cu=8.0)
TOLERATED_LESS = (1.0, 2.0, 10.0)                       # better cells and thin ones stand less: Coletti 2012 says so, factor assumed


def tri(rng, lmh, n):
    a, b, c = np.log(lmh)
    return np.exp(rng.triangular(a, b, c, n))


def drawn_off():
    """Metal set free in the 12-hour run, atoms per 100 atoms of silicon. Aluminium stays in the melt and is the yardstick."""
    keep = BEFORE["Al"] / AFTER["Al"]
    out = {k: BEFORE[k] - AFTER[k] * keep for k in ("Si", "Fe", "Ti")}
    return {k: 100 * v / out["Si"] for k, v in out.items()}


def ppm(metal, per100):
    """ppm by weight in silicon that carries `per100` atoms of metal per 100 of silicon."""
    m = per100 * MASS[metal]
    return 1e6 * m / (m + 100 * MASS["Si"])


def melt_route(n=20_000, seed=92, limit=LIMIT):
    rng = np.random.default_rng(seed)
    t = lambda *v: tri(rng, v, n)
    off = drawn_off()
    start = dict(Ti=ppm("Ti", off["Ti"]) * t(0.1, 0.5, 1.5),              # stopping early leaves more titanium in the soil
                 Fe=ppm("Fe", off["Fe"]) * t(0.02, 0.1, 0.5))             # what stays behind when the iron is drawn off first
    left = t(0.004, 0.015, 0.07)                                          # share of the metal left after one freezing: 98.86%, 98.55%, 92.9% removed in tests; 99.6% assumed at best
    strict = t(*TOLERATED_LESS)
    need = np.max([np.log(start[m] * strict / limit[m]) / -np.log(left) for m in start], axis=0)
    passes = np.ceil(np.maximum(need, 0))
    keep = 1 - t(0.10, 0.20, 0.35)                                        # cut off per pass
    out = keep ** passes
    melted = sum(np.where(passes >= k, keep ** k, 0) for k in range(int(passes.max()))) / out     # kg frozen per kg delivered
    kwh = t(6.0, 10.0, 20.0)                                              # maker's figure 8.2 for one furnace (search result)
    furnace = t(8.0, 15.0, 30.0) / (0.8 / t(40.0, 60.0, 90.0) * 8766 * 0.85) # t per t a year; 800 kg a load (search result)
    electro = t(20.0, 35.0, 60.0) / out                                   # kWh per kg to free silicon: 3.82 kWh per volt, 3-4 V at 25-60% of the current (assumed)
    sun = lambda e: e * 3.6e6 * 1e3 / 3.156e7 / 1e3 * 16.0 / 0.8 / 1e3    # kWh/kg -> t of power plant per t a year, 16 kg per kW as A-076
    e = kwh * melted
    return dict(passes=passes, yield_=out, gj_purify=e * 3.6, gj_all=(e + electro) * 3.6, furnaces=furnace * melted * 1.5,
                weight=furnace * melted * 1.5 + sun(e), start_ti=start["Ti"], need=need)


def fluorine_route(n=20_000, seed=93):
    """16 kg of plant per kg of soil a day and 0.21 kg silicon per kg soil (Maharaj and others 2020, search result)."""
    rng = np.random.default_rng(seed)
    return dict(weight=16.0 / (0.21 * 365 * 0.85) * tri(rng, (0.7, 1.5, 5.0), n) * 1.5)          # the study is a flow sheet: real plants weigh more


def four_nines():
    """100 ppm of metal in the proportions that come off the soil, and the same with the iron drawn off (90%)."""
    off = drawn_off()
    w = {k: off[k] * MASS[k] for k in ("Fe", "Ti")}
    a = 100 * w["Ti"] / (w["Ti"] + w["Fe"])
    b = 100 * w["Ti"] / (w["Ti"] + 0.1 * w["Fe"])
    return dict(titanium_ppm=(a, b), limit=LIMIT["Ti"], times_over=(a / LIMIT["Ti"], b / LIMIT["Ti"]),
                purity_needed=[100 - 100 * 1e-6 * LIMIT["Ti"] * 100 / x for x in (a, b)])


def q(x):
    return [float(f"{v:.3g}") for v in np.percentile(x, (10, 50, 90))]


def main():
    m, f = melt_route(), fluorine_route()
    slow = melt_route(limit=dict(LIMIT, Ti=1e9))
    out = dict(drawn_off={k: round(v, 2) for k, v in drawn_off().items()}, ppm={k: round(ppm(k, drawn_off()[k])) for k in ("Fe", "Ti")}, four_nines=four_nines(),
               melt={k: q(v) for k, v in m.items()}, fluorine={k: q(v) for k, v in f.items()},
               share_passes={int(k): round(float(np.mean(m["passes"] == k)), 3) for k in np.unique(m["passes"])},
               over_600_gj=float(np.mean(m["gj_all"] > 600)), purify_over_600_gj=float(np.mean(m["gj_purify"] > 600)), over_6_t=float(np.mean(m["weight"] > 6)),
               without_titanium={k: q(slow[k]) for k in ("passes", "yield_", "gj_all")})
    p = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "data", "silicon-purity", "results.json")
    json.dump(out, open(p, "w"), indent=1)
    print(json.dumps(out, indent=1))


if __name__ == "__main__":
    main()
