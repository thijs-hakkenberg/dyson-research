# Simulation and research roadmap (2026-12-23, updated 2026-12-29)

Of 191 research questions, 22 are answered and 169 are open or under investigation. rq-0-19 and rq-3a-2 went back to
investigating on 29 December, because their simulators were wrong. Ten went back from answered
to investigating on 23 and 24 December 2026, because their simulator does not produce their tables (CI-51), or their comparison was not on equal terms (rq-1-12).
Order below is by what unblocks the most, and by what could end the design soonest.
Work that answers a review finding has an entry in `REGISTER.yaml` (the A-numbers below).

| Group | Questions | What settles them |
|---|---|---|
| A. Model can answer | 78 | simulation or analysis on this machine |
| B. Model first, then a test | 26 | a model gives the limits, a test confirms them |
| C. Test only | 26 | laboratory, supplier or flight data |
| D. Literature, panel or people | 39 | literature review, model panel, authorities, partners |

The grouping is a judgement from each question's title and type. It is not a promise that a model
settles the question alone. The full list is at the end.

## First batch: done 2026-12-24

| Study | Action | Result | Pull request |
|---|---|---|---|
| Motion of the emitter sheet | A-010 | Fails as specified (5% of the beam), conditional yes if purpose-built (88%) | #20 |
| Link and routes with sourced inputs | A-011, half of A-023 | Link 3.9% (2.6–5.6). Swarm 2.0 times dearer than geostationary arrays; no draw reverses it | #22 |
| Schedule with yearly spend | A-012 | Start design and pilot in year 8, not 4: same end, $2.0B instead of $3.5B a year | #21 |
| Swarm that steers | A-024 | 2 km misses the collision limit, about 15 km meets it; Venus disturbs the ring; 30–520 depots | #23 |

## Second batch: done 2026-12-24

| Study | Action | Result |
|---|---|---|
| Prices in space, emitter mass, ground yardstick | A-023 | Ground power first. Earth-made arrays beat ordinary sites in 2% of draws |
| Evidence for the node launch | A-036 | An own gate for the node; the package saves 4 to 5.5 years |
| Swarm orbit | A-037 | 0.81 AU, carried by film life |
| Papers 01, 05, 02 | A-029, A-033, A-034 | Two headlines fall; the control link holds with less room |
| Debris and faults that strike a cluster | A-038 | No chain in a flat ring; limit 1 in 10,000 proposed; 25 km is a margin |
A study ends when the reviewer has reproduced it, not when its author reports.

## Third batch: done 2026-12-25

| Study | Action | Result |
|---|---|---|
| Users of power in space | A-040 | None before Phase 3 for whom a beam is cheapest |
| Material demand | A-013 | Phase 1 needs no lunar material, Phase 2 only at tens of thousands of collectors; drivers behind a trigger |
| Film ageing test | A-017, desk part | 0.81 AU stands; trigger corrected; test designed, 21–33 months, not started |
| Tug trips and water | A-042 | Earth for Phase 0; asteroid or Moon stays open |
| Votes in Paper 03, sources in Paper 04 | A-031, A-032 | Printed results fall in both |

## Fourth batch: done 2026-12-26

| Study | Action | Result |
|---|---|---|
| To 1% of the Sun | A-050 | Out of reach as planned; 0.01% in one to five centuries, after the review of doubling times |
| Factories with wear, sheets and imports | A-015 | At most 320, stop at 40; no fleet for beamed power |
| Computers on board, near Earth | A-048 | Dearer than the ground at every launch price expected |
| Losses that ignore distance | A-049 | 0.81 AU stands; trigger is now a loss rate |
| Early conclusions from all three proposals | A-047 | Script repaired, list made. Rewriting needs the Databricks machine |
| Tugs in regular service, with a dense search for windows | A-046 | 5.7 years per delivery and 31 tugs for any good asteroid; 4.5 and 25 if chosen for its windows |

## Fifth batch: done 2026-12-26

| Study | Action | Result |
|---|---|---|
| Industry that only copies itself, from US tables | A-053 | Doubling in 2.0 years (1.7–2.5) with robots for people. Weights of real plants not found |
| A collector without a laser sheet | A-051 | 12 t instead of 31; the sheet leaves the reference design |
| One ring, stacked rings or crossing orbits | A-045 | One line holds 30 million units; a rope that never crosses reaches 1% of the Sun |
| Launch price per date | A-052 | One table; the lunar trigger moves with the price |

