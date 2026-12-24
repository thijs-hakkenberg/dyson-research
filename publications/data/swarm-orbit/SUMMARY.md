# A-037: how far from the Sun should the swarm fly?

Questions rq-1-19 (orbit) and rq-1-13 (heat), issue CI-61. Screening model.

## Design (2026-12-24, written before the code)

**Decision.** Does the reference orbit of the collectors move from 0.70 AU?

**What would change it.** Either of these moves the bet to another distance:
- 0.70 AU needs something we cannot do: a steering effort beyond the thruster, or units that meet Venus;
- another distance is better by 5% or more in cost per MWh in at least two thirds of the draws, and not worse in collectors
  built per year. Collectors per year count because wear sets the number of factories (plan, finding 3).

If neither holds, all distances in the flat part are equal in cost and the calmer orbit is the better bet.

**Compared:** 0.55, 0.60, 0.65, 0.675, 0.70, 0.75 and 0.80 AU. 0.75 and 0.80 lie outside Venus. A fine sweep from 0.55 to 0.80
finds resonances. Beside it: a ring tilted by 5 and 10 degrees and a slightly eccentric ring.

**Quantities**
1. Orbit, 100 years, with Venus, Earth, Jupiter, light pressure and laser recoil: wander in and out, along the ring, closest
   approach to Venus; m/s a year to stay with neighbours and, separately, to keep a fixed place.
2. Film: temperature, efficiency, life relative to 0.70 AU.
3. Output per m2 and per kg, receiver size, share of the time the Sun or Venus blocks the view.
4. Speed change from Earth and between ring and depot; units that fit in one flat sheet at 25 km.
5. Collectors, mass and cost per delivered W, cost per MWh and collectors built per year, against 0.70 AU.

**Equal terms.** The same 20,000 draws, prices, transmitter and ground station at each distance. Life is set at 0.70 AU (consensus
10-25 years) and scaled from there, so the consensus life is not favoured or punished at the reference.

**Left out, and the direction.** Gain of cells in stronger light (~1% for 0.60, favours closer). Dust hits rising towards the Sun
(favours farther). Time value of a longer trip (favours farther). Film that fails suddenly above a temperature (tested apart).

**Hand calculation**
- Film: 2,778 W/m2, absorbs 0.90, makes 0.30, sheds from two faces with a mean of 0.79: 369 K at 0.70; 383 K at 0.65; 399 K at 0.60.
- Across 25 um of polyimide 1 kW/m2 gives ~0.2 K, so both faces are equally warm.
- Output per m2 at 0.65: 1.16 more light, ~4.5% less from heat, so ~1.11. About 10% fewer collectors.
- Wear by heat and light, 0.6 eV and light to the power 0.72: 2.3 times faster at 0.65, ~5 times at 0.60. If that is 40% of
  the wear, life falls by a third at 0.65. So more collectors per year, not fewer.
- Film is only ~2.5 of ~15 $ per W, so cost per W should move by a few per cent only.
- Laser recoil is 2.2 um/s2, or ~70 m/s a year if it had to be cancelled. It turns once per pass of the Earth (1.4 years), so a
  free ring is pushed to and fro by millions of km along its track, all units nearly alike.
- Low thrust from Earth's distance: difference of circular speeds, 5.8 km/s to 0.70, 7.2 to 0.65, 8.7 to 0.60.
- One row at 25 km round 0.70 AU holds 26 million units. Room cannot decide.

The study first ran 0.55-0.80 AU as designed. Cost kept improving outwards, so 0.81, 0.85 and 0.90 were added, and 0.81 replaced
0.80, which sits on a resonance with Venus. That choice was made after seeing results; the decision rule was not changed.

---

# Results (2026-12-24)

Screening model. Ranges are P10 / P50 / P90 of 20,000 draws unless stated. All numbers are in `results.json`.

## Short answer

1. **Move the reference orbit out, to about 0.81 AU, not in to 0.65.** This is a bet, and the wear of the film carries it.
2. **0.68-0.79 AU is a bad place because of Venus.** There a ring scatters within a century. It stays orderly without steering near
   0.55-0.62, 0.65-0.66, 0.80-0.85 and 0.87-0.91 AU. Avoid 0.63 AU (two orbits per Earth year: units swing 5 million km) and 0.86.
3. **Building the swarm costs nearly the same everywhere** from 0.55 to 0.85 AU: within 4% per delivered watt at the median.
   Sunlight gained near the Sun is lost to heat and propellant, and most of the cost is relays and ground stations.
