# Can a launcher at a lunar pole throw to the catcher? (A-014, second half; rq-1-25, rq-1-54)

> **28 December 2026 (A-089):** the three ways out are worked out. The launcher goes near the equator; no way at the pole passes. Shackleton's walls slope 30.5 degrees on average, 35 at most.

**Answer.** **No, not with a level track.** From within 5 degrees of a pole the track must rise 32 to 46 degrees to reach Earth-Moon L2. A level track works from the equator to about 20-30 degrees of latitude.
The plan has the launcher at a pole, the catcher at L2 and a level track. **The three do not go together.**

Screening study, one author, no outside reader. Moon on a circle, its equator in its orbital plane (in truth 6.7 degrees off).

| Latitude of the launcher | Rise of the track, flight of 1 day | 2 days | 3 days |
|---|---|---|---|
| 0 | **0** | **0** | **0** |
| 10 | 0 | 2.5 | 8 |
| 20 | 0 | 7 | 12 |
| 30 | 2 | 13 | 18 |
| 45 | 9 | 20 | 24 |
| 60 | 18 | 27 | 32 |
| 75 | 26 | 35 | 39 |
| **85** | **32** | **40** | **44** |
| **89** | **34** | **42** | **46** |
| Speed on arrival, m/s | about 630 | 240-290 | 150-260 |
| Miss per 1 cm/s of launch error, km | 3 | 11 | 24 |

Flights of 8 days need 33 to 37 degrees from the pole, and miss by 70 to 140 km per cm/s. Every rise is the least one found, so an upper bound.

**Why.** A throw at just over escape speed swings 146 to 166 degrees round the Moon before it is as far out as L2. Seen from the pole, L2 is 90 degrees round.

**Against the rule set beforehand:** **met.** Launcher or catcher has to move.

**Three ways out, none worked out yet**
1. **Launcher within some 20-30 degrees of the equator.** The factory at the pole is then 1,800 to 2,100 km away over the surface, and the launcher has nights of two weeks.
2. **A track up a slope of 32 degrees or more.** At 100 g it is 2.9 km long and climbs 1.6 km or more. Walls of large polar craters are about that steep and high (from memory, to be checked).
3. **Another catcher.** A level throw from one pole passes nearly over the other one, 64,500 km out, after 1.3-1.7 days, at 230-390 m/s. An orbit that lingers there exists: the near-rectilinear halo orbit, for which the lunar Gateway was planned. The catcher would be there for part of each turn only.

By hand: 160 degrees of swing, a rise of 35 degrees, level throws within 20 degrees of the equator. Run: 146-166, 32-46, 20-30.
**Second method:** the flat model of December gives the same throw from the equator within 5 km, and the formula for two bodies gives the swing within 4 degrees.

## Design (28 December 2026, before the first run)

Seen before writing this: the planar model of A-024's time, for a launcher on the equator, 2-8 days to Earth-Moon L2.

**Decision it informs.** The first factory stands at a lunar pole (A-074). The catcher is planned at Earth-Moon L2. Nobody has checked the two together.

**Method.** The same model in three dimensions (Moon on a circle, equator in its orbital plane, assumed). For each latitude of the launcher: is there a horizontal throw that reaches L2 in 2-14 days, and if not, how steep must the track be, at what speed, and how much does it miss per cm/s?

**Criterion.** A horizontal track within 5 degrees of the pole cannot reach the catcher: then either the launcher stands elsewhere, or the catcher does. Between them the plan has to choose, with the length of the haul over the surface beside it.

**By hand.** A throw at just over escape speed swings some 160 degrees round the Moon before it is as far as L2. From the pole L2 stands at 90. A track rising some 35 degrees takes the difference away; at 100 g that is 2.9 km of track and 1.7 km of height. So I expect: not from the pole with a level track, and yes from latitudes within some 20 degrees of the equator.

## Files

`publications/scripts/lunar_package_model.py`, `run_seventeenth_batch.py throw`, `tests/test_seventeenth_batch.py`; `results.json`.