## Sixth batch: done 2026-12-26

| Study | Action | Result |
|---|---|---|
| Earlier work and a test on history | A-054 | Published already in May 2026; the tables are no ceiling |
| Robots per job | A-055 | 0.85 dollars per dollar of yearly pay (0.57–1.28) |
| A list of machines with weights | A-056 | 0.74 kg per kg a year (0.50–1.02), decided by the refinery |
| A collector that fails while facing the Sun; force of a rope | A-057 | Works on paper with a 20 m boom, if the swing is damped |

## Seventh batch: done 2026-12-26

| Study | Action | Result |
|---|---|---|
| Weight of a refinery | A-058 | 0.5 / 0.2 / 0.1 t per t for highland, mare, metal asteroid |
| More plants counted | A-059 | One steel mill with a weight; no second machine tool plant |
| Damper for a dead collector | A-060 | Swing gone in one to two days; uneven ageing is the limit |

## Eighth batch: done 2026-12-27

| Study | Action | Result |
|---|---|---|
| Site of the first factory | A-061 | Pole 0.64, mare 0.71, stony asteroid with much metal 1.06, with little 0.57 kg per kg a year. An asteroid only if it holds much metal |
| Large sites or many factories | A-062 | 20,000 t is 13% faster; growing in parts matters more: 8.5 years instead of 13.8 |
| Spacing of a small swarm | A-063 | About 60 km at every size gives 100 days |
| Tug legs solved from the station | A-064 | 4.0 to 4.8 years per delivery for the four best asteroids: the bet stands. The best one, Apophis, holds little metal |

## Ninth batch: done 2026-12-27

| Study | Action | Result |
|---|---|---|
| Reachable asteroids with much metal | A-065 | 46 of 58 have no usable type. 38% chance of one within five years per delivery, 96% for a factory at the ore |
| A factory that works while it grows | A-066 | Works on paper. The time to get a machine to work adds a third: 10.6 years instead of 7.9 |
| Weight of a sorting plant | A-067 | Our figure is 17 times machines on Earth. Ordinary stony asteroids are useful too |

## Tenth batch: done 2026-12-27

| Study | Action | Result |
|---|---|---|
| Imported parts for a factory at an asteroid | A-068 | Starves with the tugs of the plan (10 t out). Level with the pole at 25 full loads a window. First factory: lunar pole |
| The smallest first factory | A-069 | 500 t grows to 2,400 t in 4.4 years with 770 t from Earth in all; under 300 t often not at all. Rule missed |
| Time from finished parts to work | A-070 | About 7 months by mass, the refinery 12. The bet on copying time holds |

## Eleventh batch: done 2026-12-27

| Study | Action | Result |
|---|---|---|
| Room at a lunar pole | A-071 | About 30 factories with towers of 100 m (18-53). Growth beyond that needs another place, first of all the mare |
| What the imported 6% is | A-072 | 1% must come from Earth, 3% without extra plants on site, 5.4% with nothing replaced |
| A tug that carries a load out | A-073 | 100 t costs no time for three of four asteroids. With 3% imports and 25 tugs of 225 t an asteroid beats the pole on paper |

## Twelfth batch: done 2026-12-27

| Study | Action | Result |
|---|---|---|
| A factory that stops for the lunar night | A-074 | 86% of the pole's output if the furnaces are kept hot; frozen furnaces must be back within about nine days |
| Landers for the supply of the pole | A-075 | 16 landings in year ten, but eight launches each; the first 2,400 t take some 209 launches |
| Extra plants for linings, bearings, cells | A-076 | together 9.6% of a factory, too heavy; the lining plant alone 1.3%, and imports fall to 1.8% |

## Thirteenth batch: done 2026-12-27

| Study | Action | Result |
|---|---|---|
| What the first factory costs | A-077 | 500 t $25 billion, 2,400 t $58 billion; equal if a year is worth $7 billion. Fails if development costs the same for both |
| The test on Earth that measures the copy time | A-078 | the machine shop explains 4% of the uncertainty, the refinery 53% |
| Furnaces through the lunar night | A-079 | closed furnaces need about 40% of their working power; the plains still give 76-87% of the pole |

## Fourteenth batch: done 2026-12-27

