# A-024, first part: a swarm that steers

## Design (2026-12-24, written before the code)

**Decision.** Which distance between collectors, which steering hardware and how many depots the plan may use. The
2 km spacing falls if the yearly chance that a unit is hit stays above the limit at 2 km with steering. The depot
number falls if travel time and velocity change give a number far from 250-400.

**Baseline.** bom-2-1 reference unit: 50,000 m² of film at 0.7 AU, 100,000 units; film 85-500 g/m² (mode 200, the
range used in `earth_power_options.py`); beside it a 120 m emitter sheet of ~17 t (rq-2-36). The 10,000 m², 1,850 kg
unit of rq-1-6 is run as a second case.

**Quantities**
1. What the browser simulators give today, unchanged, with the fixed seeding, against each published table.
2. (a) Healthy units: position error and yearly steering effort of a unit held next to its neighbours, with unequal
   light pressure, laser recoil, tides, navigation error, report interval, delay and a weak actuator.
   (b) Failed units: chance that a unit that stops steering hits a neighbour, with and without the neighbours
   getting out of the way. Yearly chance of being hit = failure rate x hits per failure. Curves against spacing.
   (c) What Venus does to a ring at 0.7 AU.
3. Depots: number against allowed repair time, and the number at least cost, from travel time, velocity change,
   failure rate and drone tank size.
4. Velocity change from low Earth orbit to Sun-Earth L4/L5 by number of orbits.

**Equal terms.** The same random draws for every spacing, layout and dodge option.

**Acceptable.** The project's own limit is one in a million per unit per year (rq-1-6, bom-1-7). Results are also given
at 1e-5 and 1e-4: with 100,000 units, 1e-6 is one unit hit in ten years, 1e-4 is ten a year, against ~2,000 ordinary
failures a year. All three are shown, because the right limit is itself unproven.

**Left out, and the direction.** Debris from a hit (makes every spacing look safer than it is). Failures that strike many
units at once, such as a software fault or a solar storm (same direction). Bending of the sheets (slows turning, same
direction). Self-reported position from the failed unit (makes it look less safe). Clusters flown on purpose-built
relative orbits (could be safer than the flat sheet used here).

**Hand calculation**
- Light pressure at 0.7 AU is 9.3 µN/m²; on ~27 t with 50,000 m² that gives ~2e-5 m/s².
- The tide between units 2 km apart is ~7e-10 m/s², nearly nothing. A 1% difference in light pressure is ~2e-7 m/s²,
  ~6 m/s a year if a thruster has to cancel it. That is ~9 kg of xenon per unit and ~900 t a year for 100,000 units.
- A unit that loses half of its light pressure covers 2 km in ~5.5 h. A neighbour that can only push sideways with
  ~6e-7 m/s² moves ~100 m in that time and has to move ~380 m. To get clear it needs a spacing of about
  size x (acceleration of the failed unit / acceleration of the neighbour), ~10 km. A neighbour that can itself turn edge-on
  has the same acceleration as the failed unit, and then only the delay counts.
- No dodging: at 2 km a failed unit has a few per cent chance of hitting something, so ~1e-3 a year at 2% failures.
- 100,000 units in single file round 0.7 AU are ~6,600 km apart. Nothing in the geometry asks for 2 km.
- Depots: at a one-way velocity change of 700 m/s and 30 days, a drone covers ~450,000 km, so ~700 depots serve the
  whole ring; with a year allowed, ~10-20.
- L4: one orbit costs ~2.0 km/s at each end, so ~5.4 km/s from low Earth orbit; three orbits ~3.8 km/s.

---

# Results (2026-12-24)

Everything below comes from `results.json` and `reruns/*.json`. Ranges are P10 / P50 / P90 unless stated.
These are screening models. Many inputs are judgement, marked "assumed" in the scripts.

## Short answer

1. **2 km is not safe by the project's own limit, even when units steer.** For the 50,000 m² unit the yearly chance of
   being hit is 3 in 100,000 on average (0.6 / 2.4 / 6 in 100,000). The limit is 1 in a million; none of 64 input sets
   meets it. With a looser limit of 1 in 10,000, 2 km passes in 98% of the sets.
