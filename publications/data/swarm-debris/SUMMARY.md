# A-038: what one hit does to the swarm, and which limit follows

## Design (2026-12-24, written before the code)

**Decision.** The allowed rate of first hits, now one in a million per unit per year without a basis, and with it the
25 km spacing. The plan changes if (a) one hit causes one or more further hits at some swarm size, (b) the limit that
follows from losses gives another spacing, or (c) faults that strike a whole cluster ask for more than 25 km.

**Unit.** 50,000 m2 at 0.7 AU, 23 / 31 / 44 t (P10 / P50 / P90), same input table as A-024. The consensus specification of
bom-2-1 says 1,000-5,000 m2 and 225-2,500 kg; the 31 t is ours, from film, an emitter sheet and a bus with assumed masses.

**Quantities**
1. Contact speed between neighbours; how much film that energy can tear; how many pieces that can free. The same for a
   servicer, a meteoroid and a burst tank.
2. Further hits per object, near (inside the cluster, first weeks) and far (round the ring, years), for whole derelict
   units and for pieces of 10 m, 1 m, 0.1 m and thin loose layers. Together a table "objects made per object"; its
   largest eigenvalue is the multiplication factor. Below 1 a chain dies out.
3. A balance over 300 years of working units, derelicts and pieces, with and without removal of derelicts.
4. The limit from losses: hits may add at most 1% to normal replacement (failures plus wear). 0.1% and 10% are also shown.
5. A cluster of 100 without control: hits against coasting time and spacing, for four safe states.

**Equal terms.** Same draws for every spacing, swarm size and measure.

**Left out, and the direction.** Bending and tangling of sheets (unknown). Pieces charged by the solar wind (small pieces
only). Resonances with Venus (dilutes pieces, so we look worse than it is). Mining debris (rq-2-29; looks safer than it is).

**Hand calculation**
- A unit adrift at 15 um/s2 reaches a neighbour at 2 km with sqrt(2 a D) = 0.24 m/s, at 25 km with 0.9 m/s. That is
  0.01-0.1 J per kg of collector. The fragment model for low orbit starts complete breakup at 40,000 J/kg: a factor of
  about a million away. It does not apply.
- Film still tears: 25 um polyimide needs 0.07 N, 125 um 0.58 N, so ~1 J per metre. A contact of 1-10 kJ can pay for
  0.1-1 km of tear if a tenth goes into tearing: about ten pieces of 10 m or a hundred of 1 m.
- Bare film weighs 0.2 kg/m2, a whole unit 0.6. Light pushes a loose piece about three times as hard. Its size does not
  matter, only its thickness. It leaves the flat sheet backwards at ~3e-5 m/s2 and is 20 m behind it after 20 minutes.
  To reach a neighbour in that time it needs 2 m/s at 2 km and 20 m/s at 25 km. Contacts are slower than that.
- After one orbit (214 days) a piece is back at the ring, about a million km further along. Chance to hit per object
  and year for 100,000 units: units x area x speed / volume = 1e5 x 5e4 m2 x 60 m/s / (6.6e11 x 1e8 x 2e6 m3) ~ 1e-7.
  For 10 million units ~1e-5. A hundred pieces for a century: 1e-3 and 0.1. So below 1, but not by much for ten million units.
- Two failures per 100 units a year, never removed, are 2 derelicts per working unit after a century. At 1e-5 a year each,
  with ten million units, that is ~2e-5 hits per unit a year: more than the limit of 1e-6, at any spacing.
- Whole cluster adrift: tumbling units cross 25 km in 16 hours, units that all face the Sun and differ by 1% in 5 days.

---

# Results (2026-12-24)

From `results.json`. Ranges are P10 / P50 / P90 over 64 input sets. Screening model; many inputs are judgement, marked "assumed" in
the script. "Factor" is the number of loose objects (units or pieces) that one loose object makes in 100 years. It counts the striking
object itself again after each hit, so it is a little high.

## Short answer

1. **One hit stays one hit.** The factor is far below 1 at every spacing from 1 to 50 km and for 100,000, 630,000 and 10 million
   units. At 25 km it is 0.00004 / 0.00008 / 0.0008 (median, by swarm size); the highest value in any draw is 0.33, at 1 km.
2. **The limit of one in a million is about a thousand times too strict, if lost units are what counts.** Hits add 1% to normal
   replacement at 1.1 in 1,000 per unit per year (0.8-1.4). Proposed limit: **1 in 10,000**, which adds 0.1%.