| Study | Action | Result |
|---|---|---|
| The weight of a factory from whole plants on Earth | A-080 | 0.75 (steel) and 1.15 (aluminium) times our list; within a factor of two, with the rule for size as the weak point |
| A design for the refinery test | A-081 | 1 t for a year, some $140 million, error 25%; removes about a third of the uncertainty |
| The order in which to ship a small first factory | A-082 | rolling mill later lets 200 t grow; the saving rests on cheaper development, so 500 t stays |

## Fifteenth batch: done 2026-12-27

| Study | Action | Result |
|---|---|---|
| Is a small factory cheaper to develop? | A-083 | yes, but on equal terms it costs 0.50-0.66 of a full one, not 0.44; about 700 t looks safer than 500 t |
| The rule for size from real machines | A-084 | exponent about 0.75 from five kinds; growth times stand |
| Outline of the paper on copying | A-085 | no draft yet: our best claim may have been made in 1957 |

## Sixteenth batch: done 2026-12-28

| Study | Action | Result |
|---|---|---|
| Growth with the rule for size in it | A-086 | 500 t in 6.5 years, 700 t in 4.9; large sites 7% faster: no change |
| What is a year worth? | A-087 | the buyer decides: -1, 2 or 11 billion dollars; small start stays until buyers have signed |
| The test on history against the 1950s | A-088 | cannot be read automatically; waits for a person |

## Seventeenth batch: done 2026-12-28

| Study | Action | Result |
|---|---|---|
| Phase 0A in years and money on one basis | A-009 | $16 billion, $21 billion at 80%, over 14 years; new wording for A4 waits for the owner (A-090) |
| A lunar package that survives | A-014 | as drawn it breaks; a dense brick survives launch but not the heat; a bag is proposed |
| A throw from the pole | A-014 | a level track at a pole cannot reach the catcher at L2 (CI-109) |

## Eighteenth batch: done 2026-12-28

| Study | Action | Result |
|---|---|---|
| Launcher and catcher that fit together | A-089 | launcher near the equator; no way at the pole passes; a factory that feeds one goes there too |
| Simulators found wrong | A-039, A-041 | eight pages now show the newer results instead; the February tables are gone |
| The met falsifier of D-02 | A-026 | reading proposed, waits for the owner (A-091) |

## Nineteenth batch: done 2026-12-28

| Study | Action | Result |
|---|---|---|
| Moon gravity on the tug trips | A-008 | 26 asteroids close, 21 not known to be poor in metal; the mark is 20, and 18 of the 21 are unmeasured |
| Citations checked | A-028 | 57 of 153 places said something the paper does not; all corrected; silicon purity is open again |
| Tests on the server | A-027 | they run on every pull request; a tagged release waits for the owner |
| Phases 0, 3a and 3b for the panel | A-006, A-007 | findings written; they wait for a run with model access |
| Clouds and eclipses on the laser link, beam limit | A-011, A-016 | not done: no result can change the plan while the laser route loses to the ground |

## Twentieth batch: done 2026-12-28

| Study | Action | Result |
|---|---|---|
| Silicon purity | A-092 | 99.99% refused; 99.9999% with titanium under 0.1 parts per million; purifier 1.8 t per t a year, half of the silicon lost |
| Papers 01, 03, 04, 05 | A-043 | rewritten or corrected; three headlines withdrawn; paper 02 waits for a reader (A-093) |

## After the twentieth batch: what is left waits for someone

No desk study is open that could change the plan. Each open action names what it waits for in `REGISTER.yaml`:

| Waits for | Actions |
|---|---|
| A run with model access (the panel, and rewriting conclusions) | A-004, A-005, A-006, A-007, A-020, A-047 |
| A decision of the owner | A-044, A-090, A-091, A-093, the rest of A-027 |
| Someone outside | A-017 (laboratory), A-023 (power engineer), A-035 (GitHub), A-088 (a reader for the 1957 chapter) |
| The laser route | A-011, A-016, A-025 |

The laser emitter design (A-025) and more link detail wait: no route to Earth needs them now.

## Wave 1: can the plan work at all?

**rq-2-37, which route brings power to Earth, has its answer for now:** plants on the ground. Until an outside engineer has checked the comparison,
or an array design passes its mark, do not add detail to the laser link.