2. **One in a million needs about 15 km** (5.5 / 13 / 25 km), in one flat sheet that faces the Sun or in a line. A block
   with units behind each other needs about 38 km. The collector specification already says 10-50 km, so 25 km in a
   flat sheet is a workable bet.
3. **Nothing found here needs 2 km.** 100,000 units in single file at 0.7 AU would be 6,600 km apart.
4. **Broken units are the danger, not healthy ones.** A unit with a thruster and good relative navigation holds its place
   to about 30 m.
5. **Light pressure alone is a coin toss.** Leaning the collector holds its place in 51% of the draws, a small thruster
   in 99.8%. Thrusters alone would use ~1,100 t of xenon a year for 100,000 units. So: light first, thruster as well.
6. **Depots: tens to hundreds, not hundreds of thousands.** About 520 (420-640) to reach every unit within 30 days,
   120 (90-150) within 90 days, and 31 (19-74) at least cost. At 250-400 depots they are 1.6-2.6 million km apart, not
   150,000-200,000 km.
7. **L4/L5 costs about 4.0-4.1 km/s from low Earth orbit in about two years**, not 0.9. The 0.9 is only the part after
   leaving Earth.
8. **New: 0.7 AU lies close to Venus.** The ring is 3.5 million km inside Venus's orbit, at the edge of the zone that
   Venus makes chaotic. No fixed-slot plan works there.

## Claimed against computed, all nine questions

"Site simulator" is the unchanged browser code with the fixed seeding. "New model" is the Python in this study.

| Question | Page claims | Site simulator gives | New model gives | Verdict |
|---|---|---|---|---|
| rq-1-6, 10,000 m² | 2 km for 1 in a million | 85-134 km (0.5-1 AU, 1,850 kg) | 3.8 km (1.5 / 3.4 / 5.4) at 0.7 AU | not supported; at 2 km 4 in a million (0.5-7) |
| rq-1-6, chance at 1 km and 5 km | 0.03% and 0.00002% | 6-10% and 0.05-0.2% | 0.002% and 0.00005% with dodging; 0.13% and 0.005% without | not supported |
| rq-1-6, 100 and 1,000 m² | 0.5 and 1 km | 13-21 and 39-62 km | not run | not supported |
| rq-1-6, plan unit of 50,000 m² | none | not run | 15 km (5.5 / 13 / 25) | open until the limit and the inputs are fixed |
| rq-1-2, need at 0.3 / 0.5 / 0.7 / 1 AU | 2-5 / 5-15 / 15-30 / 30-60 m/s a year | 27 / 9.7 / 5.0 / 2.4 | 6.2 (2.5-15) at 0.7 AU; falls outward with sunlight | wrong direction |
| rq-1-2, light pressure enough? | yes to 0.5 AU, marginal at 0.7, no at 1 | yes, 223 times too much, everywhere | half of the draws at 0.7 AU; does not depend on distance | not supported |
| rq-1-37, actuation | light alone to 0.5 AU, ion for emergencies, cold gas reserve | same runs as rq-1-2 | light plus a thruster of 0.02-0.4 N; no cold gas needed for spacing above 2 km | hybrid supported, its reasons not |
| rq-2-7, depots at 150,000 / 200,000 km | 400 / 250 | 620,334 / 347,726 | 520 for 30 days, 120 for 90 days | not supported |
| rq-2-7, repair time and cost | 5-7 days, $250-280k | 1-4% of faults repaired; $10-12k each | 7 days would need 6,500 depots | not supported |
| rq-1-24, limits | centralized ~10,000; hierarchical 1M+; mesh 100,000 | 0; 4,883; 2x10^27 nodes | - | not supported |
| rq-1-24, overhead | 5-15%; 2-8%; 10-25% | 20.5%; 20.7-20.9%; 2.6-7.3% | - | not supported, order reversed |
| rq-2-17, overhead 100 to 100,000 | hierarchical 0.5-6%, mesh 2 to >100% | hierarchical 20.7-20.9%, mesh 7.3 falling to 3.0% | - | not supported; no turning point at 50,000 |
| rq-1-39, best shift 24-48 h | power spread 12-18%, handover 99.5% | 25.2% and 100% for every shift length | - | not supported, see below |
| rq-1-19, from Earth: L4/L5, 0.7, 0.5 AU, Mercury | 4.5 / 6 / 8 / 12 km/s | 0.9 / 5.1 / 8.7 / 9.5 | 4.0-4.1 / 6.6 / 11.0 / 15.2 | neither is right; see below |
| rq-1-36, depot at L4/L5 | recommended | recommended in 100% of runs | in 2% of runs with the right numbers | not supported |

