# A-017: does film wear depend enough on distance to carry the bet on 0.81 AU?

Questions rq-1-1, rq-2-2, rq-1-9; issues CI-39 and CI-71; finding P2-F03. Screening model with a literature search.

## Design (2026-12-25, written after the search and before the code)

**Decision.** Does the swarm stay at the proposed 0.81 AU, and does it need a film test first?

**What would change it**
- wear that hardly depends on distance: at 0.81 AU film lasts less than 1.11 times as long as at 0.70 AU (tie in A-037, `life_to_tie`);
- film that lasts so long at 0.70 AU that wear no longer matters (A-037: about 50 years);
- a test that cannot tell the two orbits apart in a feasible time.

**Quantities.** (1) Sun hours, ultraviolet, vacuum ultraviolet, protons, temperature and heat cycles at 0.65, 0.70, 0.81 and 1.0 AU over
10 and 25 years. (2) Life at 0.81 against 0.70 AU, for each way of wearing out apart and for mixes. (3) Cost per MWh and collectors built
a year from `swarm_orbit_model.compare`, same draws at both distances. (4) Standard error of the test, from its own design matrix.

**Equal terms.** Same film, prices, draws and definition of life at both distances. Wear that ignores distance counts at both.

**Left out, and the direction.** Dust and arcing rise towards the Sun (favours 0.81). Better covers can remove ultraviolet wear at both
distances (favours 0.70). Ageing of the emitter lasers is counted with the film (unknown).

**Hand calculation**
- Light is 1.339 times stronger at 0.70 than at 0.81 AU. With 375 against 345 K, an activation energy of 0.25 eV adds a factor 1.96 and 0.6 eV a factor 5.
- Light with p = 0.9 and 0.25 eV: life at 0.81 is 1.30 x 1.96 = 2.5 times that at 0.70. Light alone, no heat: 1.16 (p = 0.5) to 1.34. Protons, r^-2: 1.34.
- 30% of the wear independent of distance, the rest split evenly over light, heat and protons: about 1.6.
- With that mix the tie (1.11) needs about 80% of the wear to ignore distance.
- Damage that heals with 1.1 eV (CIGS): if 400 K heals it in half an hour, 345 K takes about 4 days. Both are short against years, so it drops out at both.
