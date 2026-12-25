# A-040: who would use power from the swarm in space?

Questions rq-1-11 (end use) and rq-2-37 (routes), issue CI-44, finding P2-F11. Screening model.

## Short answer (2026-12-25)

**No.** By the criterion fixed before the runs, the swarm as designed (collect at 0.81 AU, send by laser) has no user before Phase 3 that justifies it.

- **Most users are served better on the spot.** At the Earth a beam from the swarm costs 20 times (12-34) as much as arrays beside the user; at Mars 11 times (7-19).
  Ranges are P10-P90, for a 10 GW user in sunlight.
- **A beam wins only far out or in the dark, and only in bulk.** In sunlight: from about 7-10 AU, and from about 100 GW with the designed 120 m source or 10 GW with a
  source 1 km wide that nobody has shown. On Mars, day and night: from about 10 GW, or 0.3 GW with the 1 km source. No source asks for that much power there before Phase 3.
- **One user could need terawatts: computing in orbit.** It carries its own arrays and stays near the Earth. That is a swarm of another kind: no beam, no relay, no receiver.
- **100,000 collectors have no beam customer.** They would deliver 0.36 TW (0.25-0.51) in space. The winning users found need at most about 1 GW together, or
  about 280 collectors, and that rests on our own guess of a Mars settlement plus the 1 km source.

## Design (2026-12-25, written after the literature search and before the code)

**Decision it informs.** Whether the swarm as designed (collect at about 0.81 AU, send by laser) has a purpose before Phase 3, now that
ground plants are the better source for the Earth.

**What counts as "no", fixed before any run.** The swarm as designed has no purpose before Phase 3 if both hold:

1. *No large winner.* No user in the list, at the size a source gives for the time before Phase 3, both needs at least 37 GW delivered (a tenth
   of what 100,000 collectors can deliver, see below) and gets it cheapest from the swarm in at least half of the draws.
2. *No sum of small winners.* All users for whom the swarm is cheapest in at least half of the draws together need less than 37 GW.

The project's own demand is counted apart and does not count for a "yes". If a user passes only with an input that nobody has shown, the answer is
"no, unless", with that input named. A user who needs a collector but no beam is a "yes" for another machine, and is reported as such.

**Options compared, per kW of electricity at the user, all year.**

| | Option | Parts |
|---|---|---|
| S | swarm with beam | collector film, emitter sheet and bus at 0.81 AU, laser, receiver at the user |
| A | arrays beside the user | the same film with structure, at the user's distance |
| M | mirrors beside the user | thin mirrors on a small array; matters where sunlight is weak |
| N | reactor beside the user | mass per kW falls with size |
| B | arrays near the user with a short beam | only for users in the dark (night side, crater, thick air): the same laser chain over a short distance |
| C | the user on the collector | no beam; the user's equipment travels to 0.81 AU |

**Equal terms.** Same 20,000 draws, film, cells, wear law, laser chain, price per kg in orbit, discount rate, building time and year. The
receiver is the same panel as the array beside the user. The ranking then does not depend on the price per kg, which nobody can source.
A second price, for a kilogram delivered *at the user* against one in the swarm's orbit, is a free axis (1 to 30): it stands for remoteness and for mobility.

**Where a beam could win.** Axes: distance of the user from the Sun (0.4 to 40 AU), power (1 MW to 1 TW), the axis above.

**Left out, and the direction.** Relays and tracking of moving users, interruptions, beam safety (against S). Dust and radiation near Jupiter (against A). Refuelling and
licensing of reactors (against N). Batteries for A in shadow are counted only for users in the dark.

