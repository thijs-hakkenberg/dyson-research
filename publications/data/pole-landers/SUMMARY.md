# What does it take to supply a lunar pole? (A-075; rq-2-34, rq-0-45)

**Answer.** **Few landings, many launches.** With 3% imports the pole needs about 16 landings in the tenth year (5 to 78). But each landing takes about eight launches, because the ship must be refuelled in orbit.
**The first factory is the hurdle:** 2,400 t means some 209 launches, three years of all Starship flights cleared today. A first factory of 500 t that grows by itself (770 t in all) takes 67.

Screening study, one author, no outside reader. No price per launch or per landing is published; ours is assumed.

| | Year 1 | Year 5 | Year 10 | Year 12 |
|---|---|---|---|---|
| Landings a year, imports 3% | 0.5 | 2.4 | **16** (5-78) | 35 |
| Imports 1% | 0.2 | 0.8 | 5 (2-24) | 11 |
| Imports 6% | 1 | 5 | 32 (10-147) | 69 |

| Ship | Launches per landing | Launches for 2,400 t / 770 t | $ million per t at the pole | $ billion to land 2,400 t / 770 t |
|---|---|---|---|---|
| **Stays on the Moon** | **7.9** (6.3-9.8) | 209 / 67 | 3.8 (2.2-6.6) | 9 / 3 |
| Comes back, propellant from Earth | 12.0 (9.6-14.8) | 316 / 101 | 4.7 (2.3-9.0) | 11 / 3.6 |
| Comes back, oxygen made at the pole | 8.8 (7.0-10.9) | 230 / 75 | 3.5 (1.7-6.5) | 8 / 2.7 |

**Against the rule set beforehand** (over 100 landings a year within ten years): **not met**, 7% of draws at 3% imports and 16% at 6%.

**What follows**
- **The small first factory of A-069 looks better now.** It missed its rule on tonnes, but saves about 140 launches for some 4.4 years.
- **Landing is the small part of the cost.** Building lunar machines costs $23,000-61,000 per kg in the source we use (Metzger 2023). At $40,000 the 2,400 t cost some $96 billion, 770 t some $31 billion. No price in volume is known.
- **A ship that stays is worth its steel:** about 1.1 t per tonne of cargo. If that is stainless steel, as Starship is built today, it brings chromium and nickel, two things the Moon hardly gives.
- **The pole fills up in about nine years** (6.5-11.7 from one factory to 30). After that the supply goes to the plains.

| What could make this wrong | |
|---|---|
| 100 t per landing | from the maker, not flown; one-way or not is not said |
| 6 to 22 launches per landing in public estimates | ours come from the rocket equation with 100-200 t per tanker |
| Growth over ten years | the range is a factor of 15 between P10 and P90 |
| Crew, spare ships, failed landings | not counted |

By hand: 23 landings a year, 9 to 14 launches each. Run: 16 and 8.

**Sources.** Opened through a reader: Wikipedia on [Starship HLS](https://en.wikipedia.org/wiki/Starship_HLS) (100 t to the surface; 4 to 14 tankers; NASA "in the high teens") and on [Starship](https://en.wikipedia.org/wiki/SpaceX_Starship_(spacecraft)) (1,500 t of propellant, 85-100 t empty, 380 s). Clearance for 69 launches a year: `material-demand`.

## Design (27 December 2026, before the first run)

Seen before writing this: search results on Starship for NASA's landings, 6 to 22 launches per landing, some 1,200 t of propellant. No source for the payload of a cargo flight.

**Decision it informs.** The first factory stands at a pole. Nothing in the plan lands it or its parts.

**Method.** Tonnes: a first factory of 2,400 t, or one of 500 t that grows (A-069), then imports of 1, 3 or 6% of all machinery made (A-072), growing with the start-up times of A-070. Landings: payload of 50 to 150 t, assumed. Launches per landing from the rocket equation, for a ship that stays on the Moon, one that returns with propellant from Earth, and one that returns with oxygen made at the pole. Dollars from a price per launch (assumed range) and the ship.

**Quantity.** Landings and launches a year, by year; dollars per tonne at the pole and in all.

**Criterion, set in the roadmap.** More than about 100 landings a year within ten years: the pole is no easy start.

**By hand.** After ten years some 60 times 2,400 t, growing 40% a year with 11% wear: 3% of 75,000 t a year is 2,300 t, 23 landings. Not met. But at 9 to 14 launches a landing that is 200 to 300 launches a year, and the first factory alone takes 24 landings or some 270 launches, against 69 a year cleared today.

## Files

`publications/scripts/moon_growth_model.py`, `run_twelfth_batch.py landers`, `tests/test_twelfth_batch.py`; `results.json`.
