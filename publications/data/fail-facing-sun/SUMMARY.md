# Can a dead collector keep facing the Sun, and what does a rope of orbits need? (A-057; rq-2-30, rq-1-41, CI-102)

**Answer.** Yes, on paper. With the bus on a **20 m boom on the sunward side** a dead collector turns to the Sun by itself, like a weather vane, for about 0.1% more mass. It works if the unit was turning slower than about once in 8 hours when it failed.
Fewer than one turn in about 50 hours is needed to have 100 days and more before it must be collected. And the force to hold a rope of orbits is small: about a fifth of what a collector has.

Screening study, one author, no outside reader. The film is a stiff flat disc here; a real one bends.

| Boom | Slowest turn it still catches | One swing takes |
|---|---|---|
| 10 m | 12 hours | 17 hours |
| **20 m** | 8.4 hours | 12 hours |
| 50 m | 5.5 hours | 7.7 hours |

| Swing left over | Push lost | Speed through the neighbours | Days until it must be gone, at 1% of the Sun |
|---|---|---|---|
| 5 degrees | 0.2% | 0.3 m/s | 730 |
| 10 degrees | 0.8% | 1.2 m/s | 180 |
| 20 degrees | 3% | 4.6 m/s | 46 |
| 30 degrees | 7% | 11 m/s | 20 |
| tumbling, or edge-on | 100% | 150 m/s | **1.4** (3.7 with laser sheet) |

- **A working unit turns once in 0.7 years**, so one that simply stops working passes easily. One that fails in the middle of a turn, or is struck, does not.
- **Something must take the swing out.** Without friction it swings forever. A passive damper was not sized.
- **Ageing sets a floor.** A dead unit whose film takes 1% less push than its neighbours' drifts through them at 1.5 m/s: 140 days. At 2% it is 69.
- **Against the rule set beforehand:** it catches one turn in 10 hours with a boom under 50 m and under 5% mass: passes. 100 days at 1%: passes only if the swing is below about 14 degrees and ageing differs by less than about 1.4%. **Half a pass.**

**Force to hold place in the rope**, collector without sheet: 5% difference in push between units takes 1.5 um/s2, a wrong angle of 1 degree 0.5, the slow slide by the planets practically nothing (5e-13 m/s2). Together a fifth of the 8.9 um/s2 a light collector can make. The rule was a third: passes. The authority is scaled from the heavier collector and was not worked out again.

**The clash with the plan.** The safe state in the plan is edge-on. That is right for a cluster fault that is mended within hours and wrong for a unit that stays dead: edge-on loses all of the push. Proposed: edge-on held by a working computer, facing the Sun as the state it falls into without one.

## Design (26 December 2026, before the first run)

**Decision it informs.** A-045: a dead unit that loses the push of sunlight must be gone within about 3 days in a swarm of 1% of the Sun. The plan's safe state is edge-on, which does just that.

**Idea.** Put the heavy bus on a boom on the sunward side of the film. Sunlight pushes on the film behind the centre of mass, so the unit turns to the Sun like a weather vane, without power.

**Quantities.** (1) Turning force and the fastest spin it can catch, for the collector without sheet. (2) What is left of the push when it swings: loss of push against size of the swing. (3) Speed through the rope and days until it must be gone, against the loss of push.
(4) Force to hold place in the rope: unequal ageing of film, errors, drift by planets, against 3.3 um/s2.

**What counts as what.** Works if it catches the spin a unit has when it fails (assumed: up to one turn in 10 hours) with a boom of at most 50 m and 5% extra mass, and leaves at least 100 days at 1% of the Sun. The rope holds if the force needed stays below a third of what there is.

**Hand calculation.** Sunlight 0.35 N on 50,000 m2. Bus of 1.5 t on a 30 m boom moves the centre of mass 3.8 m. Swing time about 10 hours; it catches spins slower than one turn in about 7 hours. A swing of 30 degrees costs about 13% of the push: 8 m/s instead of 64, some 25 days. Damping decides.
Ageing 1% apart: 0.6 m/s, about 300 days.

Hand calculation: 0.35 N, 3.8 m, 10 hours, 13% and 25 days for 30 degrees; run 0.35 N, 3.9 m, 9.8 hours, 7% and 20 days (the hand figure used the square of the cosine, and the old speed for a heavier unit).

## Checks

The limit of what it catches was flown step by step: 3% below it is caught, 3% above it tumbles. The push lost in a small swing agrees with the formula, angle squared over 4, within 5%.

## Files

`publications/scripts/sun_facing_model.py`, `run_sixth_batch.py`, `tests/test_sixth_batch.py`; `results.json`. Uses `ring_shape_model.py` (A-045).
