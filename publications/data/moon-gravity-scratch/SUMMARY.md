# Does the Moon's pull leave enough asteroids? (A-008; rq-0-52, rq-0-89; CI-30, CI-31)

**Answer.** **Yes, barely. With the Moon's pull counted in full, at least 26 asteroids can be served from one station within five years; the mark is 20.** Five of them are known to be poor in metal, so 21 are left. **Of those 21, 18 have never been measured.** The one with a known type holds about 9% metal, and two have a type that does not settle it.

Screening study, one author, no outside reader. These are single best trips. In regular service about 7 stay within five years (A-046, a rough estimate).

| Count | Asteroids | Not known to be poor in metal |
|---|---|---|
| Without the Moon | 32 | 27 |
| With the Moon, unsolved legs taken as free | 27 | 22 |
| **With the Moon, only legs that were solved** | **26** | **21** |
| The same before this study | 24 | 19 |

**What changed the count.** Four unsolved legs decided it. With the dates free, three of the four now join: 89136 (16 m/s extra), 2025 VD24 (26 m/s) and one leg of 2015 NA14 (797 m/s). The other leg of 2015 NA14 passes 8 km over the Moon, too low, so that asteroid stays out. Twelve more legs stayed unsolved in the check and were not tried again: even all of them together would not change the count.

**Five legs solved again, extra velocity in m/s**

| Asteroid | Leg | Check of November | Old dates, longer search | Dates free as well | Best |
|---|---|---|---|---|---|
| 2016 UP41 | to the asteroid | 30 | 80 | 80 | 30 |
| 2015 XA352 | back | 135 | 126 | 126 | 126 |
| 350523 | back | 222 | 232 | 232 | 222 |
| 341843 | to the asteroid | 346 | 194 | 194 | 194 |
| 2015 DP155 | back | 572 | 177 | 177 | 177 |

**The most expensive legs were badly searched, the cheap ones were not.** The two costliest legs fall from 346 to 194 and from 572 to 177 m/s; the other three change by less than 10. The middle of these five goes from 222 to 177 m/s. The five were picked across the whole range, so this is not the median of all legs. My estimate by hand, a saving of a third to a half, held for the costly legs only. None of the five searches reached its end within the time limit, so all these values are upper bounds, and freeing the dates was not tried to the full.

**Against the criterion:** the bet stands (21, mark 20). The margin is one asteroid.

| What could make this wrong | |
|---|---|
| Metal | 18 of the 21 are unmeasured. "Not known to be poor" is not "has metal" |
| Regular service | about 7 asteroids, not 26, if the same tug keeps going back |
| Model | the Moon on a circular path; the pull of the planets is left out; one orbit and one place of the station |
| Search | stopped at 300 s per stage; more time can only add asteroids or lower the cost |

**The bet.** Keep one station and five-year trips. Reconsider when a telescope finds that two of the 21 are poor in metal: then the count is under 20.

## Design (28 December 2026, before the first run)

Seen before writing this: the check of November (`../nea-trajectories/node-moon-gravity-halo-120-p0-c5-y5.json`) repaired 125 legs and solved 109; the Moon adds 135 m/s per leg (median), and 32 targets become 24 to 27. A-065: of the 58 reachable asteroids 46 have no usable type. A-046: about 7 stay within five years per delivery in regular service.

**Decision it informs.** The bet of one station and a five-year trip asks for 20 asteroids.

**What would change the plan.** Fewer than 24 targets after solving from scratch. Or fewer than 20 once asteroids known to be poor in metal are taken out.

**Method.** Five legs, at the 10th, 50th, 75th and 90th percentile of the extra velocity and the largest, solved two more ways: to convergence with the old dates, and with both dates free. Then the count again by kind of asteroid, unmeasured ones apart.

**Limits on the run.** 300 s per stage and three stages, where the script first allowed 9,000 s and five. A leg that stops at the limit is reported as stopped, and its value is an upper bound.

**Criterion.** The bet stands if the count without known poor asteroids is 20 or more. The unmeasured ones are given apart, because "not known to be poor" is not "has metal".

**By hand.** Every answer of the check is a path that works, so a better search can lower the 135 m/s but never raise it: the count cannot fall below 24. Dates free should save a third to a half of it, 70 to 90 m/s left. Twelve of 58 are measured, about ten of them poor or dark: of 24 to 27 some 4 to 5 go, so 19 to 23 remain, nearly all of them unmeasured. The mark of 20 is a close call.

**Not run: clouds, eclipses and the Sun in the way of the laser link (A-011), and the brief on the beam limit (A-016).** The swarm's laser route loses to the ground in every draw with none of these losses counted (A-023). Each of them can only make it worse, so no result here can change the plan. Both wait until the route comes back.

**Correction to the hand calculation, after the runs.** It says that the count cannot fall below 24. That holds for all asteroids; without the known poor ones the lowest was 19. Added after the design: the four unsolved legs that decide the count were solved with the dates free.

**Reproduce.** `run_moon_gravity_scratch.py --stage-seconds=300 --stages=3`, the same with `--targets="2015 NA14,2025 VD24,89136"` (each about half an hour or more on four cores), then `run_nineteenth_batch.py` (one second).