**Hand calculation.**
- 100,000 collectors at 0.81 AU make 618 W/m2 x 50,000 m2 x 100,000 = 3.1 TW. The laser step keeps about 12%, so they deliver about 0.37 TW.
- Collector with sheet: (0.22 + 3 x 11,310 / 50,000 + 0.03) = 0.93 kg/m2, so 1.5 kg per kW made and about 12 kg per kW delivered, before the receiver.
- Array at 1 AU: 0.33 kg/m2 at ~440 W/m2 = 0.75 kg/kW, and it grows with distance squared. It meets 12 kg/kW at about **4 AU**.
- Mirrors of ~0.1 kg/m2 move that to about 8 AU. A reactor weighs ~13-20 kg/kW at 2 MW, so beyond that the beam only ties with it.
- The spot of a 120 m emitter at 5 AU is about 16 km wide. A receiver that size weighs 66,000 t, so the beam needs a user of many GW.
- So the beam should lose everywhere inside Jupiter's orbit, by a factor of about 15 at the Earth and 7 at Mars.
- For a user on the collector: the film shrinks from 0.75 to about 0.55 kg/kW (with structure), out of 14-40 kg/kW for a data centre. A gain of about 1%.

## Who the users are

"Published" = an agency or buyer has asked for it. "Proposal" = a company or paper describes it. "Guess" = ours. Sources in `SOURCES.md`.
"Best" = cheapest in most draws; the last column is the cost of the swarm's beam against the best other option at the upper power, 120 m source.

| User | Status | Power | Where, when | Steadiness, form | Willing to pay | Best | Beam costs |
|---|---|---|---|---|---|---|---|
| Lunar base | published (NASA asks for a 20 kW reactor by end 2030; 100-200 kW for Artemis) | 0.02-0.2 MW | Moon, 2030s | steady through a 14-day night; electricity | no price found | short beam in the model; NASA buys a reactor | 43x (27-71) |
| Lunar ice and oxygen | proposal | 3-20 MW | Moon, polar craters | steady; heat and electricity | no price found | short beam or mirrors on the rim | 19x (16-24) |
| Lunar industry elsewhere | guess | 1 MW-1 GW | Moon, after 2040 | steady; both | none found | short beam from arrays near the Moon | 3.0x (2.5-3.8) |
| Mars base with propellant | published (10 kW to hundreds; "could" need MW) | 0.01-1 MW | 1.52 AU, 2040s | steady; both | none found | arrays with battery when small, short beam at 1 MW; NASA chose fission | 52x (41-74) |
| Mars settlement | guess | 10 MW-1 GW | 1.52 AU | steady; both | none found | short beam from arrays near Mars | 2.0x (1.6-2.7); **0.70x (0.60-1.07) with the 1 km source** |
| Computing | proposal, large (up to 1 million satellites filed) | 1 GW-1 TW | 500-2,000 km above the Earth, from 2027 | steady; electricity | $570-3,000 per kW a year on the ground | arrays on board | 20x (12-36) |
| Electric tugs, Mars ships | proposal | 0.4-15 MW each | 1-1.5 AU, moving | months on; electricity | not found | arrays on board | 91x (64-133) |
| Satellites short of power | published (ten agreements, over $60M together) | up to 100 kW (our size) | Earth orbit, now | short bursts; light on their own panels | no price per kW published | own arrays; a nearby source for bursts | over 1,000x |
| Bases at Jupiter, Saturn | guess | 0.1-100 MW | 5-10 AU | steady | ~$109M for a 110 W isotope source | mirrors on a small array | 14x (7-27), 6x (3-12) |
| Magnetic shield for Mars | proposal | 0.1-100 GW | Mars L1, no date | steady | none | mirrors or arrays | 13x (8-22) |
| Factories on Mercury | guess | 1 MW-1 GW | 0.39 AU, night of 88 days | steady | none | reactor (93% of draws) | 7x (1.3-65) |
| Ships and probes pushed by light | proposal | 0.1-4 GW; Starshot 200 GW for minutes | from Earth orbit outward | hours to months; **light, not electricity** | none | own large source | not comparable, see below |
| Oxygen for all of Mars | proposal | 380 TW | 1.52 AU, over 1,000 years | steady | none | **the beam** | 0.65x (0.58-0.73) |

**The project's own demand, counted apart.** Five factories need 0.1-0.25 GW. If factories copy themselves to 1,280-5,120 at 20-50 MW each, they need 26-256 GW. Arrays
beside them win here too (beam 20 times as dear, 12-36). A swarm that only powers its own construction is no purpose.

