# How far apart should a small swarm fly? (A-063; rq-2-30, rq-1-6)

**Answer.** Yes, a small swarm can give a dead collector enough time, and the rule is simple: **keep the units about 60 km apart from the first day, and let the swarm grow outward.** At 0.1% of the Sun that makes the rope 2.4 times as thick as our old rule and gives 100 days instead of 14.
The time depends only on the spacing, not on the size of the swarm.

Screening study, one author, no outside reader.

| Mean distance needed for | 30 days | 100 days | a year |
|---|---|---|---|
| dead, hangs still, aged 1% more than its neighbours | 37 km | **55 km** | 85 km |
| dead, hangs still, aged 2% more | 46 | **69** | 106 |
| dead and all push of sunlight gone | 171 | **255** | 392 |

| Share of the Sun | Old rule: distance, days (1% aged) | Rope for 100 days: tilt of the outer orbit | Slow travel of the middle unit to its place |
|---|---|---|---|
| 0.01% | 13 km, 1.4 days | 0.0014 | 0.3 years |
| **0.1%** | 28 km, 14 days | **0.0045** | **0.9 years** |
| 1% | 61 km, 138 days | 0.017 | 3.2 years |

- **It costs travel time, not machinery.** At 0.1% the middle unit spends most of a year moving out to its orbit. Wider spacing also wastes less light: about an eighth is lost to shade instead of a third.
- **At 1% the price is over the three years we allowed**, slightly.
- **It does not save a unit that loses all push.** That needs 255 km, and the travel at 0.1% grows from one year to eight. So the boom and the damper (A-057, A-060) stay necessary, and a unit that tumbles must still be fetched within about two days.
- **Phase 2 has no problem here.** 100,000 units are 7,600 km apart on one line.

**Against the rule set beforehand:** 100 days at 0.1% is possible, for 0.9 years of travel (1.2 with 2% ageing): passes.

**Bet: 60 to 70 km between units at every size, growth outward only.** **Revisit when** films are shown to age apart by more than 2%, or the force of a collector across its path is less than a third of its push.

## Design (27 December 2026, before the first run)

**Decision it informs.** A-060: at 0.1% of the Sun a dead collector has a tenth of the time it has at 1%, because our rule packs a small swarm into a thinner rope. Shape and size of the rope for the first units, which cannot easily be changed later.

**Method.** The rope of A-045: same units, thicker rope. For 0.001% to 1% of the Sun: days a dead unit may stay, against the thickness (tilt 0.0005 to 0.05). Cases: a unit that hangs still but aged 1% or 2% more than its neighbours; one that lost all push. Collector of 11.7 t.
The rule of days is that of A-045. Checked by counting real passes: units placed at random in the rope, a dead one flown through them.

**What it costs.** Speed and time to reach the outer orbits with sunlight; speed between neighbours; the closest approach to Venus and what the planets do to the rope; light gained by less shade.

**Criterion, set in the roadmap.** No spacing at 0.1% of the Sun gives a dead unit 100 days: small swarms need crews that fetch dead units at once. Added: the price must stay under three years of slow travel per unit.

**By hand.** With the thickness of the 1% rope (tilt 0.02) from the start, the density at 0.1% is a tenth, so a dead unit has ten times the 140 days, not a tenth. The outer orbits need 0.02 x 33 km/s = 0.66 km/s. With 9 um/s2 at a slant perhaps 3: seven years at the edge, about half on average. That is the real price.

Hand figures: ten times 140 days at the full thickness, run 2,240 days at a tilt of 0.02 (more, because the rope is also thicker than the old one). Seven years to the edge, run 5.7.

## Checks

Second method: a dead unit flown on its new ellipse, in a frame in which the working units stand still, and the length of its path counted. It gives 1.1 to 1.3 times the days of the rule. For a unit that swings far out of a thin rope the rule is 1.8 times too strict.
That the days follow the cube of the distance alone was tested from 0.001% to 1%.

**Assumed:** 5% of units fail a year, 1 hit in 10,000 a year allowed (A-045); a sideways force of 8.7 um/s2, scaled from a heavier unit (A-037). Travel is a simple estimate and was not flown.

## Files

`publications/scripts/small_swarm_model.py`, `run_eighth_batch.py`, `tests/test_eighth_batch.py`; `results.json`. Uses `ring_shape_model.py` (A-045).