3. **25 km can stay, but as a margin, not as a need.** Single failures alone allow 1-1.5 km. Cluster faults without any
   measure ask for 5-7 km at 1 in 10,000, and 3 km at 1 in 1,000. One six-day outage per cluster every year would ask for 20-35 km.
4. **Faults that strike a whole cluster decide the spacing, not debris.** In three days without control about 7 of 100 units are
   struck at 2 km, 0.7 at 5 km, 0.014 at 15 km. At 25 km we saw too few to count (below ~0.003).
5. **Best measure: turn edge-on to the Sun and switch the laser off.** It lowers hits about a hundredfold, as long as units
   can hold that attitude to a few degrees.

## One hit

| Spacing | Speed at contact, m/s | Energy, J per kg | Pieces of 10 m / 1 m / 0.1 m (median) |
|---|---|---|---|
| 2 km | 0.08 / 0.11 / 0.20 | 0.006 | 0.05 / 0.5 / 5 |
| 5 km | 0.12 / 0.17 / 0.30 | 0.014 | 0.1 / 1 / 13 |
| 15 km | 0.22 / 0.28 / 0.50 | 0.04 | 0.4 / 4 / 38 |
| 25 km | 0.28 / 0.37 / 0.62 | 0.07 | 0.6 / 6 / 64 (P90: 3 / 26 / 256) |
| 50 km | 0.44 / 0.53 / 0.84 | 0.14 | 1.3 / 13 / 133 |

- **The fragment model for low Earth orbit does not apply.** Complete breakup starts at 40,000 J/kg. A contact here has 200,000 to
  7 million times less. "Low speed" in its tests is 1,500 m/s. So we count tears: energy, share that tears, work per metre.
- What comes loose is mostly **two whole units adrift**: the one that failed and, with 80% (assumed), the one it touched.
- More distance makes a contact a little harder but much rarer.
- **Fast objects.** Meteoroids above 1 g strike each unit 0.013 times a year, above 100 g 3 in 100,000, above 1 kg 1.3 in a
  million (beyond the tested range of the flux formula). They mostly make a clean hole of about 1.4 times their own size.
  If all the energy they can leave in the film tore at the same share as in a slow contact, a 100 g one would free up to 200 pieces of
  10 m. That is an upper bound; the only tear test we found, a 0.6 mm needle in polyimide film, showed no tear growth.
  A servicer at 350 m/s or a burst xenon tank gives the same order: 135-170. Even then only about 0.002-0.005 other units stop in a
  century at 2 km and 0.0003-0.0004 at 25 km, with 10 million units (medians).

## Where pieces go

- Light pushes all film of the same thickness equally, whatever its width. Only thickness counts. Bare film is pushed about three
  times harder than a whole unit and leaves the sheet backwards. Nothing flies behind a flat sheet.
- **Neighbours struck per loose object in the first weeks:**

| | 2 km | 5 km | 15 km | 25 km | 50 km |
|---|---|---|---|---|---|
| whole unit, nobody reacts | 0.09 | 0.013 | 0.0015 | 0.0005 | 0.00006 |
| whole unit, neighbours react | 0.007 | 0.0002 | 0.00002 | 0.000005 | 0.000001 |
| piece of film (cannot be dodged) | 0.003 | 0.0005 | 0.00005 | 0.00002 | 0.000005 |

- **Later** every object comes back to the ring once per orbit. The chance to strike something is about 2 in 100 million a year for a
  whole unit with 100,000 units, 2 in a million with 10 million (P10-P90 0.3-6). Spacing plays no part here.
- Speeds are then 40 m/s for whole units, 20 m/s for film, 640 m/s (370-1,240) for thin layers that peel off. Dust below about 1 µm is
  blown out of the solar system (search summary) and was not followed.

## Further hits

| Factor, 100 years (P10 / P50 / P90) | 100,000 units | 630,000 | 10 million |
|---|---|---|---|
| 1 km | 0.06 / 0.12 / 0.23 | same | same |
| 2 km | 0.004 / 0.010 / 0.03 | same | same |
| 5 km | 0.0004 / 0.0012 / 0.0017 | same | 0.0007 / 0.0016 / 0.003 |
| 15 km | 0.00005 / 0.0001 / 0.0002 | 0.0002 | 0.0002 / 0.0008 / 0.002 |
| 25 km | 0.00002 / 0.00004 / 0.00007 | 0.00003 / 0.00008 / 0.0002 | 0.0001 / 0.0008 / 0.002 |
| 50 km | 0.00001 / 0.00002 / 0.00004 | 0.00005 | 0.0001 / 0.0007 / 0.002 |