## Where a beam from the swarm wins

Mass in kg per kW for 10 GW in sunlight (median, source up to 1 km). **Bold** = cheapest in most draws, with life, discounting and price ratios counted:

| Distance | Swarm + beam | Arrays | Mirrors + small array | Reactor | Swarm cheapest in |
|---|---|---|---|---|---|
| 1 AU | 15 | **0.8** | 0.9 | 16 | 0% |
| 1.52 AU (Mars) | 14 | 1.6 | **1.3** | 16 | 0% |
| 2.7 AU (belt) | 13 | 5.0 | **2.7** | 16 | 0% |
| 5.2 AU (Jupiter) | 13 | 19 | **8.3** | 16 | 17% |
| 9.5 AU (Saturn) | **15** | 62 | 26 | 16 | 82% |
| 19 AU | **20** | 254 | 106 | 16 | 93% |
| 30 AU | **28** | 621 | 257 | 16 | 83% |

From 19 AU on the reactor is lighter but still loses most draws, because we assume that a kilogram of it is twice as dear and lasts only 12 years. That win of the beam rests on those two assumptions.

- **Power.** At 9.5 AU the swarm is cheapest in 0% of draws at 100 MW or less, 37% at 1 GW, and 82% at 10 GW. With the designed 120 m source, 22% at 10 GW and 79% at 100 GW.
- **Mobility and remoteness.** If a kilogram at the user costs 10 times one in the swarm's orbit, the limit moves in to 2.7 AU for 10 GW (1 km source). At 1 AU the factor must be about 300.
- **Tugs gain little.** At 1 kg/kW the power plant is 0.3% of a cargo tug and 3% of a 180-day Mars ship. Only 45-day flights to Mars (43%) would gain, and a beam to a moving ship is not modelled.
- **Users in the dark.** At equal terms the swarm loses to arrays near the user with a short beam on the Moon at every size (cheapest in 9% of draws at 10 GW). On Mars it wins in bulk, because
  sunlight there is 3.5 times weaker than at 0.81 AU:

| Mars, day and night | 0.1 GW | 0.3 GW | 1 GW | 3 GW | 10 GW |
|---|---|---|---|---|---|
| 120 m source (as designed) | 0% | 0% | 0% | 6% | 94% |
| source up to 1 km | 1% | 51% | 88% | 99% | 100% |

This is the best case found for the swarm, and it holds under attack: with a kilogram on Mars 1 or 10 times as dear as in orbit, batteries of 1 kWh/kg, film five times heavier or a reactor of 5 kg/kW,
the swarm stays cheapest in 59-99% of draws at 10 GW. Only a reactor of 1 kg/kW beats it (swarm 25%). But it needs a consumer 300 to 10,000 times larger than the largest base NASA describes (1 MW).

## Two meanings of "swarm"

| | Collectors that send power away | Collectors that power something on board |
|---|---|---|
| Who needs it | Mars above about 10 GW; users beyond about 7-10 AU above 10-100 GW | computing; also tugs, factories and shields, each with its own arrays |
| Orbit | about 0.81 AU | **near the Earth**: 500-2,000 km first, higher when that is full |
| Parts | film, laser sheet, tracking, relays, receiver | film, load, radiator, data link |
| Unit | 50,000 m2, ~31 MW made, ~3.6 MW delivered | about 0.1-1 MW now |

**Why not computing at 0.81 AU?** The stronger sun shrinks the film by 27%, but film is only 5% (3-9%) of the cost of a 14 kg/kW machine. The gain is 0.6% (0.4-1.1%) before the trip.
With the trip it costs 14% (12-18%) more. Signals also take 1.6 to 15 minutes one way. No published plan for computing nearer the Sun was found.

**Light for ships and probes.** The papers need 100 MW-4 GW of light from **one** source, 10 m to 2 km wide and in phase. By light alone that equals 7-280 collectors, but separate 120 m sheets
cannot do it. Starshot needs 200 GW for minutes; at one shot a day that is 2.6 GW on average. These are stations of their own, not a swarm.