| # | Question | Study | Done when | Stops or changes |
|---|---|---|---|---|
| 1.1 | rq-2-36 collector as laser emitter | Beam against surface error, phase error, dead elements and pilot delay | – | First pass done |
| 1.2 | rq-1-47 sheet motion | Low-order model done. Next: tile foot, steering and mass design; then a 1–2 m tiled panel in vacuum at 3–10 N/m | a tile design within 3.8 g, or a reason why not | **A no removes the laser route**; full finite elements wait for a real rim |
| 1.3 | rq-2-33, rq-2-23 relays | Inputs sourced. Left: eclipses, Sun blocking the view, cloud data, relay cells at 0.2 W/cm² | the rest of A-011 | lunar drivers, factory count, Phase 2 cost |
| 1.4 | rq-1-52, rq-0-63 schedule | Done, with sourced development shares. Left: work out the gate of the node with its assembly demonstration | the panel (A-004) | every date in the plan |

**1.1 first result, 2026-12-23: a conditional yes.** Stiff tiles with a pilot beam work, lasers on the film do
not, and the emitter should be a separate turning sheet of about 120 m. Details in rq-2-36.
It gives the tolerance: 50 nm of path error costs 8% of the beam, 100 nm 29%, 141 nm half.

1.2, 1.3 and 1.4 have first answers (24 December). The demand that a tile sees less than 1% of the sheet's bending is met and turned out
not to matter; the tilt from wrinkles does.

## Wave 2: finish Phase 0

| # | Question | Study | Needs | Done when |
|---|---|---|---|---|
| 2.1 | rq-0-52, rq-0-89 tug legs | Full Moon gravity at the other station places; legs optimised from scratch; waiting on the halo | – | target count with full gravity, against the falsifier of 20 |
| 2.2 | rq-0-59 delivery node | Compare SEL1, Earth–Moon L2 and direct delivery on the same legs | 2.1 | one ranked table of cost and targets |
| 2.3 | rq-0-61 cost per kg | Chain model with runs of 10–20 years | 2.1 | $/kg and import ratio for the five-year cycle |
| 2.4 | rq-0-85 debris escape | Rotating body, gravity, light pressure and charging, by grain size and speed | – | escape table and a defensible interim ceiling for D-03 |
| 2.5 | rq-0-86 spin state | Light and Earth visibility on the shortlist | – | pass and fail limits for the target gate |
| 2.6 | rq-0-80 sampling | How many samples bound the bulk grade | – | sample count against confidence |
| 2.7 | rq-0-79 thruster cluster | Cluster model against ground-test limits | literature on iodine thruster life | what a ground test can and cannot show |
| 2.8 | rq-0-84 contingency | Growth by readiness level, shared causes | rq-0-87, 1.4 | rates at 80% confidence |
| 2.9 | rq-0-88 scout launch | Ride-along price, Earth-flyby turn limit | 2.1 | C3 with the price at which it changes |
| 2.10 | rq-0-58 what Phase 1 needs from 0B | Allowed sulfur and phosphorus against structural use, set against the process routes of rq-0-56 | literature on alloy limits | product form, quantity and impurity limits; six items wait on this |

2.1 is already being worked on in `research/rq-0-52-scratch-and-loiter` (A-008). After it, six Phase 0 items go
back to the panel (A-007). 2.8 with rq-0-87 is A-009.

## Wave 3: the material chain, Phase 1 to Phase 2

| # | Question | Study | Needs | Done when |
|---|---|---|---|---|
| 3.1 | rq-1-53, rq-1-50, rq-2-32 | Material demand per phase, with ~12 Mt of relays and ~11 Mt of emitter sheets (630,000 × 17 t), and without both for the geostationary route, against what lunar soil and asteroids supply | 1.3 | number and date of drivers |
| 3.2 | rq-1-54 lunar package | Stress at 100–500 g, heat in flight, plant energy per package | – | package with a stated margin; plant energy budget |
| 3.3 | rq-1-25, rq-1-51 catch | Launch-speed scatter through a three-body flight to the net | 3.2 | allowed scatter and catcher size |
| 3.4 | rq-1-44, 1-45, 1-46 cells | Production rate, silicon grade and the film cross-over point | – | film area per factory per year with ranges |
| 3.5 | rq-2-34, rq-0-45 factories | Add the emitter sheet (about 4 million tiles per collector), imported parts, copying errors and factory life | 3.4, 1.3 | final factory count with ranges |
| 3.6 | rq-2-35 ground stations | Land, grid and cost by region | 1.3 | rollout with yearly cost |
| 3.7 | rq-2-20 power threshold | Redo with the new link and factory numbers | 1.3, 3.5, 3.6 | collectors and year for 100 GW and 1 TW |

3.5 to 3.7 used the 8–13% link. With film heat it is 3.2% (2.3–4.5), so all three grow about threefold.