**Flakes do hit more often.** Counting every touch by a flake of 0.1 m, one contact at 2 km with 10 million units is followed
by 0.8 touches in a century (0.06-4.6), so that count can pass 1. A flake of 2 grams at 20 m/s has less than 1 J. It does not
stop a unit and hardly frees anything, so the chain still ends.

**Swarm size at which the factor reaches 1** (25 km, one ring): 14 billion units (5-94) over 100 years, 5 billion (1.7-31) over
300 years. The plans on the table are 500 times smaller or more. "Billions of units" in the specification is not.

**Units that fail and are left** (2% a year, 25 km). Units stopped by loose objects, per working unit per year, median:

| | 100,000: year 100 / 300 | 10 million: year 100 / 300 |
|---|---|---|
| failed units removed in a year | 2e-10 / 2e-10 | 2e-8 / 2e-8 |
| never removed | 3e-8 / 9e-8 | 3e-6 / 9e-6 |
| never removed, worn-out units left too | 1e-7 / 4e-7 | 1.3e-5 (P90 4e-5) / 4e-5 (P90 1.2e-4) |

Even the worst case stays below 1 in 10,000 for a century. But then flakes strike each of 10 million units 0.002 times a year in
year 100 and 0.05 (P90 0.6) in year 300, and rising faster than in proportion. So removing dead units is needed for a swarm that must
last centuries at millions of units, not for the first century at 100,000.

## The allowed rate

Normal replacement is 8.3% of the units a year (6.7-9.8): 2% failures plus wear over 10-25 years. One first hit costs 0.8 further
units (0.6-0.9), because the failed one was lost already.

| Hits may add to replacement | First hits per unit per year | Units a year, of 100,000 | Spacing, single failures, neighbours react | Nobody reacts |
|---|---|---|---|---|
| 0.1% | 1.1 in 10,000 (0.8-1.4) | 11 | 1 km (1-1.5) | 13 km (8-20) |
| **1%** | 1.1 in 1,000 (0.8-1.4) | 110 | 1 km or less | 3.4 km (2.2-4.7) |
| 10% | 1.1 in 100 | 1,100 | 1 km or less | 1 km or less |

The share itself is a choice. What the model shows is that the chain does not force a lower one. For scale: a meteoroid
above 1 kg strikes each unit about as often as the old limit allows for neighbours.

## Faults that strike a whole cluster of 100

Units struck, per 100, by days without control (flat sheet):

| | 2 km: 1 / 3 / 6 d | 5 km: 3 / 6 / 30 d | 15 km: 3 / 6 / 30 d | 25 km: 6 / 30 d |
|---|---|---|---|---|
| tumbling | 0.9 / 2.9 / 4.0 | 0.3 / 0.6 / 0.7 | 0.007 / 0.03 / 0.08 | 0.006 / 0.03 |
| facing the Sun, laser off | 0.6 / 6.8 / 8.0 | 0.7 / 1.2 / 1.3 | 0.014 / 0.11 / 0.17 | 0.03 / 0.05 |
| edge-on, laser off | 0 / 0 / 0.03 | 0 / 0.001 / 0.008 | 0 / 0 / 0.001 | 0 / 0.001 |
| edge-on, pointing 10 degrees off | 0.03 / 0.25 / 0.4 | 0.03 / 0.06 / 0.08 | 0.001 / 0.005 / 0.009 | 0.001 / 0.008 |
| facing the Sun, block of units | 2 / 16 / 17 | 1.7 / 2.7 / 2.8 | 0.03 / 0.2 / 0.3 | 0.06 / 0.1 |

Values below ~0.003 rest on three contacts or fewer.

| Fault | How often per cluster, a year | Hours without control | Hits per million unit-years at 2 / 5 / 25 km, tumbling |
|---|---|---|---|
| bad software update | 0.02 (0.003-0.1), assumed | 24 (2-144) | 220 / 12 / 0.1 |
| lost time signal | 0.05 (0.01-0.2), assumed | 12 (2-144) | 390 / 19 / 0.1 |
| solar storm | 0.2 (0.05-0.5), from two events at Venus Express | 36 (12-72) | 2,500 / 120 / 0.2 |
| loss of the coordinator | 0.02 (0.005-0.05) | 1 (0.1-24), assumed | 4 / 0.04 / 0 |
| all, tumbling | | | 3,100 / 150 / 0.5 |
| all, facing the Sun | | | 5,400 / 280 / 0.2 |
| all, edge-on | | | 0.2 / 0.01 / 0 |
| all, separate watchdog that shares 10% of the faults | | | 330 / 16 / 0.05 |
| all three measures, 10% fail to turn | | | 8 / 0.4 / 0.01 |

