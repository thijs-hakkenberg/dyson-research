# Do the best asteroids for the tugs hold up when every leg starts at the station? (A-064; rq-0-52, rq-0-89)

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
