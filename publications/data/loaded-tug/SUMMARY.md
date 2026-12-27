# What can a tug carry out to an asteroid? (A-073; rq-0-89, rq-0-52)

**Answer.** **Our tug can carry far more out than the 10 t we gave it: 100 t with hardly any delay, 225 t with 0.1 to 1.7 years more per round trip.** The engine is strong enough; it only needs more propellant.
With that, and with imports of 3% instead of 6%, a factory at a metal-rich asteroid beats the pole on paper (8.3 against 11.0 years). It would take 25 tugs that all serve that one asteroid, and no such asteroid is known.

Screening study, one author, no outside reader.

| Years per round trip, 20 years from 2033 | 10 t out, 225 home | **100 t out, 225 home** | 225 out, empty home | 225 both ways |
|---|---|---|---|---|
| Start mass, t | 175 | 256 | 350 | 407 |
| Apophis | 4.0 | **4.0** | 4.4 | 4.7 |
| 350523 | 4.3 | **4.3** | 4.4 | 4.4 |
| 401954 | 4.3 | **4.3** | 6.0 | 6.0 |
| 2025 VD24 | 3.9 | **4.8** | 4.9 | 4.8 |

| Years from 2,400 t to 64 times that at an H asteroid; in brackets, how often faster than the pole | Imports 6% (pole 10.7) | 3%, classes A and B of A-072 (11.0) | 1%, class A (11.2) |
|---|---|---|---|
| 25 tugs with 10 t | never | never | 33.6 (0%) |
| 25 tugs with 100 t | 20.7 (3%) | **11.5** (40%) | 8.2 (96%) |
| 25 tugs with 225 t | 11.1 (44%) | **8.3** (91%) | 8.2 (96%) |

**Against the rule set beforehand** (100 t or more, at most half a year extra): **met for three of the four asteroids**, not for 2025 VD24 (0.8 years). "Back in the race" also asks for enough supply: not at 6% imports, level at 3% with 100 t, ahead at 3% with 225 t.

**What follows**
- **The first factory still goes to the pole.** The trip takes one to three years, which eats most of a lead of 2.7. No asteroid with much metal is known in reach, and the parts list has 14 tugs, not 25.
- **A tug that brings products home can take 100 t out for nothing but propellant.**
- Delivering 225 t and flying home empty costs 0.32 t of propellant per tonne.

| What could make this wrong | |
|---|---|
| Legs may start from any place of the station's orbit | with the station's real place A-064 found 4.0 to 4.8 years at 10 t; not repeated here |
| Departures every 20 days, one start year | a finer grid can only help |
| Pull of the Moon | left out, for all loads alike |
| Tanks for 128 t of propellant instead of 84 | not designed |
| Price per tonne | not worked out; the register asked for it |

By hand: 100 t hardly a difference, legs drop out at 407 t; level with the pole at a third of the imports. Run: the same, and better than level.

## Design (27 December 2026, before the first run)

**Decision it informs.** Tugs were computed with 10 t of cargo on the way out (CI-107). A factory at an asteroid needs 50 full loads of 225 t a window, or fewer if it imports less (A-068, A-072).

**Method.** Outbound legs of Apophis, 2025 VD24, 350523 and 401954 solved again on the dense grid (every 20 days, departures 2030-2050) at higher start masses, same engine (1.5 MW, 2,500 s) and same way past the Moon: 175 t as before; 256 t (100 t of cargo and propellant to bring 225 t home); 350 t (225 t out, empty home); 407 t (225 t both ways).
Homeward legs as they were. Schedules as in A-046, legs of any place of the station.

**Equal terms.** 5 km/s per leg, 60 days at the asteroid, 20 years from 2033.

**Quantities.** Years per round trip by cargo; tonnes out per tug a year; loads per window for 25 tugs; propellant per tonne of cargo.

**Criterion, set in the roadmap.** 100 t or more per trip within the present fleet, at no more than half a year extra per round trip: the asteroid is back in the race. "Back" still needs A-068 to be met: with 25 tugs at that cargo and the imports of A-072.

**By hand.** Homeward legs fly at 330 t start mass, so 350 t should fly out too, a little more seldom. 407 t lowers the push by a fifth against 330: legs under 400 days drop out. Cargo of 100 t: hardly a difference. 25 tugs x 100 t = 2,500 t a window, 11 full loads: by A-068 far too little at 6% imports (23 years), and at 2% about like 33 loads at 6%: level with the pole or a little better.

## Files

`publications/scripts/run_loaded_tug.py legs` (6 processes, 5 minutes), `run_eleventh_batch.py tug`, `tests/test_eleventh_batch.py`; legs per asteroid and start mass, `results.json`.