4. **So film life decides.** In our wear model film lasts 1.8 times (1.5-2.3) as long at 0.81 as at 0.70, and 0.6 times (0.45-0.71) at 0.65.
   Then 0.81 costs 9% less per MWh (4-16%) and 0.65 costs 19% more (9-36%).
5. **The price of 0.81:** 17% more collectors in service (12-21%), 13% more receiver area on the relays, and 15% less power from
   the first 100,000 units. But a third fewer collectors have to be built each year, and that sets the number of factories.
6. **If distance does not affect film life, the order turns round**, but the gap is small: 0.65 is then 1% cheaper than 0.70, and
   0.81 is 3% dearer. The bet risks about 3% to gain about 9%, and the calm orbit comes with it.

## The comparison

| | 0.60 | 0.65 | **0.70** | 0.75 | **0.81** | 0.85 |
|---|---|---|---|---|---|---|
| **Orbit, 100 years, no steering** | | | | | | |
| Swing in and out, million km | 0.75 | 0.82 | 1.1 (0.9-2.1) | 1.3 | 0.76 | 0.79 |
| Swing along the ring, million km | 1.9 | 2.4 | **130 (35-310)** | 62 | 2.2 | 2.6 |
| Closest approach to Venus, million km | 17.8 | 10.4 | **2.3** | 2.6 | 12.4 | 18.3 |
| Neighbours 6,580 km apart: nearest, km | 6,460 | 3,640 | **12** | 33 | 5,800 | 6,350 |
| ... farthest, km (median pair) | 6,660 | 6,990 | **89 million** | 12 million | 6,690 | 6,730 |
| Steering next to a sister unit, m/s a year | 8.4 | 7.4 | 6.6 (2.6-15) | 5.9 | 5.2 | 4.9 |
| Exact fixed place, planets only, m/s a year | 3.5 | 5.2 | 11 | 9.4 | 5.2 | 4.6 |
| Exact fixed place, with laser recoil | 92 | 79 | 72 | 61 | 49 | 44 |
| Highest pull of the planets, um/s2 (thruster: ~3.3) | 1.1 | 3.0 | **35** | 26 | 2.2 | 1.1 |
| **Film** | | | | | | |
| Temperature, K | 411 | 392 | 375 (361-391) | 361 | 345 (332-360) | 335 |
| Life against 0.70 | 0.28 | 0.59 | 1 | 1.40 | 1.76 | 1.93 |
| Sun hours in 20 years, thousands | 487 | 415 | 358 | 312 | 267 | 243 |
| **Output** | | | | | | |
| Electricity made, W per m2 | 896 | 819 | 749 | 686 | 618 | 578 |
| Electricity made, W per kg of collector | 1,260 | 1,220 | 1,180 | 1,130 | 1,090 | 1,050 |
| Light receiver on the relay, km | 6.1 | 6.3 | 6.5 | 6.7 | 6.9 | 7.1 |
| Sun hides the unit from Earth, share of time | 0.39% | 0.38% | 0.36% | 0.35% | 0.33% | 0.32% |
| Within 2 degrees of the Sun's edge | 4.2% | 3.9% | 3.6% | 3.4% | 3.1% | 3.0% |
| Earth on the shaded side | 30% | 27% | 25% | 23% | 20% | 18% |
| **Travel** | | | | | | |
| Electric tug from Earth escape, km/s | 8.7 | 7.2 | 5.8 | 4.6 | 3.3 | 2.5 |
| Units in one row at 25 km, millions | 22.6 | 24.4 | 26.3 | 28.2 | 30.5 | 32.0 |

Full ranges are in `by_distance`. Venus hides at most 0.005% of the ring at any distance.

Against 0.70 AU (median, P10-P90; share of draws in which it beats 0.70):

| | 0.60 | 0.65 | 0.75 | **0.81** | 0.85 |
|---|---|---|---|---|---|
| Collectors in service | 0.86 (99%) | 0.93, 0.91-0.96 (100%) | 1.08 (0%) | 1.18, 1.12-1.21 (0%) | 1.24 (0%) |
| Mass per W | 1.06 (2%) | 1.02, 1.01-1.04 (3%) | 0.98 (91%) | 0.97, 0.94-1.00 (87%) | 0.97 (84%) |
| Cost to build per W | 0.99 (70%) | 0.99, 0.98-1.01 (75%) | 1.01 (18%) | 1.03, 0.99-1.05 (15%) | 1.04 (13%) |
| Cost per MWh | 1.73 (0%) | 1.19, 1.09-1.36 (0%) | 0.93 (100%) | **0.91, 0.84-0.96 (100%)** | 0.91 (98%) |
| Collectors built a year | 3.1 (0%) | 1.59, 1.31-2.07 (0%) | 0.76 (100%) | **0.66, 0.50-0.81 (100%)** | 0.64 (100%) |