- **Facing the Sun is not the safe state people expect.** Small differences push units sideways, along the sheet, into each other. Edge-on,
  the same differences push them out of the sheet, where nobody is.
- **Staggered updates alone help little** (3,100 to 2,900), because storms and lost signals remain. They take away the software part
  (220 to 1).
- After six days a cluster has spread by 30-70 km, so formation has to be rebuilt whether or not anything was hit.

| Spacing needed (P10 / P50 / P90) | At 1 in 1,000 | At 1 in 10,000 |
|---|---|---|
| no measures, tumbling | 2.2 / 2.7 / 3.2 km | 3.9 / 5.3 / 6.0 km |
| facing the Sun | 2.4 / 3.2 / 4.0 km | 4.3 / 6.0 / 7.2 km |
| separate watchdog | 2 km or less | 2.3 / 2.9 / 3.4 km |
| edge-on, or all three | 2 km or less | 2 km or less |
| one six-day outage a year, tumbling / facing the Sun | 9 / 15 km | 20 / 35 km |

## What decides it, and what of that is assumed

- **Factor:** at 1-5 km the chance that a neighbour cannot react (**assumed**, 0.1-5%, from A-024) and the time it needs. At 25 km with 10
  million units the height over which objects spread out of the plane (rank correlation -0.87, **assumed** 300-50,000 km), then the
  share of energy that tears film (0.39, **assumed**).
- **Allowed rate:** the share we accept (a choice), the chance that a struck unit is lost (-0.62, **assumed**), collector life (-0.53,
  consensus), failure rate (0.47, specifications).
- **Cluster faults:** how often and how long (**mostly assumed**). The spacing follows only weakly: ten times more hits ask for
  about twice the distance.

## How we tried to break it

| Change | Median factor at 2 km / 25 km, 10 million units | Above 1? |
|---|---|---|
| base | 0.010 / 0.0008 | never |
| nobody reacts | 0.16 / 0.0014 | never |
| block, neighbours react | 0.019 / 0.0008 | never |
| **block at 1 km, nobody reacts** | 1.4 at 1 km; 0.33 at 2 km | **always at 1 km** |
| 300 years | 0.013 / 0.002 | never |
| 100 times more pieces | 0.03 / 0.02 | never |
| objects stay within 300 km of the plane | 0.016 / 0.005 | never |
| a touch of 10 J on a 60 m area stops a unit | 0.016 / 0.003 | never |
| all of the above changes to pieces and time together | 1.4 / 1.4 | **66% of draws**; never at 630,000 |

- So a runaway needs either units closer than about 1.5 km that cannot react, or ten million units with every doubtful input at
  its worst at once.
- Second methods: pieces against real neighbours instead of swept area (within 35%), free orbits against randomly placed units
  instead of the formula (the formula is 1-2.5 times higher, the careful side), a full cluster of 100 against pairs (within 30%).
- Half the time step: facing the Sun and pieces unchanged; tumbling 20% fewer hits. Two halves of the inputs: limit 1.13 and 1.05
  in 1,000.
- Published check: lunar impact flashes agree with the meteoroid flux within 25% at 30 g.
- Hand calculation: speeds were 2 times too high (many failures push only partly along the sheet). The rate after one orbit
  was 5 times too high for ten million units, because speed and time spent at the ring cancel. The factor is below 1 as expected.
  The estimate that abandoned units break the old limit at ten million units holds (4 in a million hits a year after a century).

## Limits

- No test of two large film sheets touching slowly was found. They may tangle, tow each other or tear. Assumed as above.
- Whole units strike when they come within a 380 m ball. Flat sheets are thinner, so these counts are high.
- Mean values over a ring with one flat layer. Units in several rings or at crossing orbits meet at km/s, and nothing here holds then.
  That is the case of the 41,000 years in the published study of uncontrolled swarms (arXiv 2504.21151), which we do not contradict.
- After centuries Venus may stir abandoned objects to higher speeds than used here. Not run.
- Charged dust, ageing film that crumbles, collisions between two pieces, servicer traffic rates, mining debris: not included.
- The limit counts units, not people, liability or trust. Someone who weighs those may keep a lower one.
- Same author as the runs; nobody outside has checked this. Drift paths come from the A-024 code, so an error there carries over.