### Why the site simulators give what they give

- **Collisions.** The formula treats units as gas drifting at random. It has no steering and no failures. The light
  pressure ratio of 223 is the same for every unit and distance because the need is defined as a share of the light pressure.
- **Depots.** It fills a flat disc 0.1 AU wide round the whole Sun with a grid: 6,266 depots round times 99 rings. The
  swarm is a ring, and depots are needed only along it. The spacing on the page is far too small for the counts beside it:
  one ring at 0.7 AU with 150,000 km steps has 4,400. In our runs almost nothing is repaired, because 22,000
  drones are handed to the first of 620,334 depots.
- **Coordination.** Overhead and node limits are formulas, not simulation results. The simulation stops at an event limit:
  with 100 nodes after 390 seconds of a 5-day run. No handover ever happens, so all shift lengths look the same.
  Run to the end of a year (state messages left out), the power spread is 0.01% at 1 h, 0.3% at 24 h, 0.6% at 48 h and
  2.5% at 168 h, with 99.95-99.99% availability. That favours no particular shift; it only says all are workable.
- **Orbits.** The numbers are a typed-in table. Entries mix "from low Earth orbit" with "after leaving Earth".

## Spacing: the curves (50,000 m² unit, flat sheet of 100, 640,000 failures)

Yearly chance that a unit is hit, average over the inputs, per million:

| Spacing, km | 1 | 2 | 3 | 5 | 10 | 15 | 20 | 30 | 50 |
|---|---|---|---|---|---|---|---|---|---|
| nobody dodges | 8,300 | 2,700 | 1,400 | 590 | 190 | 95 | 57 | 28 | 10 |
| neighbours turn edge-on or thrust | 150 | 30 | 15 | 6.5 | 2.1 | 1.05 | 0.64 | 0.31 | 0.11 |

| Limit per unit per year | Units hit a year (of 100,000) | Sheet, dodging | Line | Block | 10,000 m² unit | Sheet, no dodging |
|---|---|---|---|---|---|---|
| 1 in a million | 0.1 | 15 km (5.5-25) | 18 km (6-30) | 38 km (13-61) | 3.8 km (1.5-5.4) | not reached at 100 km |
| 1 in 100,000 | 1 | 3.8 km (1.5-5.9) | 4.7 km | 11 km | 1.4 km | 51 km |
| 1 in 10,000 | 10 | 1.2 km | 1.3 km | 3.0 km | 1 km or less | 15 km |

First number: spacing where the average crosses the limit. In brackets: P10-P90 of the input sets.

**How it works.** A unit that loses control also loses its share of light pressure or its laser recoil, and leaves at
1-20 µm/s². It takes hours to cross 2 km. A neighbour that is told within about an hour can turn edge-on and falls away
just as fast. From 3 km up, dodging never failed in the main runs of the flat sheet. What is left is the case where the neighbour cannot react.
So the remaining risk is: failure rate x chance of a hit x chance that the neighbour cannot react.

**What decides it** (sheet, 2 km, rank correlation): chance that the neighbour cannot react 0.85 (**assumed**, 0.1-5%),
failure rate 0.35 (from the specifications, 0.5-5%), then navigation error and warning time.

**How we tried to break it** (16 input sets, per million per year at 2 / 10 / 20 km, with dodging):

| Change | 2 km | 10 km | 20 km |
|---|---|---|---|
| base | 32 | 2.2 | 0.7 |
| neighbour cannot react: 0.1% | 2.8 | 0.2 | 0.06 |
| neighbour cannot react: 10% | 280 | 20 | 6.3 |
| told after 6 h, 8 h to turn | 250 | 2.2 | 0.7 |
| every failure keeps facing the Sun | 57 | 5.9 | 1.8 |
| every failure turns away | 18 | 0.15 | 0.01 |
| no laser recoil | 35 | 1.4 | 0.3 |
| unit 250 m wide instead of 380 m | 17 | 1.2 | 0.4 |
| half the time step | 32 | 2.2 | 0.7 |