3.1 is done (A-013): no lunar material in Phase 1. In the register: 3.2 and 3.3 are A-014, 3.4 and 3.5 are A-015, 3.6 is A-016.

## Wave 4: swarm safety and scale

Spacing, depots and station-keeping were rerun with a swarm that steers (A-024): 25 km is the working distance.
4.1 has a first answer for one flat ring (A-038): no chain below billions of units. Crossing rings and mining debris are open. 4.2 is answered for a steered ring: Venus scatters it between 0.68 and 0.79
AU, and 0.81 AU is calm (A-037). Drift of failed units is open.

| # | Question | Study | Done when |
|---|---|---|---|
| 4.1 | rq-2-30, rq-2-29 cascades | Debris growth over centuries, including mining streams | swarm density at which it runs away |
| 4.2 | rq-2-31 planets | Drift of the swarm over 100 years | upkeep speed per unit per year |
| 4.3 | rq-2-22, 2-21, 2-27 control | Link rate and shared estimation with delay | least bandwidth that keeps spacing safe. Known from the ns-3 runs of 2026-12-24: 100 units reporting every 10 s need 35 kbps for one round of retries, 30 kbps fails, and a second round does not fit |
| 4.4 | rq-1-48 deployment | Scheduler for more than 100,000 units | gain over simple rules |
| 4.5 | rq-1-13, rq-2-9 heat | Collectors and drones inside 1 AU | closest safe orbit |

4.1 and 4.2 also give the certification question (rq-2-3) the numbers it lacks.

## Wave 5: far future

rq-3b-4 (planet orbits during acceleration), rq-3b-3 (helium fuel economics), rq-3b-5 (lifting solar
matter), rq-3a-3 (delay between layers), rq-3a-5 (gas giants). They change nothing in Phases 0–2.
rq-3b-4 is the cheapest and would be a good public story.

## Backlog: a model could answer these, nothing waits on them yet

rq-0-4 and rq-0-8 (launch and scout mix, partly covered by 2.9), rq-0-10, rq-0-16, rq-0-21, rq-0-22,
rq-0-30, rq-0-31, rq-0-38, rq-0-40, rq-0-43, rq-0-47, rq-0-55, rq-1-17, rq-1-20, rq-1-29, rq-1-34,
rq-1-49, rq-2-19, rq-2-26.

## Left from the December 2026 audit, in order of importance

1. An outside engineer for the route comparison (A-023); the brief is ready for the owner to send.
2. A-004 and A-005 the model panel, now also with a node gate, film temperatures and the new prices.
3. Done 28 December: papers 01, 03, 04 and 05 have new versions (A-043). Paper 02 waits for a reader who did not write it (A-093).
4. Done 29 December: every wrong simulator is off the site (A-039, A-041, A-094).
5. A-091, the owner's ruling on the met falsifier of D-02.
6. A-027, a tagged release and a second administrator. The automatic tests run. Citations are done (A-028).

## Not models: start now because they take longest

| Topic | Questions | Route |
|---|---|---|
| Collector life in space (A-017) | rq-1-1, rq-2-2, rq-1-9 | 144 cells per material on a grid of 345, 375 and 395 K by 1.5, 2.4 and 5 Suns of ultraviolet; protocol in `publications/handover/film-ageing-test-protocol.md`; sets film life and the factory count |
| Robotic assembly of a collector | rq-1-22 | ground demonstration; the gate of the node needs it, and no plan step has it |
| Lock-on time of an inter-satellite radio | rq-1-24, rq-2-22 | supplier data or a bench test; the control link holds only below 10 ms |
| Metal grade and separation | rq-0-50, rq-0-51, rq-0-56 | meteorite samples, bench tests |
| Iodine thruster life | rq-0-54 | supplier tests |
| Pressed lunar packages | rq-1-54 | press simulant, spin or drop test |
| Phased laser panel | rq-2-36 | small array of stiff tiles on a flexing sheet, after 1.2 confirms the motion |
| Anchoring in rubble, metal grain size, thruster life, desulfurisation | rq-0-39, 0-50, 0-54, 0-56 | literature reviews on the Databricks machine (November plan, section 4) |
| Seventeen TRL and gate-rule questions | rq-0-65 to 0-78, 0-81 to 0-83 | model panel and literature; rq-0-79 and 0-80 are in wave 2 |

## Working rules