## What it changes in the plan

| Item | Now | Proposed (a bet) | Reconsider when |
|---|---|---|---|
| Limit for first hits | 1 in a million per unit per year, no basis | **1 in 10,000** (0.1% extra replacement); 1 in 1,000 as the point where the plan must change | people work inside clusters; a contact test shows more than ~100 times the pieces; the swarm goes past a billion units |
| Spacing | 25 km | keep **25 km**; it is a margin. Not below 7 km without an edge-on safe state, never below 2 km | something is found that gains from closer units; clusters turn out to lose control for days every year |
| Flat sheet, nobody behind another | yes | stays; a block doubles the hits | |
| Safe state | not specified | edge-on, laser off, held without the main computer; separate watchdog; updates to 1-5% of a cluster at a time | a design study shows edge-on cannot be held to ~10 degrees |
| Dead and worn-out units | open (rq-1-42) | remove or reuse; urgent only for millions of units | |

At 25 km the total, cluster faults included, is about 1 in a million a year on average, so the old limit is roughly met there as well.

Collector size: the consensus specification of bom-2-1 says 1,000-5,000 m² and 225-2,500 kg; the plan and the simulators use 50,000 m²
and ~31 t (23-44), from assumed masses. **Proposed issue:** no specification describes the unit that the plan counts.
**Proposed issue:** no specification names a safe state for a unit that loses control.

## Proposed text for the question pages

**rq-2-30.** *Status: investigating.* "Does one collision set off the next? In our model it does not (A-038, December 2026). Neighbours meet at less than 1 m/s, a
hundred thousand times less energy per kilogram than it takes to shatter a satellite. What comes loose is a second drifting unit and some film, and sunlight
pushes the film out of the flat sheet. One loose object makes about 0.001 new ones in a century, even with ten million
units. A runaway needs units closer than about 1.5 km that cannot react, or billions of units. How film tears in a slow contact is our
assumption; nobody has tested it."

**rq-1-6.** "Our limit of one hit in a million units a year had no basis. Counted in lost units, 1 in 10,000 adds only 0.1% to normal replacement. At
that limit single failures need 1 to 1.5 km. What asks for more is a fault that strikes a whole cluster, such as a solar storm or a bad
update: 5 to 7 km without special measures. We keep 25 km as a margin. A cluster that loses control should turn edge-on to the Sun."

**rq-1-41.** "A bad update that reaches a whole cluster at 2 km strikes about 1 unit in 100 in a day and 3 to 7 in three days. Updating 1 to 5% of a cluster at a time takes this
risk away almost completely."

**rq-1-42.** "Left alone, failed units are no danger to a swarm of 100,000 for a century. With ten million units, removal starts to matter after a century or more."

## Site updates needed

Site commit 388fdee. Searched: one in a million, 1 in a million, 10⁻⁶, 1e-6, 2 km, 15 km, 25 km, 31 t, cascade, Kessler, debris, collision, spacing, apart; in
questions, posts, `src/lib/services`, `src/lib/explore`, `src/routes`, consensus texts, validations, publications, `film/`.