2 km misses 1 in a million in every row. Two halves of the input sets give 17 and 14 km for the same limit.

**Against the hand calculation.** The estimate without dodging was ~1,000 per million a year at 2 km; the model gives 2,700,
because some failures keep facing the Sun and then drift slowly along the sheet, driven by the missing laser recoil. The
estimate of 10 km for dodging assumed a weak sideways push. Turning edge-on is much stronger, so dodging itself works from
2-3 km; the 15 km comes from units that cannot react.

**A whole cluster failing at once** is not in these numbers. As a rough bound, 0.1 neighbours are struck per failure
at 2 km without dodging, so a fault that disables a whole cluster would have to be rarer than once in 100,000 years to
stay inside 1 in a million; at 50 km once in about 400 years. This is a strong reason for more distance, and it
is an estimate, not a run.

## Station-keeping (0.7 AU, next to a neighbour at 2 km)

| | Light pressure only (leaning 5-20°) | Thruster only (0.02-0.4 N) |
|---|---|---|
| Holds within 200 m | 51% of draws | 99.8% |
| Position error, m | 18 / 190 / lost | 10 / 27 / 71 |
| Effort, m/s a year | 2.0 / 5.9 / 17 | 2.5 / 6.2 / 15 |
| Xenon per unit, kg a year | 0 | 4.7 / 11 / 26 |

- The need comes from sister units that differ in light pressure (~1%, assumed) and in laser power (~5%, assumed). The
  tide between neighbours is about 300 times smaller.
- **Laser recoil was missing from every budget.** The light a collector sends out pushes it with 2.2 µm/s², a
  seventh of the sunlight's push and three times what leaning can deliver sideways. When its laser stops, a unit leaves
  its place even though it still steers.
- 11 kg per unit is about 1,100 t of xenon a year for 100,000 units (470-2,600). rq-1-2 puts world production near 70 t.
- **Navigation.** At 2 km the error between two neighbours must stay below 260 m (one sigma) for healthy units to keep
  to 1 in a million. Ranging to 1-50 m does that. The "5 km along the orbit" of one specification does not: it
  would need 30-45 km.
- The control link (100 units, a report every 10 s at 35 kbps, `publications/data/ns3-tdma`) is far faster than needed.
  Warning time is set by noticing the fault, not by the radio.

## Venus

- The ring lies 3.5 million km inside Venus's mean orbit, 3.5 Hill radii. Venus passes every 12.2 years. Published widths
  of the chaotic zone (1.3-1.57 x mass ratio^(2/7)) reach 0.023-0.028 AU; the gap is 0.023 AU.
- Pull at closest approach: 18-38 µm/s², as strong as the light pressure and 6-13 times a typical thruster. A unit
  cannot be held to a fixed place in the ring.
- Left alone for 50 years, units wander 0.004-0.009 AU in or out (0.6-1.4 million km). That hardly changes the sunlight.
- What matters is that neighbours feel nearly the same pull. Keeping a neighbour 6,600 km away in place costs only
  0.05-0.5 m/s a year. Without it, distances fold: some pairs pass within 15 km of each other in 50 years.
- At 0.65 AU the wander is ten times smaller and neighbours stay 1,900 km apart or more without steering. Heat is
  the price. This is a trade for rq-1-19 and the swarm orbit.
- Units adrift drift along the ring at 60-120 m/s (light pressure lost) and touch it once an orbit. If nobody reacts, the
  chance of a hit is at most 1 in 8,600 per orbit. They have to be tracked for years.

## Depots (ring of 100,000 units at 0.7 AU, servicer of 210 kg with 20-50 kg of propellant)

