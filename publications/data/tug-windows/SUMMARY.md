# Tugs in regular service: how often does one deliver? (A-046)

Questions: rq-0-52, rq-0-89. Issues CI-89, CI-90. Item bom-0-4. Screening model. Follows `../water-trips/SUMMARY.md`.

## Design (written 2026-12-26, before the model code)

**Decision it informs.** Whether the Phase 0 fleet stays at 24-25 tugs with five-year cycles, one station and one asteroid at a time.

**What would change the plan.** More than six years per delivery under the best policy: the fleet grows by about half, or targets are
served in turn. Or a dense search that comes back near 4.3 years: then the doubt is withdrawn.

**Quantities.** (1) Years per delivery of one tug over 30 years, from legs solved on a dense grid of real dates. (2) Fleet for the
Phase 0 rate of 1,000-1,300 t a year, with the plan's reserve. (3) Time of the first delivery and tonnes delivered in runs of 6.25, 10 and 20 years.
(4) Cost, from the prices already in `phase0_chain_model.py`.

**Equal terms.** One payload (225 t), one tug (1.5 MW, 2,500 s, 54 t dry), 60 days at the asteroid, no time at the node, 5 km/s per leg: the terms of the
chain model. The time for unloading and the 135 m/s for the Moon's gravity are added to every option or to none. An interval is counted from
delivery to delivery, the first delivery separately. The best single cycle is taken from the same dense legs as the schedule.

**Targets.** The ten that the plan itself ranks best: they close from the most station places, then have the shortest cycle, and are not known to lack
metal. All 58 targets of the five-year bet get a cheaper search, to see whether another ten would do better in regular service.

**Schedules.** With one tug the state is only where it is and when, and waiting is allowed, so arriving earlier is never worse. The earliest return
is then the best schedule for one target; dynamic programming over all leg dates must give the same count, and does the choice between
targets. "Greedy" means: take the next leg that leaves.

**Left out.** Failures during a leg, the Moon's gravity in full, the direct solve of each node leg (both lengthen the wait); Earth flybys, tugs with other thrust,
arrival at a fast flyby instead of a rendezvous (would shorten it).

**Hand calculation.**

- *Windows.* A target with period P years meets the Earth in the same relative place every S = 1/|1 - 1/P| years. The ten have S of 2.5 to 3.6 years (six of
  them), 4.6 (one) and above 6 (two, Apophis and 2000 EA14, and one of 3.3 with a round trip that just misses).
- *A round trip of 4.3 years does not fit in one S of 3.* The tug misses the next window and takes the one after: 2 S = 5.0 to 7.3 years. With S = 4.6 it fits:
  one delivery every 4.6 years. With S of 8 the windows are wide but rare: two trips in 8 years at best, one at worst.
- *So expect* 5 to 7 years for one target, with 2 S as the rule, and a dense search changes this only where the grid missed a leg that makes
  the trip shorter than one S.
- *Two or more targets.* The wait at the node goes away, the wait at the asteroid does not. Expect about the single cycle, 4 to 4.5 years.
- *Fleet.* 1,150 t a year / 225 t = 5.1 loads a year. At 4.4 years: 22.5, so 23 + 2 = 25 tugs. At 6.2 years: 32 + 2 = 34. At 6.7: 35 + 2 = 37.
- *A short run.* In 6.25 years, with 1-2 years to start the plant and about 2 years for the way home, only 2.7 years of product arrive: 14 loads.
  No tug needs a second trip for that. The longer interval should therefore hardly matter in a 6.25-year run, and fully in 10 and 20 years.