| Where | Says now | Should say | Kind |
|---|---|---|---|
| `src/content/research-questions/phase-1/rq-1-6-swarm-collision-probability.md:56` | our limit is 1 in a million; "not yet studied: debris, and faults that hit a whole group" | limit 1 in 10,000 with its basis; both studied; 25 km is a margin | edit |
| same file `:35` | below 10⁻⁶ is acceptable, "crewed spaceflight standards" | that limit has no basis for units without crew | edit |
| same file `:107` | cascade modelling is future work | done as a screening model (A-038) | edit |
| `src/content/research-questions/phase-2/rq-2-30-megaswarm-collisional-cascade-timescales.md:7`, `:56-65` | status open; no result | status investigating; proposed text above; billions of units is the size at which it can turn | edit |
| `src/content/research-questions/phase-2/rq-2-3-billion-unit-collision-avoidance.md:33` | one collision "at orbital velocities" can trigger Kessler syndrome | neighbours meet below 1 m/s; a runaway needs billions of units, very close units, or crossing orbits | edit |
| same file `:45` | asks which rate is acceptable | 1 in 10,000 per unit per year adds 0.1% to replacement | edit |
| `src/content/research-questions/phase-1/rq-1-24-swarm-coordination-architecture-scale.md:34` | 0.001% a year may set off a cascade | 0.001% is a tenth of the new limit and sets off nothing in our model | edit |
| `src/content/research-questions/phase-1/rq-1-41-software-update-strategy-scale.md:30` | limit 10⁻⁶; a bug "could cascade" | numbers for a bad update; proposed text above | edit |
| `src/content/research-questions/phase-1/rq-1-42-node-end-of-life-disposal.md:29` | dead units threaten the swarm at 10⁻⁶ | proposed text above | edit |
| `src/content/research-questions/phase-1/rq-1-37-propulsion-actuation-authority.md:29`, `rq-1-39-cluster-coordinator-duty-cycle.md:38`, `rq-1-40-slot-reallocation-governance.md:25` and `:33` | required 10⁻⁶ | the specification's limit; we propose 10⁻⁴ (rq-1-6) | edit, one clause |
| `src/content/research-questions/phase-1/rq-1-43-ml-trajectory-deployment-optimization.md:74` | 25 km is the working distance | still right | none |
| `src/content/blog/research/swarm-dynamics-station-keeping-collision-findings.md:19` (and `:63`, `:78`) | correction: safe distance near 15 km | 15 km belongs to the old limit; 5-7 km without measures at 1 in 10,000; the plan keeps 25 km | dated correction |
| `src/content/blog/research/megaswarm-lifetime-lacki-review.md:49`, `:65` | rq-1-6 "answered", 10⁻⁶; threshold for a cascade unknown | first estimate of that threshold, link to rq-2-30 | dated correction |
| `static/content/bom-specs/phase-1/swarm-control-system/consensus.md:29`, `:69` | target 10⁻⁶ per node-year; disposal open | dated record: leave the target, add a dated note with the new limit, the safe state and the disposal result | dated note |
| `static/content/bom-specs/phase-1/collector-units/consensus.md:59` | which spacing prevents cascading collisions? | dated note with the answer | dated note |
| `src/content/validations/index.yaml:166` (val-008) | below 10⁻⁹ at 10 km, unvalidated | A-024 gives about 2 in a million at 10 km from single failures alone: contradicted by our own model, still no outside data | edit |
| `src/lib/services/simulation/swarm-dynamics/collision-model.ts:24`, `:66`, `:211-250` | safe spacing at 1e-6; cascade function with 100 pieces per hit and "drag" that clears 5% a year | wrong physics for this orbit (no drag); replace with curves from `swarm-debris` and `steering-swarm`. The cascade function has no caller outside its module | simulator repair |
| `src/routes/questions/{swarm-collision-probability,station-keeping-propellant-budget,propulsion-actuation-authority}/simulator/+page.svelte:48` | notice: units do not steer | same; the replacement no longer waits on A-038 | replacement |
| `src/lib/explore/CONSENSUS-ISSUES.md:501` (CI-51) | "2 km misses the collision limit, about 15 km meets it" | add: that limit had no basis; see A-038 | dated note |
| `SITE-UPDATES.md` S-05, S-06 | wait on A-038 | no longer wait on it | edit |
| Explorer scene, films (`film/src`, README, PHASING), publications page | no spacing, limit or cascade claim found | - | none found |

## Sources

Opened in full text: fragment model equations, arXiv 2111.12196 (eq. 6-8); impact tests at 1.5 and 4.4 km/s, NTRS 20070026093; holes and needle test in
polyimide film, JATIS 8(4) 044006; meteoroid flux coefficients, arXiv 2511.04740 (eq. 12-15); lunar flash check, arXiv 2612.02610. Abstract: arXiv 2504.21151.
Search summaries only: Kapton tear strength (DuPont data sheets), dust density with distance (Helios), size of dust blown out, Venus
Express star trackers 2006 and 2012, Galileo outage 2019, GPS January 2016, generic share of common causes (NASA slide). Project: A-024, bom-1-7,
bom-2-1, `swarm_buildup_model.py`.

## Reproduce

    cd publications/scripts      # needs publications/data/steering-swarm/parts from A-024
    for a in speed near second check; do python run_swarm_debris.py $a; done            # 98, 67, 105, 46 s
    for i in 0 1 2 3 4 5 6; do python run_swarm_debris.py group $i; done                # 73-148 s each
    python run_swarm_debris.py finish                                                   # ~5 s
    python -m pytest tests/test_swarm_debris.py                                         # 13 tests, ~5 s

About 17 minutes in all on a busy machine, one process.
