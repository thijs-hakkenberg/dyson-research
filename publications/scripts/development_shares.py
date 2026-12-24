"""What share of a space programme's money is spent before the first build, and how it grows (A-036).

Three independent ways, all from documents that were opened and read:
  NASA      11 projects in GAO-20-405: formulation, development and operations cost, and the dates of start, confirmation,
            critical design review (CDR) and launch.
  MILITARY  6 satellite programmes in GAO-06-391: R&D and procurement cost with the number of satellites.
  CER       cost relations of the University of Maryland course notes ENAE 483: nonrecurring and first-unit cost against mass.
"""
import numpy as np

# name: (formulation, development, operations in $M; years of start, confirmation, CDR, launch). Latest estimate.
ym = lambda m, y: 2000 + y + (m - 1) / 12
NASA = {
    "DART": (40.6, 258.3, 15.0, ym(2, 16), ym(8, 18), ym(6, 19), ym(2, 22)),
    "Europa Clipper": (1219.0, 2412.8, 618.2, ym(6, 15), ym(8, 19), ym(8, 20), ym(9, 25)),
    "JWST": (1800.1, 7002.6, 860.1, ym(3, -1), ym(7, 8), ym(3, 10), ym(3, 21)),
    "Landsat 9": (234.8, 634.2, 16.1, ym(3, 15), ym(12, 17), ym(4, 18), ym(11, 21)),
    "LCRD": (169.5, 128.6, 12.5, ym(12, 12), ym(4, 17), ym(12, 16), ym(1, 21)),
    "Lucy": (94.7, 614.2, 272.2, ym(12, 16), ym(10, 18), ym(10, 19), ym(11, 21)),
    "Mars 2020": (397.6, 2036.2, 292.0, ym(11, 13), ym(6, 16), ym(2, 17), ym(7, 20)),
    "NISAR": (117.0, 640.4, 88.9, ym(3, 14), ym(8, 16), ym(10, 18), ym(9, 22)),
    "PACE": (260.3, 558.0, 71.4, ym(6, 16), ym(8, 19), ym(2, 20), ym(1, 24)),
    "Psyche": (143.7, 681.9, 170.8, ym(12, 16), ym(5, 19), ym(5, 20), ym(8, 22)),
    "SWOT": (136.8, 571.5, 46.7, ym(11, 12), ym(5, 16), ym(5, 18), ym(4, 22)),
}
# name: (R&D, procurement in 2006 $M, satellites in all)
MILITARY = {
    "AEHF": (5631.4, 618.4, 3), "GPS II": (2354.3, 4283.4, 40), "MUOS": (3169.7, 2170.1, 6),
    "NPOESS": (6657.8, 1309.6, 6), "SBIRS High": (8275.8, 1723.7, 3), "WGS": (324.0, 1481.4, 5),
}
# $M of 2023 = a * dry mass(kg) ** b : nonrecurring a, b; first unit a, b
CER = {"uncrewed Earth orbital": (6.145, 0.55, 0.6977, 0.662), "uncrewed planetary": (20.42, 0.55, 1.574, 0.662),
       "crewed": (36.12, 0.55, 1.015, 0.662)}
LEARNING = 0.85         # the course notes' worked example
# US funding to and after assembly complete, April 1998 estimate, $B (GAO/NSIAD-98-147, table 1)
ISS = dict(before=11.2 + 21.9 + 2.2 + 0.2 + 0.2, shuttle_before=17.7, after=13.0 + 0.7 + 2.9, shuttle_after=25.6)


def nasa_shares():
    r = {}
    for k, (f, d, o, t0, tc, td, tl) in NASA.items():
        built = np.clip((td - tc) / (tl - tc), 0, 1)     # development money assumed to flow evenly
        r[k] = dict(formulation=f / (f + d), to_cdr=(f + d * built) / (f + d), operations=o / (f + d + o),
                    years=tl - t0, time_to_confirmation=(tc - t0) / (tl - t0), time_to_cdr=(td - t0) / (tl - t0))
    return r


def series(n, learning=LEARNING):
    """Cost of n units in first-unit costs."""
    return float((np.arange(1, n + 1) ** (np.log2(learning))).sum())


def cer_share(mass, n, kind="uncrewed Earth orbital", learning=LEARNING, extra=0):
    """Nonrecurring share of the cost of n units; the first `extra` units may count as development (pilots)."""
    a, b, c, e = CER[kind]
    nr, one = a * mass ** b, c * mass ** e
    return (nr + one * series(extra, learning) if extra else nr) / (nr + one * series(n, learning))


def military_shares(n, learning=LEARNING):
    """R&D share if each programme had bought n units; two satellites are taken as paid by R&D, except GPS II and WGS."""
    r = {}
    for k, (rd, pr, sats) in MILITARY.items():
        # AEHF, MUOS, NPOESS, SBIRS: procurement quantity still needed is total less two; GPS II and WGS buy all
        bought = sats if k in ("GPS II", "WGS") else sats - 2
        r[k] = rd / (rd + pr * series(n, learning) / series(bought, learning))
    return r


def iss_after_share():
    i = ISS
    return i["after"] / (i["after"] + i["before"]), (i["after"] + i["shuttle_after"]) / sum(i.values())


def tri_from(x, digits=2):
    """Low, middle, high of a set: P10, median, P90."""
    return tuple(round(float(v), digits) for v in np.percentile(list(x), [10, 50, 90]))


def table():
    s = nasa_shares()
    pick = lambda k: [v[k] for v in s.values()]
    r = dict(nasa={k: tri_from(pick(k)) for k in ("formulation", "to_cdr", "operations", "years", "time_to_confirmation", "time_to_cdr")},
             nasa_projects={k: {a: round(float(b), 3) for a, b in v.items()} for k, v in s.items()},
             iss_after_assembly=[round(v, 2) for v in iss_after_share()])
    for name, n, masses, extra in (("collectors", 1000, (10e3, 31e3, 60e3), (0, 3, 10)), ("blankets", 5000, (1e3, 6e3, 12e3), (0, 5, 20)),
                                   ("robots", 50, (500, 2000, 5000), (0,)), ("tugs", 20, (10e3, 30e3, 60e3), (0,)),
                                   ("one large unit", 1, (120e3, 300e3, 450e3), (0,))):
        r[name] = dict(units=n, military={k: round(v, 3) for k, v in military_shares(n).items()}, military_range=tri_from(military_shares(n).values(), 3),
                       cer={f"{k}, {int(m)} kg, {e} pilot units": round(cer_share(m, n, k, extra=e), 3) for k in CER for m in masses for e in extra if k != "crewed" or n == 1})
        r[name]["cer_range"] = [min(r[name]["cer"].values()), max(r[name]["cer"].values())]
    return r


if __name__ == "__main__":
    import json
    print(json.dumps(table(), indent=1))