1. A result that breaks a bet in `PLAN-2026-12.md` changes the plan the same week.
2. Every assumed input carries its source or the word "assumed" in the script.
3. New simulators, data and literature also go to the dyson-research repository.
4. A result counts when its output is stored and the code that made it runs. Paper 02 had neither, and nobody noticed
   for months: build and run archived code before citing it.
5. Say what a check shares with the thing it checks. The first ns-3 scenario repeated the paper's own formula.
6. In a random model, never let an extra random step depend on the outcome. That fault gave 37% instead of 68% misses.
7. Compare on equal terms: same dates, same product, same moment of counting. Three headlines fell on this.
8. Check that a script reports success only when its last step worked. A blocked commit was once logged as done.
9. After each wave: update question status, findings files, explorer and, if a number was public,
   the page that stated it.

## All open questions by group

### A. Model can answer (78)

- rq-0-4 Dedicated launches vs rideshare opportunities
- rq-0-8 Optimal fleet composition: homogeneous vs specialized
- rq-0-10 On-board processing cost-effectiveness vs bulk transport
- rq-0-16 Thruster lifetime vs Isp tradeoff
- rq-0-19 Fleet size vs vehicle capacity tradeoff
- rq-0-21 Optimal module size for manufacturing and deployment
- rq-0-22 Concentrators vs flat-plate for cell area reduction
- rq-0-30 Cryogenic boiloff management at L4/L5 thermal environment
- rq-0-31 Propellant demand modeling precision for Phase 0-1 operations
- rq-0-38 Modular crew compartment effect on vehicle center of mass and propulsion geometry
- rq-0-40 Thermal management for volatile preservation during excavation
- rq-0-43 Mass closure ratio validation for ISRU economics
- rq-0-45 Autonomous replication failure modes across generations
- rq-0-47 Sunshield deployment architecture for L4/L5 cryogenic storage
- rq-0-52 Low-thrust trajectories and cycle cadence to candidate NEAs
- rq-0-55 Water electric propulsion: does it close Phase 0 transport?
- rq-0-58 Phase 1 material demand for Phase 0 output
- rq-0-59 Phase 0 → Phase 1 delivery node
- rq-0-61 Phase 0B delivered cost per kg versus Earth supply
- rq-0-63 Integrated schedule for Phase 0A, the gates and the 0B ramp
- rq-0-79 Can ground facilities plus a cluster model take MW-class EP (T01) to TRL 6, and what would a flight subset cost?
- rq-0-80 What sampling and assay evidence bounds a target
- rq-0-84 What confidence do the Phase 0 contingency rates buy, and is 0A within the D-01 assumption?
- rq-0-85 What fraction of handled regolith escapes the target, by particle size and release speed?
- rq-0-86 How do the target
- rq-0-88 What launch energy should the scouts be designed for?
- rq-0-89 Which limit should give way: tug Δv, cycle time or number of stations?
- rq-1-2 Station-keeping propellant budget vs solar radiation pressure
- rq-1-6 Swarm collision probability and avoidance
- rq-1-12 In-space vs Earth manufacturing transition point
- rq-1-13 Thermal management at 0.5 AU or closer
- rq-1-17 Dust and debris management for optical sensors
- rq-1-19 Optimal orbital location trade analysis
- rq-1-20 Nuclear vs solar power decision for Assembly Node
- rq-1-24 Swarm coordination architecture at scale (millions of units)
- rq-1-25 Orbital capture architecture definition
- rq-1-29 Carrier/sabot reuse logistics
- rq-1-34 Refueling concept of operations
- rq-1-36 Standard depot orbit selection
- rq-1-37 Propulsion/actuation authority for station-keeping
- rq-1-39 Cluster coordinator rotation duty cycle
- rq-1-44 Minimum Viable Photovoltaic Production Rate
- rq-1-45 UMG Silicon Viability for Collector Cells
- rq-1-46 In-Space Thin-Film Deposition Economics Crossover
- rq-1-47 High-fidelity 3D FEA validation of membrane flutter boundaries
- rq-1-48 Reinforcement learning deployment optimizer and 100K+ unit scalability
- rq-1-49 Mercury as a self-replicating factory pathway for swarm materials
- rq-1-50 Lunar regolith processing for Dyson swarm materials
- rq-1-51 Lunar electromagnetic launch systems for material export
- rq-1-52 How early can Phase 1 start?
- rq-1-53 What are the lunar mass drivers for, and when are they needed?
- rq-1-54 Will a pressed lunar package survive launch and capture?
- rq-2-7 Optimal depot spacing and logistics architecture
- rq-2-9 Drone thermal management inside 1 AU
- rq-2-17 Fleet coordination constraints at scale
- rq-2-19 Swarm thermal signature management and detectability implications
- rq-2-20 Swarm operational threshold for meeting humanity
- rq-2-21 Swarm Programming Language Scalability
- rq-2-22 Minimum Inter-Unit Communication Bandwidth
- rq-2-23 GW-Scale Space-to-Earth Power Transmission Efficiency
- rq-2-26 InGaN Bandgap Tunability for Heliocentric Optimization
- rq-2-27 Collective Estimation with Communication Latency
- rq-2-29 Meteoroid Stream Hazards from Asteroid Mining
- rq-2-30 Megaswarm collisional cascade timescales and long-term survivability
- rq-2-31 Planetary gravitational perturbations on century-scale swarm stability
- rq-2-32 Comparative feedstock economics across multiple material sources
- rq-2-33 Where should the power relays be, how big, and how many?
- rq-2-34 How many factories should copy themselves, and when should copying stop?
- rq-2-35 How should the ground receivers be built up, and who has to say yes?
- rq-2-36 Can a collector membrane send a laser beam across 1.7 AU?
- rq-2-37 Which route should bring space power to Earth first: swarm, geostationary arrays or ground solar?
- rq-2-38 What would it take to catch 1% of the Sun's light?
- rq-3a-2 Self-replication closure threshold for autonomous manufacturing foundries
- rq-3a-3 Inter-layer latency and consensus protocols for light-hour scale distributed computing
- rq-3a-5 Gas giant atmospheric mining feasibility for swarm construction
- rq-3b-3 Thermonuclear jet helium isotope economics and fuel cycle optimization
- rq-3b-4 Planetary orbit stability during stellar acceleration
- rq-3b-5 3D MHD modeling of solar chromosphere mass lifting

