# Which reachable asteroids may hold much metal? (A-065; rq-0-52, rq-2-34)

**Answer.** **Nobody knows, because hardly any have been measured.** Of the 58 asteroids a tug can reach, 46 have no usable type. None of the other 12 is known to hold much metal.
- **As a place for a factory the odds are good:** 96% that at least one asteroid with much metal can be reached from one station, about 3 to 4 expected.
- **As a source of metal brought home by tug at most every five years they are poor:** 38%.

Screening study, one author, no outside reader.

| From one place of the station | Asteroids | Of open type | With much metal, expected | At least one | At least three |
|---|---|---|---|---|---|
| at most 5 years per delivery | 5 | 3 | 0.5 | **38%** | 1% |
| at most 5.5 years | 8.5 | 6 | 0.9 | 60% | 6% |
| at most 6 years | 15 | 12 | 1.7 | 82% | 26% |
| any round trip | 31 | 24.5 | 3.5 | **96%** | 66% |

"Much metal": like H chondrites, about 17% by weight, or a metal asteroid. The share of H among stony asteroids differs between four surveys from 8 to 29%; that moves the 38% from 21 to 54 and the 96% from 85 to 100.
**Counting the middle kind, L, about 9% metal** (added after the first run, because of A-067): 69% within five years, practically certain for any round trip.

**Against the rule set beforehand** (chance below a half): met for metal brought home at most every five years. Do not plan on it. Not met for a factory at the ore.

## What is known

| Kind | Asteroids |
|---|---|
| LL, about 4% metal | Apophis, Itokawa, 163000 (2001 SW169), 451157 (2009 SQ104) |
| L, about 9% | 471240 (2011 BT15), which turns once in 6.5 minutes; 2015 NA14, about 90 m across. The first about every six years, the second from one place of the station in eight |
| dark, or no metal expected | 341843, 65679, Ryugu, 68278, 138911, 10302 (1989 ML, probably kind E) |
| stony or X, group open | 350523 (type seen in a search result only), Torifune, 2013 XV8 |

## When they can be measured

A survey with the 3 m IRTF measured 84 small asteroids, half of them fainter than magnitude 17.6, the faintest about 19 to 20. **Sixteen of the 46 get brighter than 19 before 2037.** The dates that matter:

| Asteroid | Years per delivery | Brightest | Magnitude |
|---|---|---|---|
| 141018 (2001 WC47) | about 5.8 | August 2027 | 18.8 |
| 292220 (2006 SU49) | about 5.7 | January 2029 | 13.4 |
| 401954 (2002 RW25) | 4.7 | September 2029 | 19.7 |
| 452807 (2006 KV89) | about 5.7 | December 2031 | 16.2 |
| 350751 (2002 AW) | about 5.8 | March 2032 | 16.6 |
| 350523 (2000 EA14) | 4.4 | May 2032 | 19.9 |
| 2025 VD24 | 4.8 | January 2034 | 17.1 |
| 762379 (2011 CG2) | 5.3 | February 2034 | 17.6 |
| 89136 (2001 US16) | 5.8 | April 2034 | 14.7 |

**The cheapest next step is telescope time, not a probe.** The three best without a usable group need a large telescope or a wait until 2032-2034.
**A spectrum gives the group, not the amount of metal:** it shows olivine and pyroxene. Radar or a visit measures the metal.

## What could make this wrong

- Asteroids that are easy to reach may be another mix than those surveyed.
- The share of metal ones among type X (5 to 30%) is assumed. Only one near-Earth asteroid, 1986 DA, is confirmed by radar.
- Years per delivery are solved from the station for four, computed on dense dates for eleven, and a quick search plus 0.75 years (0 to 1.5) for the rest.
- The large survey table of MITHNEOS (2019) could not be downloaded. **Some of the 46 may be in it.** A person should look there first.

By hand: 0.7 expected and 53% for five years, 4 and 98% for any. Run: 0.5 and 38%, 3.5 and 96%. Fewer reach five years than assumed.

## Sources

Opened: [JPL small-body database](https://ssd-api.jpl.nasa.gov/doc/sbdb.html) and [Horizons](https://ssd.jpl.nasa.gov/api/horizons.api), 27 December 2026; [Marsset and others 2026](https://arxiv.org/abs/2602.08732) with its [table D.1](https://doi.org/10.5281/zenodo.20080259); [Sanchez and others 2024](https://arxiv.org/abs/2404.18263), which also quotes the shares of Dunn 2013, Thomas 2014 and Binzel 2019; [Devogele and others 2019](https://arxiv.org/abs/1909.04788).
Search results only: albedo 0.37 of 1989 ML (Mueller 2007), share of type X.

## Files

`publications/scripts/metal_asteroid_model.py`, `run_ninth_batch.py`, `tests/test_ninth_batch.py`; `sbdb.json`, `brightness.json` (brightest magnitude at more than 60 degrees from the Sun, every 4 days, 2027-2036), `results.json`.

## Design (27 December 2026, before the first run)

Seen before this was written: the types in the JPL database for the 58 asteroids of the window screen (8 have one) and search results on surveys. No survey table opened, no sum made.

**Decision it informs.** A stony asteroid with much metal copies a factory about 1.6 times as fast as a lunar pole, one with little no faster (A-061). None with much metal is known within reach. Is it worth looking, or does metal from space start on the Moon?

**Two uses, two lists.** (a) Metal brought home by tug: at most five years per delivery (A-046, A-064). (b) A factory that stands at the ore: every asteroid from which one round trip closes; how often a tug can come matters less.

**Method.** (1) Type, albedo, radar for all 58, from JPL and the published survey tables. (2) For those without a type, the chance of much metal (H chondrite or metal) from the shares of kinds among surveyed near-Earth asteroids, by albedo where there is one. (3) How many with much metal to expect in each list, and the chance of at least one and of at least three, station places as in A-046.
(4) What would settle it: brightest magnitude of each until 2035, against what telescopes can take a spectrum of.

**Quantity.** Expected number, P(at least 1), P(at least 3), for list (a) and (b), P10-P50-P90 over the shares.

**Criterion.** Set in the roadmap: none within five years per delivery, and metal from space starts on the Moon or not at all. Nobody can know this before a survey, so it is read as: chance of at least one below a half. For (b) the same.

**By hand.** List (a) has about 7, of which Apophis (LL) and 2008 EV5 (dark) are out: 5 without a type. Share of stony ones 0.55, of those H 0.2, metal 0.03: 0.14 each. Expected 0.7, chance of at least one 53%. A coin toss. List (b): about 50 without a type, 28 per station place: 4 expected, chance 98%.
