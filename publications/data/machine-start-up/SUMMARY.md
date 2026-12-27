# How long from finished parts to a machine at work? (A-070; rq-2-38)

**Answer.** **About seven months on average (4.5 to 11), so the 3 to 12 months we assumed hold.** The refinery decides: new mineral plants on Earth take two and a half years on average to reach the output they were built for. Single machine tools take weeks.
The bet on copying time stays: over a year in only 5% of draws.

Screening study, one author, no outside reader. Few cases, most of them plants that were the first of their kind on their site.

| Line | Share of the mass | Months of delay that cost as much output |
|---|---|---|
| **Refinery** | 0.34 | **12** (7-24) |
| Rolling and forging | 0.05 | 9 (7-11) |
| Casting | 0.04 | 8 (5-11) |
| Motors, electronics | 0.04 | 4 (3-6) |
| Halls | 0.36 | 3 (2-6) |
| Power | 0.06 | 2 (1-4) |
| Machine tools, robots | 0.08 | 1.4 (1-2) |
| **All, by mass** | | **6.8** (4.5-10.7) |

| | Years to 64 times the mass | Doubling, years |
|---|---|---|
| No delay | 8.4 | 1.4 |
| **With these delays** | **10.9** (8.0-14.5) | **1.8** (1.3-2.4) |
| The same plant built many times: a third of the start-up time | 10.1 | 1.7 |
| Refinery as slow as the average mine plant, 34 months | 13.4 | |
| Refinery at work at once | 9.3 | |

**Against the rule set beforehand** (over a year: the bet falls): 5% of draws. Holds. **For the very first refinery it may well take longer than a year.**

## Cases

| Case | Time | Seen |
|---|---|---|
| Mineral plants: yield and grade as designed | within 6 months | [SME proceedings 2023](https://store.smenet.org/23c8kse/39), opened |
| Mineral plants: full output | 2.5 years on average; 30% within a year, 10% not after four | same |
| Vertical lathe, large | 8 days from arrival to work | [maker's page](https://www.knuth.com/en/vdm-1600-s-installation-in-2-minutes-vertical-turning-machine-time-lapse-b~193365), opened |
| Hybar steel mill, Arkansas | 22 months of building to the first rolled bar | [Steel Market Update](https://www.steelmarketupdate.com/2025/06/05/hybar-rolls-first-rebar-ramping-up-arkansas-mill-commissioning), opened |
| CMC Arizona steel mill, 2009 | 13 months from above the foundations to first steel | search result |
| Electric furnace at Calvert, Alabama, 2025 | about 12 months to full output, the owner's estimate | search result |

Nothing found for foundries, motors and halls: assumed. The split in putting up and starting up, and an output that rises in a straight line from 30 to 100%, are ours.
**The source gives three figures for the refinery and our range fits only two:** 30% within a year and 13% after four fit, but it averages 25 months instead of 30.

By hand: 6 to 12 months. Run: 6.8. Halls and machine tools are quick and pull it down.

## Design (27 December 2026, before the first search on this)

**Decision it informs.** A-066 found that this time decides how fast a factory grows. We assumed 3 to 12 months. No source was found in one search for the ninth batch.

**Method.** Look for real cases with dates, per line of the list of machines: machine tools, foundries and furnaces, rolling mills, process plants (for the refinery), solar plants, buildings. Separate three spans: building the machine, putting it up, and running it up to its full output. A case counts only with a source opened, or marked as a search result.
Weigh the lines by their share of the mass of a factory (A-061).

**Quantity.** Months from finished parts to full output, per line and weighted, low-middle-high; growth time of A-066 with it.

**Criterion, set in the roadmap.** Over a year: the bet on copying time falls.

**What we may not do.** Order-to-delivery times contain queues at the maker. They are an upper bound for building and say nothing about start-up.

**By hand.** Machine tools 1-3 months. Furnaces and mills 3-6 months to put up and 6-12 to reach full output. Process plants 6-24. The refinery is half of the mass: weighted 6 to 12 months, on the high side of what we assumed.

## Files

`publications/scripts/supply_model.py`, `run_tenth_batch.py`, `tests/test_tenth_batch.py`; `results.json`.