### B. Model first, then a test (26)

- rq-0-1 Optimal spectrometer resolution vs. mass/power tradeoff
- rq-0-5 Asteroid composition algorithm validation
- rq-0-6 Regolith behavior during microgravity excavation
- rq-0-7 Anchoring technology reliability across asteroid types
- rq-0-11 Scaling microgravity metallurgy to industrial production
- rq-0-12 Optimal zone refining process in zero-g
- rq-0-17 Efficient large cargo transfer in microgravity
- rq-0-24 In-space manufacturing of array structures
- rq-0-26 Dual counter-rotating bucket-wheel excavation for microgravity torque balancing
- rq-0-33 Industrial-scale microgravity electrolysis gas-liquid separation
- rq-0-35 Radiation shielding mass requirement validation for crew modules
- rq-0-42 Autonomous excavation adaptation to voids and heterogeneous material
- rq-0-48 MLI long-duration performance and degradation at L4/L5
- rq-0-49 Cryocooler scaling from milliwatt to hundred-watt class for space ZBO
- rq-0-56 No-melt Fe-Ni refining routes (carbonyl, H₂ reduction): yield and reagent recycling
- rq-1-4 High-voltage arc fault behavior in plasma environment
- rq-1-5 Deployment reliability for origami-folded membrane structures
- rq-1-8 High-voltage arcing prevention on ultra-thin substrates
- rq-1-15 Thruster plume and outgassing contamination control
- rq-1-22 Autonomous assembly reliability target (95%+)
- rq-1-28 Foundation and recoil management for mass drivers
- rq-2-1 Multi-kilovolt arc management in kilometer-scale membranes
- rq-2-5 In-space manufacturing readiness for kilometer-scale structures
- rq-2-10 Drone self-cleaning and contamination control
- rq-2-16 Radiator durability and contamination over decades
- rq-2-28 Retrodirective Phase Coherence at Scale

### C. Test only (26)