## How large, and when

| | Collectors at 0.81 AU |
|---|---|
| Published demand served best by the beam | **0** |
| With our guess of 1 GW on Mars and a 1 km source | ~280 |
| Pass mark of this study, 37 GW | ~10,000 |
| Plan for Phase 2 | 100,000 (3.1 TW made, 2.6-3.6; "~5 TW gross" on the site is at 0.7 AU before heat) |

- **Computing is the only candidate for terawatts, and it is not a beam customer.** All data centres on Earth will use about 108 GW on average in 2030. To fill 3.1 TW with *all* of that work in space
  needs growth of 12% a year until 2060, or 5% a year until 2100. The largest aim comes from a company that sells the satellites and says itself that it may never pay.
- **Oxygen for Mars** would take about 100 million collectors. Its source spreads the work over 1,000 years.

## What decides it, and what is assumed

- **Decides:** distance squared for arrays (15 times lighter than any beam chain at 1 AU) and the laser step, which keeps 12% (8-16%).
- **Drivers near the Earth:** film mass (-0.53, rank correlation), emitter sheet mass (0.45). At Saturn: mirror mass (-0.71).
- **Assumed, no source:** emitter sheet 1.5-6 kg/m2; reactor life 7-20 years and price per kg 1-5 times film; mirror efficiency; pointing 0.1-5 nrad; price of a kg at the Moon (10), Mars (5) against the
  swarm's orbit; collectors last at most 30 years.

## Attacks

Distance from which the swarm is cheapest in at least half of the draws, for 10 GW in sunlight. Distances are grid points (…3.5, 5.2, 7, 9.5, 14…), 2,000 draws.

| Changed | 1 km source | 120 m source | Beam against best at 1 AU |
|---|---|---|---|
| nothing | 7 AU | never | 20x |
| laser and optics keep 60% | 5.2 | 14 | 11x |
| emitter sheet 0.3 kg/m2 | 5.2 | 9.5 | 8x |
| both | 3.5 | 7 | 4.6x |
| film five times heavier everywhere | never | never | 11x |
| no mirrors | 5.2 | never | |
| mirrors 0.3 kg/m2 | 5.2 | 7 | 19x |
| reactor 5 kg/kW | 9.5 | never | 20x |
| reactor 1 kg/kW | never | never | 20x |
| swarm at 0.3 AU, heatproof cells, no extra wear, free trip | 7 | never | 10x |

No attack makes the beam win at 1 AU or at Mars in daylight. Even the best chain is 4.6 times dearer at the Earth. The answer for sunlit users is firm; the limits further out move by a factor of about two.

**Other checks.** 40,000 draws and a second seed give the same ratios within 2%. The hand calculation agrees at 1 AU (0.75 against 0.81 kg/kW). It said 15 times at the Earth and 7 at Mars; the model says 20
and 11, since a receiver, wear and mirrors were left out by hand. It expected the short beam to win everywhere in the dark; on Mars in bulk that was wrong.

**Changed after the first run.** The first version charged arrays near the user for an idle part of the laser sheet, which made the swarm win on the Moon. The sheet is now sized to the electricity sent, for
all options, and a test guards it. The list of users "not before Phase 3" was also added to the code after the run. The time limit itself was in the criterion from the start.

## The criterion

1. *A large winner?* **No.** With the 120 m source the only user in the list won by the beam is oxygen for Mars, a 1,000-year work that no source places before Phase 3. A reader who does not accept that
   exclusion gets a "yes" from this one user.
2. *Many small winners?* **No.** Mars settlement (1 GW at most) wins only with the 1 km source: 1 GW against 37.

So: **no**, and **yes for another machine** (computing with its own arrays near the Earth), if that market proves real.

## Limits