Best of all nine distances on cost per MWh: 0.81 in 41% of draws, 0.85 in 26%, 0.90 in 26%, 0.75 in 7%, 0.70 in 0.05%, closer in none.
The rule in the design (at least 5% cheaper, not more built a year) is met by 0.81 in 81% of draws; it asked for two thirds.

## Where the winner changes

- **Film life.** 0.65 costs the same as 0.70 only if its film lasts 97% as long (92-105%): wear may then grow no faster than distance
  to the power -0.4, while sunlight itself grows with -2. For 0.81 the film has to last 11% longer than at 0.70 (-4 to +27%).
- **Very durable film.** With our wear model, 0.81 stops paying when film at 0.70 AU lasts about 50 years, and 0.65 starts to pay at
  about 137. The consensus says 10-25.
- **A limit on temperature**, with life otherwise equal. A film that may not pass a limit must lean away from the Sun, and then a closer
  orbit gives nothing. Below **359 K (86 C)** 0.81 beats 0.70. Above **387 K (114 C)** 0.65 does. At 358 K, the usual perovskite test temperature
  of 85 C, 6% of draws stay below the limit at 0.70 AU without leaning, and 88% at 0.81.

## What decides it, and what of that is assumed

Rank correlation with the cost ratio 0.65 to 0.70: activation energy 0.61, share of wear due to heat and light 0.51. For 0.81:
share of heat 0.44, film life 0.39, emitter mass 0.34, price of propellant 0.33.

