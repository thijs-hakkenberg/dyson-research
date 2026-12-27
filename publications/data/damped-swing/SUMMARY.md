# Does the swing of a dead collector die out? (A-060; rq-2-30, rq-1-41)

**Answer.** Yes. A **soft hinge with a damper where the boom meets the film** takes the swing out in one to two days, without power and with no added weight worth counting on paper. In a swarm of 1% of the Sun a unit that fails at 80 degrees uses 15% of the harm it may do.
**Uneven ageing is now the limit, not the swing:** a film that takes 2% more push at one edge than at the other hangs 14 degrees crooked for good. A boom of 50 m brings that to 6.

Screening study, one author, no outside reader.

| Fails at | Time to stay within 10 degrees | Share of the allowed harm (1% of the Sun) |
|---|---|---|
| 30 degrees | 0.6 days | 2% |
| 60 degrees | 1.0 | 7% |
| 80 degrees | 1.1 | 15% |
| 89 degrees, nearly edge-on | 1.3 | 29% |
| turning once in 12 hours | 1.6 | 37% |
| turning once in 9 hours | 2.0 | 50% |
| turning once in 5 hours | still caught, after five turns | 94% |

- **It also catches units that fail while turning,** which the boom alone lost at one turn in 8 hours.
- **The damper need not be exact.** At three times too weak or too strong it still works; at ten times it takes 5 to 7 days.
- **Edge-on and facing the Sun can live together.** A computer holds the unit edge-on; when it dies, the unit falls back by itself in little more than a day. Exactly edge-on nothing turns it, so the safe state should be a few degrees off. This answers the clash in CI-102 on paper.

| Boom, hinge | Damping | Tilt at 1% / 2% / 5% uneven push, edge to edge |
|---|---|---|
| 20 m, soft | 0.20 | 7 / 14 / 35 degrees |
| 20 m, three times stiffer | 0.08 | 5 / 9 / 23 |
| 50 m, soft | 0.19 | 3 / 6 / 14 |
| **50 m, three times stiffer** | 0.07 | 2 / 4 / 9 |

A standing tilt of 5 degrees leaves 360 days, 10 degrees 91, 20 degrees 23.

**The early swarm is the hard case.** A small swarm packs its rope closer, and a dead unit has less room. At 0.1% of the Sun a unit that fails at 80 degrees has used all of its allowance by the time it hangs still, and one that ages 1% more than its neighbours must go within 14 days instead of 140. A small swarm has room to spare, so it should fly wider than the rule asks.

**What it asks of the film.** The frame must resist rocking against its hub with at least 1 N m per radian, about the pull of the boom itself; at a third of that the damping takes five times as long. A bare film without a frame has none. The design has no figure for it.

**Against the rule set beforehand:** damped within days, under half of the allowance up to 80 degrees at 1% of the Sun, weight under 1%: passes. At 0.1% of the Sun it fails without wider spacing.

## Design (written before the first run)

**Question.** Can something without power damp the swing found in A-057, before the unit does harm? What if the film ages unevenly, or bends?

**Method.** Film and boom as two bodies with a soft hinge and a damper between them. The light pushes on the film along its own direction; the bus hangs from it on the sunward side. Flown step by step from 30 to 89 degrees.
The harm is added up along the way: at each moment one over the days allowed at that loss of push (A-045, 1% of the Sun). One means the allowance is used.
Uneven ageing moves the point where the light pushes. Bending: the outer film as a third body on a spring; which stiffness is needed.

**Criterion, set in the roadmap.** No damping within a year: dead units must be collected within weeks. Added: from any start up to 80 degrees less than half of the allowance is used; the damper weighs under 1% of the unit.

**By hand.** The pull on the bus gives the boom a stiffness of 0.35 N x 0.13 x 20 m = 0.9 N m. A hinge as stiff as that, with a damper, loses at best 0.35 of the energy measure, a damping of 0.18: the swing falls by a factor e in about 13 hours.
If one side of the film takes 1% more push than the other, the push moves 0.3 m off centre against 2.6 m: a standing tilt of 7 degrees.

Hand calculation: damping 0.18 and 13 hours; run 0.20 and 11 hours. The hand figure of 7 degrees for uneven ageing took 1% between two halves; the table counts from edge to edge and includes the hinge giving way.

**Repaired before publishing:** a time step that was too coarse for the strongest damper; the tilt formula left out the hinge, half of the answer; the harm in a small swarm was added up with the wrong slope.

## Checks

A very stiff hinge gives back the swing of A-057. The flown decay agrees with the roots of the linear equations. A flown film with uneven push settles at the tilt of the formula, within 6%. Without a damper it keeps swinging.

## Files

`publications/scripts/damped_swing_model.py`, `run_seventh_batch.py`, `tests/test_seventh_batch.py`; `results.json`. The hinge: 0.9 N m per radian and about 10,000 N m s for 20 m; no part was chosen and no temperature worked out.