| Farthest unit reached in | Depots | Servicers | Output lost | Cost, $M a year |
|---|---|---|---|---|
| 7 days | 6,500 (5,100-8,600) | 13,100 | 0.08% | 98,000 |
| 14 days | 1,650 (1,320-2,150) | 3,300 | 0.10% | 25,000 |
| 30 days | 520 (420-640) | 1,040 | 0.16% | 7,900 |
| 60 days | 210 (170-270) | 690 | 0.27% | 3,600 |
| 90 days | 120 (90-150) | 990 | 0.37% | 2,500 |
| 180 days | 25 (19-32) | 1,900 | 0.69% | 1,800 |
| 1 year | 14 (11-18) | 3,800 | 1.35% | 3,000 |

- Cheapest: 31 depots (19-74), farthest trip 174 days, 1,700 servicers (1,100-2,500), 0.6% of output lost.
- **What decides it:** the price of a depot (rank correlation -0.79, **assumed** $50M-1G; no specification has a price).
  At $50M the best number is 113 (70-172), at $1G 18 (14-23). Then the failure rate: 21 at 1% a year, 58 at 5%.
- **Not counted, and it matters.** A unit that lost its light pressure is 5,000 km away after 8-11 days and hundreds of
  thousands of km after three months. The servicer can still follow it, but it cannot tow 30 t back: the unit must fly home on its
  own, which can take months. That favours quick visits or spare units over long trips.
- Also left out: inspection flights (assumed: units report their own faults), several visits per trip (fewer
  drones), supply of the depots, queues.

## L4 and L5

The site simulator uses 0.9 km/s "from Earth LEO" for L4 and L5. That is the speed change **after** leaving Earth, for a
transfer of about two years. Leaving low orbit takes 3.2 km/s first.

| | 1 orbit | 2 orbits | 3 orbits | 4 orbits |
|---|---|---|---|---|
| L4: years / km/s from low orbit | 0.8 / 5.4 | 1.8 / 4.1 | 2.8 / 3.8 | 3.8 / 3.6 |
| L5: years / km/s from low orbit | 1.2 / 4.7 | 2.2 / 4.0 | 3.2 / 3.7 | 4.2 / 3.6 |

Checks: two published studies give 5.25 km/s (L4) and 4.65 km/s (L5) for the fast case; the EASCO study gives ~0.95 km/s
after launch at 1 km²/s² for two years to L5. The page's 4.5 km/s is within the range. The table is also too low for
0.7 AU (5.1; right 6.6), 0.5 AU (8.7; 11.0) and Mercury's distance (9.5; 15.2 with two burns and no flybys). With these
corrected, the simulator's first choice moves from L4/L5 (100% of runs) to a 1 AU solar orbit (73%) or the lunar halo orbit
(25%). Its scoring counts the trip from Earth twice, so its ranking should not be used either.

## Limits

- Screening models: flat stiff sheets, Hill's equations, constant input values during a run, no contact or debris model.
- Checked by the same author with second methods (closed-form orbits, brute force search, another integrator, linear
  programming, published L4/L5 values). No independent team or data has checked the spacing result.
- Assumed inputs decide the results on spacing (chance to react) and depots (price).
- A failed unit may strike several neighbours in the model; it is counted each time. This makes the risk look a little higher.
- Fleet runs of the old depot simulator used 5,000 units instead of 10 million, because it compares every fault with every
  depot. Fewer faults means shorter queues, so the full case can only be worse.
- The swarm size in the reruns of the collision simulator was 10 instead of 1,000. A check shows the same result for both.

## What would overturn it

- A design that shows a neighbour can react in 99.95% of cases, and a failure rate below 1%: then 2 km may pass.
- A looser limit, if a study of debris shows a hit stays local. At 1 in 10,000, 2 km passes.
- Faults that hit many units at once. Then even 15 km is too little.
- A measured price per depot far outside $50M-1G.

## Proposed text for the question pages

**rq-1-6.** *Status: investigating.* "A new model lets units steer (A-024, December 2026). For the 50,000 m² collector, 2 km does not
meet our limit of one hit in a million units a year. It gives about 30 in a million. About 15 km does meet it (range 5 to
25 km), if the units fly in one flat sheet and none flies behind another. Broken units cause the risk. Neighbours can
usually turn away in time; what remains is the chance that a neighbour cannot react. That chance is our assumption (0.1 to 5%).
We propose 25 km. Nothing we know of needs units closer than that. Not yet studied: debris, and faults that hit a whole group."

