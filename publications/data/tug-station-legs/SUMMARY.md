# Do the best asteroids for the tugs hold up when every leg starts at the station? (A-064; rq-0-52, rq-0-89)

**Answer.** **Yes. With every leg solved from the station itself, the middle value of all four asteroids is under five years per delivery**, and the bet of five years with about 25 tugs stands. Apophis is the best: one delivery every 4.0 years, or 4.5 with the Moon's own pull added. 401954 may go over five with that pull.
**But the easiest asteroid is the wrong kind.** Apophis looks like meteorites with about 4% metal by weight: 225 t of such rock holds about 9 t. No asteroid with much metal is known to be this easy to serve.

Screening study, one author, no outside reader.

| Asteroid | Years per delivery, middle of eight places (P10-P90) | A-046, losses at random | Worst place | First delivery, years after the start | Tugs for 1,150 t a year, two in reserve |
|---|---|---|---|---|---|
| **Apophis**, orbit after April 2029 | **4.0** (4.0-4.6) | 4.3 | 4.6 | 3.7 (3.7-4.9) | 23 (22-25) |
| 350523 | **4.4** (4.3-4.7) | 4.9 | 4.8 | 5.8 (5.0-6.0) | 25 (24-26) |
| 401954 | **4.7** (4.4-5.4) | 5.5 | 5.4 | 5.9 (4.9-6.1) | 26 (24-30) |
| 2025 VD24 | **4.8** (4.8-5.1) | 4.8 | 5.1 | 3.0 (2.5-3.8) | 27 (26-28) |

**Against the rule set beforehand** (the best asteroid over five years: the bet falls): Apophis is under five from all eight places. No place of any asteroid needs more than six. 2025 VD24 is over five from three of eight places, 401954 from two.

**One round trip in five years** closes from all eight places for all four asteroids, Apophis on its later orbit included. The count of rq-0-52 used the orbit of before April 2029.

**The hand calculation was wrong in sign.** It expected 0 to 0.4 years worse than A-046; three of four came out 0.3 to 0.8 better. The likely reason, not tested: random losses strike wide windows as often as narrow ones, while a real wide window mostly holds some leg that flies.

## What they are made of

| Asteroid | What is known | Metal by weight |
|---|---|---|
| Apophis | type Sq, resembles LL chondrites (Reddy and others 2018 give 89%) | about 4%, from the kind of meteorite, not measured |
| 350523 | type "Q", seen only in a search result; the abstract could not be opened | stony, probably little |
| 2025 VD24, 401954 | no type in the JPL database, none found elsewhere | unknown |

## What could make this wrong

| Attack | Result |
|---|---|
| The Moon's own pull, +135 m/s on every leg | Apophis 4.5 (4.0-4.6), under five from all eight places, 25 tugs. The others only where no new leg had to be solved: 350523 4.4 (three places), 2025 VD24 4.8 (two), **401954 5.4 (three places, two over five)** |
| The first delivery is left out | It comes 3 to 6 years after the start. In twenty years one tug makes 4 to 5 deliveries at Apophis, 4 at 2025 VD24, 3 to 4 at the other two. **Counted over the whole twenty years 401954 falls behind** |
| Few deliveries per schedule | The figures rest on two to four intervals each, all from the same start in 2033. They show the effect of the station's place, not that of the start |
| Only five legs tried per 30 days | Can only make a schedule slower |
| Always taking the trip that is home first | A second program looked for the longest chain of trips among the solved legs: the same number of deliveries in all 32 schedules |
| Solver gives up too early | No leg ran out of time. One leg in six flies (rq-0-52: one in four, on another choice of legs) |

**Left out:** wear, repairs, waiting at the station, a second start for every place, tugs that hinder each other at the dock.

**Changes to the design.** It asked for starts in 2031, 2033 and 2035. The start in 2033 was solved for all eight places; one in 2031 only for 2025 VD24 at one place (5.0 instead of 4.8), because most later trips are the same ones and it takes as long to solve. The start in 2035 was dropped.

**Bet unchanged:** five years per delivery from one station. **Revisit when** surveys leave no asteroid with metal under five years, or the pull of the Moon solved in full takes the best ones over it.

`legs/`: every leg solved. `results.json`: all figures. `python tug_station_legs.py` makes them again from the legs in seconds; `--run` solves the legs in about four hours.

## Design (27 December 2026, before the first run)

**Decision it informs.** The bet of five years per delivery with 24-25 tugs. A-046 did not solve the legs from the station: it struck out a third to a half of them at random. A run of bad months in a row would make the wait longer.

**Method.** Apophis (orbit after April 2029), 2025 VD24, 350523 and 401954. The station flies its halo orbit; eight places on it at the start (an eighth of its period apart) stand for not knowing its phase.
One tug goes back and forth and always takes the trip that is home first. Every leg the schedule wants is solved from the station itself, on its date, with the Moon where it is (`node_leg_direct.py`). A leg that fails is struck out and the schedule chooses again, until every leg flown has been solved. A leg that gets only part of its speed pays the rest with its thrusters, up to 5 km/s.
Starts in 2031, 2033 and 2035, twenty years each.

**Equal terms.** As A-046: 225 t, 1.5 MW, 60 days at the asteroid, no time at the station, 5 km/s per leg. The Moon's own pull (+135 m/s) is a variant.

**Quantity.** Years from first to last delivery over the deliveries after the first; middle over places and starts. Also: share of places from which one round trip closes in five years (this repeats the count of rq-0-52 for the later orbit of Apophis).

**Criterion, set in the roadmap.** The best asteroid needs more than five years per delivery: the bet of 24-25 tugs falls. Added: a single place of the station that needs more than six counts as a warning.

**By hand.** A-046 found 4.3, 4.8, 4.9 and 5.5 with random losses. Bad legs come in runs of about half a period of the station (three months) or of the Moon's node line. A miss at a wide window costs months, not a whole period. Expect the same figures, 0 to 0.4 years worse.

**Make-up.** Looked up in papers and the JPL database; metal by weight from the kind of meteorite the asteroid resembles.
