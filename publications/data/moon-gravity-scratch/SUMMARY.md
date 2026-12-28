# Does the Moon's pull leave enough asteroids? (A-008; rq-0-52, rq-0-89; CI-30, CI-31)

## Design (28 December 2026, before the first run)

Seen before writing this: the check of November (`../nea-trajectories/node-moon-gravity-halo-120-p0-c5-y5.json`) repaired 125 legs and solved 109; the Moon adds 135 m/s per leg (median), and 32 targets become 24 to 27. A-065: of the 58 reachable asteroids 46 have no usable type. A-046: about 7 stay within five years per delivery in regular service.

**Decision it informs.** The bet of one station and a five-year trip asks for 20 asteroids.

**What would change the plan.** Fewer than 24 targets after solving from scratch. Or fewer than 20 once asteroids known to be poor in metal are taken out.

**Method.** Five legs, at the 10th, 50th, 75th and 90th percentile of the extra velocity and the largest, solved two more ways: to convergence with the old dates, and with both dates free. Then the count again by kind of asteroid, unmeasured ones apart.

**Limits on the run.** 300 s per stage and three stages, where the script first allowed 9,000 s and five. A leg that stops at the limit is reported as stopped, and its value is an upper bound.

**Criterion.** The bet stands if the count without known poor asteroids is 20 or more. The unmeasured ones are given apart, because "not known to be poor" is not "has metal".

**By hand.** Every answer of the check is a path that works, so a better search can lower the 135 m/s but never raise it: the count cannot fall below 24. Dates free should save a third to a half of it, 70 to 90 m/s left. Twelve of 58 are measured, about ten of them poor or dark: of 24 to 27 some 4 to 5 go, so 19 to 23 remain, nearly all of them unmeasured. The mark of 20 is a close call.

**Not run: clouds, eclipses and the Sun in the way of the laser link (A-011), and the brief on the beam limit (A-016).** The swarm's laser route loses to the ground in every draw with none of these losses counted (A-023). Each of them can only make it worse, so no result here can change the plan. Both wait until the route comes back.