**rq-1-2.** "Sister units drift apart because sunlight and laser recoil push them unequally. At 0.7 AU this costs about 6 m/s a year (2.5
to 15). The need falls further from the Sun. Leaning the collector can do this without propellant in half of our cases. With
thrusters only, 100,000 units would use about 1,100 tonnes of xenon a year, many times what the world makes. So units need
both: light first, a small thruster for the rest."

**rq-1-37.** "Light pressure alone is not reliably strong enough. Leaning gives about 0.7 µm/s² sideways; the unit's own laser pushes
three times as hard. A thruster of about 0.1 N holds a unit to 30 m. To get out of the way of a broken neighbour, turning edge-on to
the Sun works from about 3 km if the unit is warned within about an hour, and from 5 km if within 6 hours. We found no need for cold gas at larger distances."

**rq-2-7.** "The number of depots depends on how long a repair may wait. To reach every unit within 30 days takes about 520 depots,
within 90 days about 120. The cheapest number is about 30 (19 to 74), if a depot costs $200M; that price is our assumption. The old
table paired 150,000 km with 400 depots; 400 depots round the ring are 1.6 million km apart. Open: a broken unit drifts
away before help arrives, and has to find its own way back."

**rq-1-24, rq-2-17.** "The simulator does not support this table. Its overhead is a formula: about 21% for the hierarchical design and 3
to 7% for the mesh, at any size. Its limits are not measured either. Packet-level runs do support one building block: 100
units, a report every 10 seconds, 35 kbps, one round of retries."

**rq-1-39.** "The simulator stopped after minutes, before the first handover. Run to the end, it shows little difference between shifts of 1 hour
and 7 days. There is no basis for preferring 24 to 48 hours."

**rq-1-19, rq-1-36.** "Reaching L4 or L5 from low Earth orbit takes about 4 km/s and two years, or 5 km/s and one year. The simulator used
0.9 km/s, which leaves out getting away from Earth. That error made L4 and L5 win. With the right values they win 2% of the runs. The
choice of hub and depot orbit is open."

## Sources

Project: bom-1-7, bom-2-1, bom-2-2 specifications; rq-2-36, rq-2-37; `earth_power_options.py`; CI-36, 42, 45, 46, 51.
Outside, read as search summaries only, not in full: L5 mission study EASCO (arXiv 1109.2929); transfer table for
ASTROD-GW (arXiv 1212.1253); student study with 5.25 and 4.65 km/s (engr.psu.edu, Benavides et al. 2007); chaotic zone
widths (arXiv astro-ph/0111600, 1307.8119, 1405.3788). Planet elements: Standish, J2000 mean elements, from memory of the
standard table and checked only against Venus's distance range. No source was found for how fast a sail this large can turn.

## Reproduce

    cd publications/scripts
    ./rerun_browser_simulators.sh <checkout of the website>          # ~3 min
    for i in $(seq 0 31); do python run_steering_swarm.py part $i; done   # ~40 s each
    for i in $(seq 0 9); do python run_steering_swarm.py doubt $i; done   # ~15 s each
    python run_steering_swarm.py finish                              # ~25 s
    python -m pytest tests/test_steering_swarm.py

## Review (2026-12-24, by the session that ordered the study, not by its author)

- Rerun of parts 0 and 1, the `finish` step and the 25 tests: identical files. The other parts and the browser reruns were not repeated.
- Venus, checked with a separate integration (`review/venus_check.py`, everything in one plane, no light pressure): passes every 12.2 years,
  chaotic zone 0.0234 AU wide against a gap of 0.0233. Free units swing 1.1 / 1.5 / 2.8 million km in 50 years at 0.70 AU, 0.2 at
  0.68 and 0.07 at 0.65. That is more than the 0.6-1.4 above, because a ring in Venus's own plane is the worst case. Same conclusion.
- By hand: 400 depots round the ring are 1.6 million km apart; 6 m/s a year on 31 t is about 10 kg of xenon. Both agree.
- "2 km fails" is a statement about the limit of 1 in a million. At 1 in 10,000 it passes. The chance that a neighbour cannot react is assumed.
