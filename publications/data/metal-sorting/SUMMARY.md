# How heavy is a plant that sorts metal grains from asteroid rock? (A-067; rq-2-34)

**Answer.** **The sorting plant is not the weak spot we feared.** Our figure, 21 kg of plant per tonne of rock a year, is 17 times what machines on Earth weigh. To take the lead of the asteroid away, sorting without gravity would have to need about 50 times as much machine as on Earth.
**And lighter sorting makes ordinary asteroids useful too:** then one with 9% metal copies about 1.6 times as fast as a lunar pole, and one like Apophis, with 4%, about 1.3 times.

Screening study, one author, no outside reader.

| | kg of plant per tonne of rock a year |
|---|---|
| Machines on sale on Earth, 1 to 2 t an hour | 1.2 (0.8-1.7) |
| The same without gravity and air, 1 to 10 times slower (assumed) | 3.7 (1.8-7.6) |
| NASA project for the Moon, sieve and magnet only, 3 kg an hour | 1.6 |
| **Used in A-061** | **21** (16-29) |
| Three times that: the lead is gone | 62 |

| Factory, kg per kg a year (against the pole) | Sorting as in A-061 | Light machines, at the pole too |
|---|---|---|
| Lunar pole | 0.64 | 0.76 |
| H, 17% metal | 1.06 (1.6x) | 1.31 (1.7x) |
| L, 9% | 0.86 (1.3x) | 1.22 (1.6x) |
| LL, 4%, like Apophis | 0.57 (0.9x) | 1.03 (1.3x) |

**Against the rule set beforehand** (three times our figure): not reached. Our figure is more than ten times what Earth machines weigh, so as agreed beforehand we say so and **do not raise the output**.

**What follows**
- **"Only an asteroid with much metal" was too strict** (A-061). The kind matters less if sorting is light: more than a third faster than the pole in 87% of draws for H, 77% for L, 49% for LL.
- **The mill decides:** four fifths of the weight on Earth. Loose grains in the soil of an asteroid would need less grinding; how much is loose is not known.
- With sorting ten times slower than on Earth LL is 1.2 times the pole, thirty times slower no better than it.

| What could make this wrong | |
|---|---|
| Nobody has run such a plant without gravity | the factor of 1 to 10 is assumed. We found a plan to compare mills in microgravity, no result |
| Earth machines are built for years of wear with repairs | the plant for the Moon is not; it weighs far more per tonne because it is small |
| Digging and holding on to an asteroid | taken as on the Moon, a tenth of the rock part. Probably harder |
| Metal grains come out with rock on them | 60 to 90% of the metal caught, as in A-061; slag not worked out |
| Water and air as carriers | not counted; mills on Earth often run wet |

By hand 0.7-0.9 kg on Earth, run 1.2: housing and moving parts double the sum.

## Sources

Opened: mill 0.9 x 1.8 m, 3.4 t, 0.5-2 t an hour ([maker's page](https://hkrotarykiln.en.made-in-china.com/product/IBvEYeybHQpr/China-Grind-Ball-Mill.html)); dry magnetic drum 2.75 t for 35-55 t an hour ([maker's page](https://popularcrusher.github.io/products/mining-equipment/dry-magnetic-separator.html)); [NASA LuSTR 2021, Missouri S&T](https://www.nasa.gov/wp-content/uploads/2022/03/lustr2021_quadchart_gertsch.pdf): aim of 35 kg for 3 kg an hour.
Search result only: jaw crusher 250 x 400 mm, 2.8 t for 5-20 t an hour. Screen, housing and small magnets: assumed. Makers' pages, not independent data.

## Files

`publications/scripts/metal_sorting_model.py`, `run_ninth_batch.py`, `tests/test_ninth_batch.py`; `results.json`.

## Design (27 December 2026, before the first run)

Seen before this was written: one search result with weights and throughput of drum separators on Earth.

**Decision it informs.** A-061 gives the metal-rich stony asteroid a lead of 1.6 over the lunar pole. With a sorting plant three times as heavy the lead is gone. Our figure is the digging and handling part of a lunar plant (Guerrero-Gonzalez and Zabel 2023), about 12.5 kg per tonne of rock a year, times 1.6 for no gravity (1-3): 20 kg. No source for the second factor.

**Method.** The chain: loosen and collect, crush, grind, screen, magnet, moving between the steps, closed housing. For each step weight against throughput of machines on sale on Earth at a few tonnes an hour, from data sheets. Then what changes without gravity, from published tests where there are any: drums and mills that rely on falling do not work and need spinning or gas. A factor for that is assumed and varied.
Work out how heavy the plant is per tonne of rock a year, and what factor would take the lead away.

**Quantity.** kg of plant per tonne of rock a year, P10-P50-P90, on Earth and in space; output of the factory on H ore with it.

**Criterion, set in the roadmap.** Three times our figure (60 kg per tonne of rock a year): the asteroid is no faster than the pole. Added: if our figure is more than ten times what machines on Earth weigh, say so, and do not raise the output for it.

**By hand.** One factory makes about 2,000 t of metal a year from 16,000 t of rock: 2 t an hour. Small mill 3-5 t per t an hour, crusher 0.5, screen and conveyors 1, magnet 0.1-0.5: 5-7 t per t an hour, at 7,400 hours a year 0.7-0.9 kg per tonne of rock a year. Ours is twenty times that. So three times heavier is unlikely, unless grinding without gravity goes very slowly.
