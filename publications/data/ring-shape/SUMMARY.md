# One flat ring, a thick ring that never crosses itself, or crossing orbits? (A-045; rq-2-30, rq-1-19, CI-78, CI-61)

**Answer.** One flat ring is enough for everything in the plan: 100,000 collectors use 0.3% of a single line of units 25 km apart. And there is a shape that grows far beyond it **without any orbit crossing another: a rope**. It holds up to about 1% of the Sun in our runs.
So A-050 was wrong to say that 1% cannot avoid crossings. The rope does not solve dead units: one that tumbles loses the push of sunlight, leaves its path and cuts through the rope at about 64 m/s.

Screening study, one author, no outside reader.

| Share of the Sun | Units | Shape | Half thickness of the rope | Mean distance |
|---|---|---|---|---|
| Phase 2, 100,000 units | 1e5 | one line | - | 7,600 km |
| - | 3.0e7 | one line, full at 25 km | - | 25 km |
| 0.01% | 5.5e14 | rope | 23,000 km | 13 km |
| 0.1% | 5.5e15 | rope | 230,000 km | 28 km |
| 1% | 5.5e16 | rope | 2.3 million km (1.1 degrees) | 61 km |

(One unit in the way of a ray through the middle, on average; a third of the light on the film is lost to shade. With half as much covering 18%.)

**How the rope works.** All units have the same orbit time. Each has a slightly stretched and slightly tilted orbit, and the two are tied: the tilt equals the stretch, and the point nearest the Sun lies at the same angle from the line of tilt for all.
The bundle then turns once per orbit like a rope, and the paths keep their distance. Satellite groups in Earth orbit use the same trick for a handful of units.

| Tilt and stretch | Closest two paths come, over design distance | The same after 25 years with Venus, Earth and Jupiter |
|---|---|---|
| 0.01 | 0.99 | 0.98 |
| 0.02 (about 1% of the Sun) | 0.98 | 0.97 |
| 0.05 | 0.94 | 0.89 |
| 0.1 | 0.88 | not run |
| 0.3 | 0.64 | not run |

After 100 years it is 0.96 at 0.01 and 0.91 at 0.03. The criterion was one half. Neighbours pass each other at about 0.3 mm/s per km of distance: 2 cm/s at 61 km.

**What stays hard**
- **Units on the same path drift along it.** Distances along the path change by up to 3.5 times in 25 years against 1.8 on a still orbit. As in the flat ring, each unit must trim its place with sunlight. No force was worked out for the rope.
- **Dead units.** One that keeps facing the Sun stays on its path. One that tumbles is struck after about 4.5 years at 1% of the Sun, and after 0.7 years in thinner, denser ropes. To stay below 1 hit in 10,000 a year with 5% of units failing a year, it must be
  gone in **about 3 days at 1%, half a day below that**; on crossing orbits A-050 found 9 days at 1%. A collector without laser sheet is lighter, so sunlight pushes it 2.7 times harder and the time is shorter by about as much. The blow is mild for space, 64 m/s and not km/s, but tears film.
- So the rope trades hits at km/s between all units for hits at 64 m/s with dead ones. It needs **a unit that fails while facing the Sun, by its shape, without power**. That is the design question for growth.

**Crossing orbits are not dangerous at the size of Phase 2.** If 100,000 units flew on random orbits and nobody steered, one unit would be struck once in 4e12 years. The limit of 1 in 10,000 a year is reached near 4e13 units, 0.001% of the Sun.
Crossing orbits are therefore a matter of picture and of later growth, not of safety now. The film may show them if the text says what the plan builds.

**Bet.** One flat ring to 30 million units; a rope beyond. **Reconsider when** a force budget for the rope passes the 3.3 um/s2 a collector has; or units cannot be made to fail facing the Sun.

## Design (26 December 2026, written before the first run)

**Decision it informs.** Plan and safety studies use one flat ring; film and explorer draw many crossing orbits. And A-050 says that a swarm of 1% of the Sun cannot avoid crossings, so that a dead unit must be gone within nine days.

**Idea to test.** Units with the same orbit time never drift apart. Give each a small ellipse and a small tilt of the same size, a quarter turn apart, and the whole bundle turns once per orbit around the central circle like a rope.
In the linear theory of close orbits this is one linear map of a fixed pattern, so no two units ever meet, however thick the rope. Known for small satellite groups; the question is whether it holds at a million km.

**Quantities.** (1) Units in one line, one flat sheet, one rope at 25 km. (2) Smallest distance between neighbours over an orbit, as a share of the design distance, against thickness: exact Kepler orbits. (3) The same with Venus, Earth and Jupiter pulling, 25 years.
(4) Speed between neighbours, and speed at which a dead unit meets others. (5) Light caught by a rope. (6) Hits for freely crossing orbits, by number of units.

**What counts as "no" for the rope.** Neighbours come closer than half the design distance somewhere, before 1% of the Sun; or the planets take it apart within 25 years by more than light pressure can mend (3.3 um/s2, as in A-037).

**Hand calculation.**
- The circle at 0.81 AU is 7.6e8 km: 30 million units at 25 km in single file. The 100,000 units of Phase 2 use 0.3% of one line.
- 1% of the Sun needs a band of +-0.57 degrees, 1.2 million km: ellipses and tilts of 0.01. The volume of the rope is 3.4e21 km3 for 3.7e16 units: 45 km apart on average.
- Neighbours at 45 km turn around each other at about 1 cm/s.
- Crossing freely, 100,000 units: one unsteered unit is struck once in 4e12 years. The plan's limit of 1 in 10,000 a year is reached at 1e-5 of the Sun.

**Left out.** Shading inside the rope beyond a simple count; errors of navigation; how it is filled.

## Checks

Two methods for the paths agree (derivative of the exact orbit map; 400 orbits compared in pairs): 0.942 and 0.944 at 0.05. Flown without planets the same. Half the time step, a tenth of the test distance and another seed change the third digit.
Ellipses without tilt do touch, and the check says so. Two mistakes were found on the way: the first version measured the distance between units, not between paths, and forgot a factor 0.81; neither reached a result here.

## Files

`publications/scripts/ring_shape_model.py`, `run_ring_shape.py`, `tests/test_ring_shape.py`; `results.json`. Uses `swarm_orbit_model.py` (A-037) and the collision rule of A-050.

## Site updates needed

rq-2-30 and rq-1-19 (shape), CONSENSUS-ISSUES CI-78 (film, explorer and plan differ; all are safe at 100,000), rq-2-38 (1% needs no crossing orbits, but dead units must go sooner).
