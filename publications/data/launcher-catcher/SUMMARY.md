# Which launcher and which catcher fit together? (A-089; rq-1-25, rq-2-34; CI-109)

**Answer.** **Put the launcher near the equator. At the pole nothing passes the rule.** A single level track at a pole can reach a catcher in the Gateway's halo orbit for 5% of the time. A track up a crater wall misses the slope or the arrival speed.
**If the factory has to feed a launcher, it belongs on the plains near the equator, with a reactor for the night.** By an earlier study it copies itself there as fast as at the pole (0.71 against 0.64 kg per kg a year, A-061). Without a launcher the pole stays the proposal.

Screening study, one author, no outside reader.

| Way | Open | Slope of the track | Arrival, m/s | Passes |
|---|---|---|---|---|
| **Near the equator, catcher at L2** | all the time | level | 150-240 (2-3 days) | **yes** |
| Pole, catcher at L2, flight of 1 day | all the time | 34 degrees | 630 | no |
| Pole, catcher at L2, 0.7 day | all | 29 | 960 | no |
| Pole, level, catcher in the halo orbit, package corrects 50 m/s | **5%** (7 hours in 6.6 days) | level | about 90-250 in the opening | no |
| The same, 200 m/s | 18% | level | | no |
| The same, 12 tracks, 50 m/s each | 34% | level | up to 430 | no |

**Against the rule set beforehand** (open half of the time, at most 430 m/s, at most 30 degrees): no way at the pole passes. Even without limit on the heading the halo orbit is within reach at 430 m/s for 65% of the time only.

**A crater wall comes close.** The walls of Shackleton, at the south pole, slope 30.5 degrees on average and 35 at most ([Zuber and others 2012](https://ntrs.nasa.gov/api/citations/20120013758/downloads/20120013758.pdf), opened). A flight of a day needs 34. It would have to face the right way, and the catcher would have to take 630 m/s, 1.5 times the most we have designed for. Not ruled out for good, but not a plan.

**Hauling from the pole** to a launcher near the equator: some 2,900 km of road, 106 trucks (60-200) of together 1,300 t (770-2,100) and 0.7 MW for 17,500 t a year. That is half a factory's weight in trucks. All inputs assumed.

| What could make this wrong | |
|---|---|
| The solver may miss throws | more openings at the pole; at a slope of 10 degrees it found 14 points of 40, 7% of the time |
| Another halo orbit, larger or tilted | not searched |
| A track that can be turned to another heading | not studied; it would be 3 km long |
| The reactor for the night | 100 kg per kW, from A-061; without one the plains lose to the pole (0.58) |

By hand: 5% open, 34 degrees at one day. Run: 5% and 34.
**Second method:** the model with the Sun's pull (A-014) gives the same level throw within 2%; the halo orbit has the published 6.56 days and 71,000 km.

## Design (28 December 2026, before the first run)

Seen before writing this: A-014 (from a pole the track must rise 32-46 degrees to reach L2); the halo orbit planned for the Gateway runs from about 3,500 to 71,000 km in 6.5 days; Shackleton is 21 km wide and about 4 km deep.

**Decision it informs.** The first factory stands at a pole. If the launcher cannot, one of the two moves, or the cargo is hauled.

**Ways compared, 17,500 t a year (20 throws of 100 kg an hour).**
1. Launcher near the equator, catcher at L2, cargo hauled from the pole or made on the spot.
2. Launcher at the pole on a slope, catcher at L2.
3. Level launcher at the pole, catcher in the halo orbit that passes high over the other pole.

**Method.** Earth and Moon as two bodies in the turning frame, halo orbit found by correction. For way 3, at each point of the orbit: is there a level throw that meets the catcher, with which heading, speed and arrival? A track has one heading, so the share of time it is open is what a correction of at most 50 m/s by the package allows. Way 2: least rise for flights of 0.5-2 days. Way 1: number and mass of trucks by hand formula.

**Criterion.** A way at the pole counts if it is open for at least half of the time, arrives at 430 m/s or less, and needs a slope of at most 30 degrees. If none does: the launcher goes near the equator, and the factory's place depends on what it has to throw.

**By hand.** Way 3: near its top the catcher moves at some 100 m/s; 50 m/s of correction turns a throw by 1.2 degrees or 1,300 km out there: 7 hours of 6.5 days, 5%. Way 2: 34 degrees at one day, some 30 at half a day and nearly 1 km/s on arrival. So I expect neither, and the equator.

## Files

`publications/scripts/launcher_catcher_model.py`, `run_eighteenth_batch.py`, `tests/test_eighteenth_batch.py`; `results.json`.