- Screening model. No launch windows, relays, tracking, beam safety, Sun passing between swarm and user; all would make the beam worse.
- Mars leaves out mirrors in orbit and a cable around the planet, both against the beam's one good case. The Moon leaves out cables between sunlit places.
- The model prefers a short beam for small lunar bases; NASA chose a reactor. The model's reactor below 1 MW is one search-summary value, and refuelling, dust and risk are not priced.
- Heat users were not modelled apart. Mirrors on the spot give heat without conversion, so the beam does worse there.
- User sizes marked "guess" have no source. The absence of customers is what a search of one day found.

## Proposed change to the plan: a bet

**Do not build collectors that send power away as the goal of Phase 2. Keep the beam as a research line. Treat "arrays with a load on board, near the Earth" as the candidate purpose, and study it as its own
machine.** Phase 2 then needs a named user before it needs 100,000 units.

Reconsider when one of these happens:
- a funded user asks for 10 GW or more on Mars, or 10 GW or more beyond 7 AU;
- a source of 1 km in phase is shown in space, *and* a user of 0.3 GW or more on Mars is funded;
- the laser step (electricity to electricity) reaches 60% *and* emitter sheet weighs 0.3 kg/m2 or less;
- computing in orbit passes 10 GW, or fills the dawn-dusk band: then ask again which orbit comes next.

## Proposed issues

1. The site says the swarm's case "rests on power used in space" (rq-2-37). No user of a beam is named there, and this study finds none before Phase 3.
2. The rq-1-11 conclusion puts beaming to Mercury first, from 0.3 AU. Here a reactor is cheaper on Mercury's night side in 92-93% of draws, and arrays in its daylight.
3. Thousands of factories at 20-50 MW mean up to 256 GW of own demand. The plan has no line for it.

## Site updates needed

Lines as of `e90db06`. Existing row **S-03** is answered: there is no named user of the swarm's power to put in a new ending. Its reference `story.ts:218` is now `:242`, and its "the swarm is for power used in
space" should be softened. No other row changes.

| file:line | says now | should say | kind |
|---|---|---|---|
| `src/content/research-questions/phase-2/rq-2-37-earth-power-route.md:122` | "The swarm's case rests on power used in space, not on power for Earth." | the case is open: no user found before Phase 3 for whom a beam from the swarm is cheapest (A-040) | dated update |
| `src/content/research-questions/phase-2/rq-2-37-earth-power-route.md:107` | the swarm's sunlight "is an advantage where the power is used in space" | true per m2; for computing it saves about 0.6% of the cost, less than the trip | dated update |
| `src/content/research-questions/phase-2/rq-2-37-earth-power-route.md:112` | "The swarm follows for power used in space" | name the user, or say none is known | edit |
| `src/content/research-questions/phase-1/rq-1-11-swarm-power-architecture-end-use.md` (end) | no result | add this result with date; the status can stay "investigating" | dated update |
| `src/content/research-questions/phase-1/rq-1-11-swarm-power-architecture-end-use.md:39` | "Local use for Mercury-based manufacturing favors the inner orbit" | arrays beside the factory, or a reactor at night, are cheaper than a beam | dated note |
| `src/content/blog/research-resolutions/resolution-swarm-power-architecture.md:48-54` | Mercury delivery is the "First viable long-range beaming application" | dated correction at the top; leave the text as record | dated correction |
| `src/content/blog/research-resolutions/resolution-swarm-power-architecture.md:62` | from ~10,000 units, delivery to the Earth is the primary mission | same correction; ground plants are cheaper (rq-2-37) | dated correction |
| `src/lib/services/content.ts:232` | "Deploy 100,000+ collector satellites" as a goal | condition: only with a named user | edit, if the bet is accepted |
| `src/lib/explore/CONSENSUS-ISSUES.md:463` (CI-44) | swarm loses to other routes for power to the Earth | add: for users in space too, except in bulk on Mars at night and beyond ~7-10 AU | dated update |
| `film/src/concept/matrioshka.ts:96` | "What would it be for?" | keep; this study agrees that it is open | none |

## Reproduce

```bash
cd publications/scripts && source .venv/bin/activate
python run_space_power_users.py                    # about 20 s, writes results.json
pytest tests/test_space_power_users.py -v          # 13 tests, under 1 s
```