- rq-0-9 Electrostatic charging effects on mechanisms
- rq-0-13 Slag management and recycling in microgravity
- rq-0-15 Achievable silicon purity for solar cells
- rq-0-34 Storable propellant alternatives from asteroid organics
- rq-0-36 In-situ crew module kit manufacturing feasibility
- rq-0-39 Target asteroid subsurface mechanical property characterization
- rq-0-44 In-situ semiconductor fabrication feasibility from asteroid feedstock
- rq-0-50 Target asteroid class and recoverable product grade
- rq-0-51 Beneficiation ratio for native Fe-Ni in microgravity
- rq-0-54 MW-class electric propulsion: life, thermal load and plume compatibility
- rq-0-60 High-voltage power tethers on abrasive regolith: insulation life
- rq-1-1 Thin-film PV radiation degradation rates at 0.3-0.5 AU
- rq-1-9 Perovskite cell space qualification for multi-year operation
- rq-1-14 Optimal joining technology mix for solar collector structures
- rq-1-23 Manufacturing waste and contamination management
- rq-1-26 In-situ conductor production feasibility
- rq-1-27 Optimal superconducting coil operating temperature
- rq-1-30 EMI and lunar dust charging effects
- rq-1-31 Argon/krypton propellant viability for Hall thrusters
- rq-2-2 Thin-film substrate long-term UV degradation
- rq-2-11 Cold-welding and mechanism degradation
- rq-2-14 Space-based silicon purity achievement
- rq-2-15 Thin-film material selection (polymer vs inorganic)
- rq-2-18 Vacuum dust/particulate control for manufacturing
- rq-2-24 Graphene/MoS2 Space Qualification
- rq-2-25 Metamaterial Light-Trapping Radiation Survival

### D. Literature, panel or people (39)

- rq-0-20 Xenon propellant sourcing at scale
- rq-0-28 In-situ resource utilization cost methodology validation
- rq-0-29 Governance structure for multi-century, volunteer-driven global coordination
- rq-0-32 Crew presence frequency for propellant system tending
- rq-0-37 Regulatory and liability framework for project-specific human-rating standard
- rq-0-41 Fleet-level contamination acceptability threshold for excavation operations
- rq-0-46 Post-scarcity economic valuation frameworks for self-replicating systems
- rq-0-53 Electric propulsion propellant supply audit (iodine, argon, krypton, xenon)
- rq-0-57 Delivered cost per kg to NEA sites and SEL1
- rq-0-65 Which risk class should apply to the eight technologies the panel split on (T02, T10, T14, T15, T22, T24, T25, T26)?
- rq-0-66 Must T11, T18, T09, T12 and T20 be at TRL 6 at KDP-0B?
- rq-0-67 May the economics gate pass 0B at a cost above Earth supply (a capability premium R), or does any premium need a separate owner decision?
- rq-0-68 What do 
- rq-0-69 Should the month-180 sunset trigger the fallback automatically, or be a planning boundary?
- rq-0-70 After a failed licence gate, may 0B be redesigned and reapplied, or does failure end 0B?
- rq-0-71 Should TRL 6 demonstrations carry a fixed scale-extrapolation limit (e.g. ≤ 10×) or none fixed in advance?
- rq-0-72 How should the headline TRL of a composite technology be set: capped by its weakest critical part, or assessed on the integration?
- rq-0-73 What TRL milestone should the rendezvous scouts and their sampling payload meet, and when?
- rq-0-74 How should D-02
- rq-0-75 Which path should take the MW-class SEP cluster (T01) to TRL 6: ground modules plus a cluster model, or a flight subset?
- rq-0-76 How do agencies set composite TRLs, scale limits for TRL 6 and the readiness of flown experiments?
- rq-0-77 Does each split technology have a credible, costed fallback that keeps 0B production viable?
- rq-0-78 How far have space and process technologies been extrapolated from test to flight or plant, and where did scale-up fail?
- rq-0-81 What counts as bankable demand for Phase 0 output, and what nameplate capacity does it justify?
- rq-0-82 Which cost statistic should the economics gate use, and how do public programmes authorise an above-market capability premium?
- rq-0-83 What do programme sunsets, option preservation and licence reapplication cost and take in practice?
- rq-0-87 Which BOM line owns programme management, systems engineering and mission assurance, and how long is 0A?
- rq-1-11 Swarm-level power architecture and end-use
- rq-1-16 Autonomy certification for fully autonomous assembly
- rq-1-18 Tile/Collector interface finalization
- rq-1-21 Feedstock acquisition and ISRU transition timeline
- rq-1-33 End-of-life disposal protocol for orbital tugs
- rq-1-35 Non-cooperative target capture capability
- rq-1-40 Slot reallocation governance protocol
- rq-1-41 Software update strategy at scale
- rq-1-42 End-of-life disposal for failed swarm nodes
- rq-2-3 Collision avoidance certification for billion-unit swarms
- rq-2-6 Power export interface standard
- rq-2-8 Autonomous repair authority limits