| Input | Range | Basis |
|---|---|---|
| Share of wear from heat with light at 0.70 AU | 15 / 40 / 75% | **assumed; the most doubtful input** |
| Share of the rest from protons | 10 / 50 / 80% | **assumed** |
| Activation energy | 0.30 / 0.60 / 1.06 eV | perovskite, 0.27-1.06; **seen in search summaries only**, pages refused to load |
| Wear with light, power | 0.5 / 0.72 / 1 | 0.72 for one perovskite film in nitrogen, **search summary only**; ends assumed |
| Protons with distance, power | 1.4 / 2 / 2.7 | [ESA Solar Orbiter](https://www.cosmos.esa.int/web/solar-orbiter/-/science-nugget-radial-dependence-of-solar-energetic-particle-peak-fluxes-and-fluences), page opened |
| Film life at 0.70 AU | 10 / 20 / 25 years | consensus; no test behind it |
| Heat emission, Sun side | 0.35 / 0.72 / 0.88 | CIGS 0.30 bare, 0.72 coated ([DLR](https://elib.dlr.de/135668/), abstract); high end assumed |
| Heat emission, back | 0.80 / 0.86 / 0.92 | **assumed** |
| Loss of cells per K | 0.15 / 0.25 / 0.40% | see below |
| Price of propellant | $3 / 30 / 1,000 per kg | **assumed** |

**Which cells?** The consensus text leaves it open: "thin-film photovoltaics", 25-30% with "multi-junction or tandem cells"; for Phase 1 CdTe or CIGS first and
perovskite tandems for scale. We ran the kinds apart:
- Perovskite loses 0.08-0.15% per K between 75 and 217 C ([Afshari 2023](https://par.nsf.gov/servlets/purl/10417412), full text), and one
  cell came back unharmed from 217 C. These are short tests, not years.
- CdTe loses 0.32% per K ([First Solar data sheet](https://firstsolar.com/-/media/First-Solar/Technical-Documents/Series-7/Series-7-TR1-Datasheet.ashx)). GaAs types about 0.2%.

**What tests say about life.** Nothing covers what we need.
- *Ultraviolet.* Film at 0.81 AU gets 267,000 Sun hours in 20 years, at 0.70 AU 358,000. The [Boeing/NASA test](https://ntrs.nasa.gov/citations/20010072172) (full text) ran
  1,000, with five years of protons and electrons for 1 AU. Kapton darkened from 0.30 to 0.37; clear CP-1 from 0.21 to 0.52 with no end in sight. Every film lost strength.
- *Protons.* Bare perovskite cells kept their output after 10^13 protons per cm2 at 45 and 950 keV ([Khanal 2024](https://par.nsf.gov/servlets/purl/10539029), full text).
- *Flight.* Eight perovskite cells on the Space Station kept their absorber, but their contacts failed ([abstract](https://www.osti.gov/biblio/3014876)).
- *Heat cycles.* A ring round the Sun has no eclipses. The film cools only when a unit turns away, a few times a year at most. Not a reason to prefer a distance.
- *Two sides.* Through 25 um of polyimide the faces differ by 0.1-0.3 K. Both sides are equally hot.

## How we attacked it

Cost per MWh against 0.70 AU, and collectors built a year for 0.81:

| Changed | 0.65 | 0.81 | built, 0.81 | best distance |
|---|---|---|---|---|
| base | 1.19 | 0.91 | 0.66 | 0.81 |
| perovskite / GaAs type / CdTe | 1.15 / 1.17 / 1.21 | 0.94 / 0.93 / 0.90 | 0.72 / 0.69 / 0.64 | 0.81 |
| heat is 15% / 75% of the wear | 1.08 / 1.33 | 0.97 / 0.86 | 0.90 / 0.38 | 0.81 |
| activation energy 0.30 / 1.06 eV | 1.08 / 1.41 | 0.94 / 0.90 | 0.77 / 0.61 | 0.90 / 0.81 |
| weakest link to distance, all at once | 1.02 | 1.00 | 1.05 | 0.75 |
| **life the same everywhere** | **0.99** | **1.03** | **1.18** | **0.55** |
| no film lasts beyond 25 years | 1.19 | 0.96 | 0.88 | 0.75 |
| emitter sheet and bus outlive the film | 1.07 | 0.98 | 0.66 | 0.75 |
| film life a third of the consensus | 1.38 | 0.79 | 0.66 | 0.90 |
| film, or everything in space, three times dearer | 1.21 / 1.19 | 0.92 / 0.91 | 0.66 | 0.81 / 0.90 |
| propellant free / xenon at $1,000 per kg | 1.17 / 1.33 | 0.93 / 0.78 | 0.66 | 0.81 / 0.90 |
| laser step at the top of its range | 1.11 | 0.96 | 0.67 | 0.81 |

- 0.65 wins only when distance has almost no effect on life. 0.81 falls below our 5% rule in several rows (life capped at 25 years,
  emitter reused, heat only 15%), but there it is still not dearer than 0.70.
- **Orbit:** half the time step, a start 7.3 years later, light pressure and recoil at P10 and P90, and Mercury added all keep the pattern:
  the median pair at 0.70 ends millions of km apart, at 0.81 under 7,100 km. A separate integrator (DOP853) agrees; the difference shrinks fourfold with half the step.
  Same equations, so this is "consistent", not validated.
- **A sudden start.** If units are put on a plain circle and the laser is switched on at once, each gets its own drift. Then neighbours pass within a few km at
  *every* distance. The calm rings need units that start at the right speed and steer a little (5-8 m/s a year, as already planned).
- **Tilted or stretched ring at 0.70:** 5, 10 or 20 degrees of tilt and an eccentricity of 0.007 or 0.03 do not tame it; neighbours still end
  tens of thousands to millions of km apart. Ten degrees also raises the trip from Earth from 5.8 to 10.6 km/s. No cure.
- 40,000 draws and another seed change no ratio by more than 0.002.

**Against the hand calculation.** Temperatures, output, speed change and recoil agree. My expectation that 0.65 would lead on cost was wrong: I had counted
neither the propellant for the trip (28% of the unit's mass at 0.70, 36% at 0.65, 15% at 0.81) nor how strongly life weighs in cost per MWh.

## Light pressure and laser recoil

- Light pressure offsets 0.14% (0.10-0.19%) of the Sun's pull at any distance. A lap at 0.70 AU takes 3.5 hours longer (2.5-4.8). That is
  no problem if all units are alike. A unit with 1% more light pressure is about 7,000-8,000 km away after a year.
- **Recoil sets the swing.** The beam always points to Earth, so a unit is pushed one way for half a pass and back for the other half. That moves
  every ring 0.8 million km in and out, all neighbours together. Without recoil 0.65 swings 0.06, 0.81 0.07 and 0.70 1.1 million km.
- An exact fixed place would cost ~50-90 m/s a year at any distance, nearly all of it to fight recoil. At 0.70 the pull of Venus also exceeds the thruster 2.4% of the time.
  Slots should therefore be defined against the neighbours, never against a clock.
- The planets pull equal neighbours 6,580 km apart by under 0.02 m/s a year if the ring is kept in order. A-024 found 0.05-0.5 for a ring that is left to scatter.

## Room and depots

- One row at 25 km holds 26 million units at 0.70 and 30 million at 0.81. 100,000 units fill 0.3-0.4% of it. If the outer rows may spend 1 m/s a year
  to stay out of the plane, the sheet can be 550-850 km high and holds 550 million (0.70) or a billion (0.81). Room never decides.
- With 30 depots in the ring the farthest unit is 11 million km away at 0.70 and 12.7 at 0.81. A 90-day trip takes 0.94 against 1.09 km/s one way:
  16% more, or 16% more depots.

## Limits

- Screening model, one author. Life is one number that is scaled; real film fails by several routes that can speed each other up.
- Life beyond 25 years at 0.81 is extrapolated. With a cap at 25 years the gain falls to 4%.
- Dust, stronger cell voltage in stronger light and the longer trip are left out; they are small or partly cancel.
- The emitter sheet is still assumed (A-010). Without the laser route the relay numbers here fall away, but heat, life and Venus do not: per MWh made on
  the spot 0.81 is 15% cheaper than 0.70 and 0.65 is 33% dearer.
- The route comparison (rq-2-37) does not move: the swarm costs 2.2-2.3 times the geostationary arrays per W at both distances.

## What it changes in the plan

| | Today | Proposed bet | Reconsider when |
|---|---|---|---|
| Swarm orbit | 0.70 AU, "compare 0.65 and 0.70" | **0.81 AU** (0.81-0.85); slots relative to neighbours | a film test shows that wear grows more slowly than distance to the power -0.4 or film lasts beyond ~50 years at 0.70 AU: then closer pays; or the swarm serves a user near the Sun |
| Film requirement | none by temperature | 360 K for the life of the film, plus Sun hours and protons for 0.81 AU | as above |
| Collectors for 1 TW | 630,000 | x 1.17: about 740,000 in service, but a third fewer built a year | link or film changes |
| Relay receiver | 6.5 km | 6.9 km | emitter size changes |

The first measurement to buy: ageing of the chosen film at 345, 375 and 395 K under 1.5 to 2.4 Suns with ultraviolet. It decides this bet (A-017).

## Proposed issues

1. **rq-1-13 gives 394 K for a flat sheet at 0.5 AU.** That is the value for 1 AU, one side radiating. At 0.5 AU it is 557 K, or 468 K with both sides.
2. **The film temperature limit in bom-1-1 (250-340 K) does not fit 0.70 AU.** The film runs at 375 K there, and at 345 K at 0.81.
3. **"At 0.65 AU the wander is ten times smaller" (CI-61, rq-1-19, plan) holds only without laser recoil.** With recoil every ring swings ~0.8 million km. What
   differs is that at 0.65 and 0.81 the neighbours go along, and at 0.70 they do not.
4. **Resonances are in no specification.** The band 0.5-0.8 AU of bom-2-1 contains 0.63 AU, where the Earth pumps the ring up to 4-8 million km.

## Site updates needed

Searched in `src/`, `static/content/` and `film/`: "0.7 AU", "0.65", "0.70", "Venus", "1.7 AU", "6.5 km", "361 K", "394 K", "0.5-0.8 AU", "helio_0p7", "reference orbit",
"Reference architecture", "swarm orbit", "elongation", "A-037". Model specifications and deliberation records are left out.

| Where | Says now | Should say | Kind |
|---|---|---|---|
| `src/content/research-questions/phase-1/rq-1-19-orbital-location-trade-analysis.md:58` | 0.7 AU cannot hold a fixed place; at 0.65 the wander is ten times smaller | add: compared; bet is 0.81 AU; recoil moves every ring ~0.8 million km, neighbours stay together at 0.65 and 0.81 but not at 0.70 | edit, new dated result |
| same file `:71`, `:79`, `:92` | 0.7 AU "Good", "capability-optimal", Phase 2 choice | already marked unsupported; point to the new result | notice |
| `src/content/research-questions/phase-1/rq-1-13-thermal-management-inner-solar-system.md:43` | 394 K at 0.5 AU | 557 K with one side radiating, 468 K with both | edit |
| same file, new section | no result | film 375 K at 0.70, 392 at 0.65, 345 at 0.81; below a limit of 359 K the farther orbit wins | edit, new result; status investigating |
| `src/lib/explore/CONSENSUS-ISSUES.md:513-515` (CI-61) | wander, 0.65 ten times smaller | add dated update with issue 3 above and the bet on 0.81 | edit |
| `src/lib/services/content.ts:243` | "0.7 AU ... ~4.9 TW gross ... 435,000-940,000 units" | keep the reference until the bet is adopted; then 0.81 AU, ~3.6 TW gross at 100,000 units, x 1.17 units | edit after adoption; until then "orbit under review (rq-1-19)" |
| `src/content/research-questions/phase-2/rq-2-37-earth-power-route.md:32, 34, 42, 70, 88` | swarm at 0.7 AU, film 361 K | note: at 0.81 AU W per m2 is 15% lower, cost per W 3% higher, order of routes unchanged; film 375 K with a sourced front emission | dated note |
| `src/content/research-questions/phase-2/rq-2-33-power-relay-architecture.md:42` | swarm 0.3-1.7 AU away, receiver 6.5 km | at 0.81 AU: 0.19-1.81 AU, 6.9 km | dated note |
| `src/content/research-questions/phase-2/rq-2-36-membrane-as-emitter.md:4, 51` | 1.7 AU; Earth on the shaded side 25% of the time | at 0.81 AU 1.81 AU and 20% | dated note |
| `src/content/research-questions/phase-2/rq-2-31-planetary-perturbation-century-scale-stability.md:47-58, 68-70` | rough table, no swarm at 0.7-0.8; simulation and resonance map asked for | first answer: calm and disturbed distances above, 100 years; status investigating | edit, new result |
| `src/content/research-questions/phase-1/rq-1-2-station-keeping-propellant-budget.md:51` | 6 m/s a year at 0.7 AU | add 7.4 at 0.65, 5.2 (2.2-11) at 0.81 | edit |
| `src/content/research-questions/phase-1/rq-1-1-thin-film-pv-radiation-degradation.md:56`, `src/content/research-questions/phase-2/rq-2-2-membrane-long-term-degradation.md:55` | tests for 0.3, 0.5, 1.0 AU | add 0.70 and 0.81 AU; film life now decides the orbit | edit |
| `src/content/research-questions/phase-2/rq-2-20-swarm-roi-threshold-humanity-power-needs.md` (page; conclusion is a record) | reference 0.7 AU | notice that the orbit is under review | notice |
| `src/content/blog/research/orbital-location-trade-analysis-findings.md:19` | correction of 23 and 24 December | add: 0.7 AU is no longer the proposed Phase 2 orbit | dated correction |
| `src/content/blog/research-resolutions/resolved-swarm-roi-threshold-humanity-power.md:32` | correction with 0.7 AU | add link to rq-1-19 | dated correction |
| `src/lib/services/simulation/orbital-trade/delta-v-calculator.ts:77-80`, `monte-carlo.ts:54`, `types.ts:18`; `src/lib/components/simulators/orbital-trade/OrbitalControls.svelte:21`, `OrbitalResults.svelte:31`, `ParetoChart.svelte:19` | only 0.7 AU as a swarm orbit, no Venus, no film life | add 0.81 AU (3.3 km/s after leaving Earth) when A-039 repairs the simulator | simulator repair |
| `src/lib/explore/core/placements.ts:364-366`, `logistics.ts:158`, `tours.ts:716` | band 0.5-0.8 AU (consensus) | keep, it is the consensus; add a note with the bet, which lies just outside | notice |
| `static/content/artist-impressions.md:332` | 0.7 AU | follow the reference when it changes | edit after adoption |
| `static/content/bom-specs/phase-2/power-relay-stations/proposal.md:19, 28` | 0.7 AU, 6.5 km for 1.7 AU | 6.9 km for 1.81 AU | edit after adoption |
| `film/src/story.ts:115, 217`, `film/src/world.ts:188`, `film/src/shaders.ts:86`, `film/src/concept/space.ts:104`, `film/src/concept/matrioshka.ts:72` | caption "100,000 collectors at 0.7 AU", orbit drawn at 0.7 | 0.81 AU | film re-render, together with the power figure that is already stale; not for this alone |
| `film/README.md:15`, `film/PHASING.md:29`, `film/phasing-check.mjs:14, 24` | within 44 degrees of the Sun, "like Venus" | 54 degrees at 0.81 AU; the evening scene still holds | edit with the re-render |

## Reproduce

    cd publications/scripts
    python run_swarm_orbit.py orbit      # 1 min 55 s, one core
    python run_swarm_orbit.py cost       # 1 min 20 s
    python -m pytest tests/test_swarm_orbit.py      # 14 tests, 5 s
