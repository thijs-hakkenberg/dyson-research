# Prices for the routes that bring power to Earth (A-023, second half)

Question: rq-2-37. Screening model. Follows `../earth-power-options/SUMMARY-2026-12-24.md`.

## Design (written 2026-12-24, before the price search and the code)

**Decision it informs.** Which route the plan builds first for power on Earth: arrays in geostationary orbit
(today's bet), the swarm at 0.7 AU, or solar with storage on the ground.

**What would change the plan.** Sun-following arrays no longer beat ordinary ground sites (cheaper in fewer than half
of the draws), or the order of the space routes changes.

**Quantities.** $ per W delivered and $ per kWh for every route, how often each is cheapest, and the price per kg in
orbit and launch price at which the arrays tie with the best desert and with ordinary sites.

**Two worlds, never mixed.** (E) made on Earth and launched: hardware price, launch to low orbit, transfer to the
working orbit, assembly. (S) made mostly in space, as the project assumes: a price that may not exist anywhere. S gets
a floor and a ceiling with the reason for each, not a "sourced" label. The old prices stay as a third case, for comparison.

**Equal terms.** Same draws for all routes. Same discount rate, same availability at the same grid point, own lifetimes
with replacement counted in the yearly cost, and the interest during construction on both sides.
The unit is firm supply: what the ground plant lacks in the worst weeks must be bought by more panels, more storage or backup.

**Left out.** Grid value by hour, land, politics, debris, insurance; clouds and radiation in space are tested, not included.
The first group may go either way; radiation and assembly losses count against the arrays.

**Hand calculation.** The arrays weigh 11 kg per kW delivered and need a rectenna of $3.2/W. To tie with ordinary
sites ($11/W) everything in orbit may cost (11 - 3.2) / 0.011 = $700/kg, film included; to tie with the best desert
($6.1/W) $260/kg. The old inputs come to (7.3 - 3.2) / 0.011 = $370/kg. Launched from Earth, hardware at $1,000/kg plus
$1,500/kg to low orbit and twice that to geostationary would be about $4,000/kg, or $47/W. Even launch at $100/kg to low orbit leaves
only about $450/kg for making and assembling. So the arrays should lose to ordinary sites in world E, unless
hardware costs a few hundred dollars per kg, and world S decides the question.

---

*Written after the runs. The design above is unchanged.*

## Short answer

**Arrays in geostationary orbit no longer beat ordinary ground sites, unless they are made in space at a price nobody has shown.
This changes the plan. The order of the space routes does not change.**

- **Made on Earth and launched, at mature prices** ($1,740 per kg in orbit, 1,200-2,430), the arrays cost $270 per MWh (170-428). Firm solar in
  sunny countries costs 66 (53-81) in 2035, northern Europe with its winter 128 (94-178). The arrays win in 0% and 4% of draws; over half of each, 2%.
- **Made in space at the project's own prices** (about $340 per kg), they cost $75 (50-114). They win in 11% of draws against the best desert, 36% against
  sunny sites and 91% against northern Europe. **No source supports that price.** It is about a fifth of the Earth-made one.
- **The swarm stays last**: 3.6 times dearer per W than the arrays when made on Earth (2.6-5.3), 2.8 at the project's prices (2.1-4.1). It wins in no draw.

## Results

P10 / **P50** / P90. 20,000 draws, the same for all routes. 5% real, 99% availability for the ground, delivered to the high-voltage grid at the plant.

| Option | $ per W delivered | $ per MWh (divide by 1,000 for kWh) |
|---|---|---|
| Arrays, Earth-made, today's prices | 53 / **82** / 124 | 641 / **997** / 1,540 |
| Arrays, Earth-made, mature | 14 / **22** / 35 | 170 / **270** / 428 |
| Arrays, project's prices in space | 4.2 / **6.2** / 9.3 | 50 / **75** / 114 |
| Swarm, Earth-made, mature | 49 / **80** / 133 | 580 / **969** / 1,630 |
| Swarm, project's prices in space | 11 / **18** / 31 | 125 / **213** / 376 |
| Ground, best desert, 2025 | 6.4 / **7.1** / 8.0 | 75 / **84** / 94 |
| Ground, best desert, 2035 | 3.8 / **4.3** / 4.8 | 45 / **50** / 56 |
| Ground, sunny countries, 2025 | 7.5 / **9.3** / 12 | 88 / **109** / 135 |
| Ground, sunny countries, 2035 | 4.5 / **5.6** / 6.9 | 53 / **66** / 81 |
| Northern Europe, winter covered, 2025 | 11 / **15** / 21 | 131 / **178** / 248 |
| Northern Europe, winter covered, 2035 | 8.1 / **11** / 15 | 94 / **128** / 178 |

Fixed arrays cost the same as Sun-following ones within 1%: better sunlight pays for the joint and no more.

| Arrays cheaper than | best desert | sunny | northern Europe | ordinary* |
|---|---|---|---|---|
| Earth-made, today, against 2025 | 0% | 0% | 0% | 0% |
| Earth-made, mature, against 2035 | 0% | 0% | 4% | **2%** |
| Earth-made, mature, against 2025 | 0% | 1% | 17% | 10% |
| Project's prices, against 2035 | 11% | 36% | 91% | **63%** |
| Project's prices, against 2025 | 63% | 85% | 98% | 92% |
| Three times the project's prices, against 2025 | 2% | 12% | 53% | 33% |

*Ordinary: half the draws sunny, half northern Europe. That is a convention; read the two columns instead.
2035 is the fair date: no array can deliver before then, and the plan's come much later.

## Break-even

All-in price in orbit, film and assembly included, at which the arrays tie. Also as $ per delivered W in orbit, since price times mass is what counts.

| Against | 2025: $ per kg | 2035: $ per kg | 2035: about $ per W in orbit |
|---|---|---|---|
| Best desert | 250 / **412** / 651 | 67 / **178** / 319 | 2.1 |
| Sunny countries | 356 / **591** / 959 | 142 / **286** / 500 | 3.4 |
| Northern Europe | 632 / **1,080** / 1,834 | 410 / **728** / 1,262 | 8.5 |
| Ordinary | 423 / **787** / 1,569 | 187 / **456** / 1,071 | 5.2 |

**Launch price.** With mature hardware (~$700 per kg) and assembly there is no launch price that is low enough: even free launch lets the arrays win in 0% (desert),
1% (sunny) and 27% (northern Europe) of draws in 2035. With hardware at $100 per kg, launch must fall to about $50 per kg to win half of the ordinary draws.
Hardware decides before launch does.

**What the space-made price would take.** At 10 years of life, 5% upkeep and 5% of the mass from Earth, $245 per kg needs a factory that costs $5,000 per kg and makes five times its
own mass each year, or $20,000 per kg and twenty times. Published lunar plant models use $23,000-61,000 per kg to build. This is arithmetic, not a forecast.
A **ceiling** does exist: nobody pays more than for the same thing from Earth, about $1,700 mature. The honest range is therefore about $100-1,700, and the ties lie inside it.

## What decides it

1. **Price per kg in orbit.** Earth-made: sourced from studies and analyst estimates, none from a sale of such hardware. Space-made: **assumed, no source exists**.
2. **Mass per kW.** Our arrays weigh 8-16 kg/kW; published designs 1.5 (CASSIOPeiA), 3.0 and 5.0 (NASA), 9.2 (MMR-SPS). See the attacks.
3. **The date of the ground figures**, and whether winter counts. Sourced; the step from 95 to 99% is sourced for one country.
4. For the swarm: **the emitter sheet** (no built one; 1.5 / 3 / 6 kg/m2 from amplifiers and optics), transmitter mass, relay cells, lasers.

One input moved in favour of space: the ground station costs $0.4 / **1.7** / 4.1 per W in sources, against 2.0 / 3.2 / 5.0 before.

## Checking the ground yardstick

- The old "best desert" of $6.1 per W is a plant said to give 1 GW round the clock. IRENA puts it at $70 per MWh; our formula gives the same.
- IRENA's site figures cover **95%** of the hours. An array covers about 97%, with eclipses at known times. We bring the ground to 99% (times 1.35, 1.15-1.6), which favours space.
- IRENA uses 7.5% interest outside the OECD. At 5% for all, Oman is $59, not 69, and Brazil 55. The old model took ratios to Oman across both rates, which made Australia, Spain and Nevada look about 15% too cheap.
- **Winter was not counted.** The old range came from sunny sites plus one Chinese city. Here northern Europe has its own class: wind and solar with hydrogen turbines or a very large battery fleet.
- Both sides now pay interest while building (5 years in space, 1 on the ground) and replace what wears out.

## How it was attacked

| Change (arrays Earth-made, mature, 2035) | Ordinary | Sunny |
|---|---|---|
| As above | 2% | 0% |
| Arrays weigh 5.0 kg/kW | 24% | 1% |
| **Arrays weigh 3.0 kg/kW** | **49%** | 14% |
| **Arrays weigh 1.5 kg/kW** | **83%** | 67% |
| 3% interest / 10% interest for all | 3% / 1% | 0% / 0% |
| 10% for space, 5% for ground | 0% | 0% |
| Ground pays $20 per MWh for long lines | 4% | 0% |
| Ground at 95% instead of 99% | 0% | 0% |
| Everything in space lasts 30 years | 3% | 0% |

- **This is where arrays win:** the lightest paper designs. At 3 kg/kW the tie with ordinary sites is near $1,760 per kg, about our mature price. No hardware comes near that mass. The lightest
  tile built had low power; a built 5.8 GHz panel weighs 45 kg/m2 against our 6.
- At the project's prices the result against 2035 also falls below half with ground at 95% (41%), with 10% interest for space only (32%) or with the old ground station price (48%).
- **Order of the space routes.** Unchanged in every case: swarm to arrays 1.9-3.6 (medians). With the old emitter mass 2.3-2.8. The swarm wins only if its kilograms cost about a quarter (0.17-0.37) of the arrays'.
  Swarm made in space against arrays made on Earth: the swarm wins in 68%. But whoever can make film in space can use it in geostationary orbit too.
- **Old results reproduced.** With the old prices the new code gives the old $7.3 and $15 per W exactly (test).
- **Found on the way:** the first run was wrong. The price of the rectenna overwrote its efficiency and made arrays 36% too light. The mass check against the old model showed it; an assertion and a test now guard it.
- **Hand calculation:** 11.6 kg/kW x 1,740 + 1.7 = $22 per W; the model gives 22. The design expected ties at $700 and $260 per kg; dearer upkeep, building time and cheaper ground in 2035 make it 456 and 178.
- **Stability:** twice the draws or another seed moves medians by less than 1%.

## Limits

- Screening model. "Consistent" with the earlier model, not validated: it uses the same physics.
- Modes inside the ranges are judgements. No published price for heavy cargo to geostationary orbit, for assembly at this size, or for anything made in space.
- Left out, all against space: radiation, station-keeping, debris, development cost ($10B and more), risk premium. Left out, for space: use of the same station by several regions, less land.
- Costs fall for the ground up to 2035 only; for space the "mature" prices assume a first terawatt is being built.
- Northern Europe: the multiplier of plain power is sourced, the $55 it multiplies is assumed.

## What it changes in the plan

**Bet, proposed for rq-2-37:** ground solar and wind with storage bring the first terawatt (option 3). Geostationary arrays become a research line with a pass mark, no longer the first build. The swarm's case
rests on power used in space, not on power for Earth.

**Pass mark for arrays:** in orbit below **$3.4 per delivered W** to beat sunny countries, below $8.5 for northern Europe. That is $286 or $728 per kg at our mass, or $1,100 and $2,800 at 3 kg/kW.

**Go back to arrays first when** one of these is shown: a complete array design below 5 kg per delivered kW, its tile tested in space, at an all-in price below about $650 per kg; a product made in space and sold below $300 per kg;
or ground costs that stop falling near the 2025 level. The likeliest first market is northern winter supply.

## Proposed issues (for CONSENSUS-ISSUES, not resolved here)

1. **The relay stations are priced at ~$340 per kg in orbit, a tenth of our own figure for raw asteroid water.** bom-2-4 uses $100-1,000 per kg for finished stations; Paper 05 finds $3,333 per kg for water at L4/L5. Both cannot hold.
2. **Ground stations at $3.2 per W are about twice the sourced middle** (0.4 / 1.7 / 4.1). bom-2-5, rq-2-20.
3. **Our geostationary arrays are 2-8 times heavier than three of the four published designs** (1.5-5 kg/kW against 11.6). Either the project is cautious or the designs are optimistic; this decides the route as much as price does.

## Site updates needed

Paths in the site repository. Searched: `rq-2-37`, `earth-power`, `geostationary`, `ground solar`, `desert`, `83%`, `22%`, `7.3`, `340`, `per kg`, `kWh`, `MWh`, `rectenna`, `terawatt`, `A-023` in src, static/content, film, SITE-UPDATES.md. No plan or roadmap page on the site carries these numbers.

| Place | Says now | Should say | Kind |
|---|---|---|---|
| `src/content/research-questions/phase-2/rq-2-37-earth-power-route.md:36-54` | arrays $7.3, desert 6.1, elsewhere 11; arrays beat other sites in 83% | new dated section with the results table and the 2% / 63% split; keep the old one as history | edit |
| same `:48` | "sunny countries ... about level or cheaper" | sunny ground is cheaper in 64% of draws at the project's prices and practically always against Earth-made arrays | edit |
| same `:51` | "Still assumed: prices in space and the mass of the emitter sheet" | Earth-made prices sourced; space-made has no price; emitter bounded | edit |
| same `:72` | "The space prices are optimistic ... beat other sites about half the time" | at three times the prices 33% (2025 ground) | edit, dated |
| same `:97-99` (Proposed bet) | option 2, geostationary arrays first | option 3 first; arrays as a research line with a pass mark | edit |
| same `:101-109` (Revisit, How answered) | source the prices in space | done; add the new triggers and an outside check with the brief | edit |
| `src/content/research-questions/phase-2/rq-2-33-power-relay-architecture.md:29` | arrays need no receiver, see rq-2-37 | add: neither beats ground solar at Earth-made prices | edit |
| `src/lib/services/provisional-bom.ts:68` | $100-1,000 per kg, "the price has no source" | add: Earth-made would be $1,200-2,430 per kg, so 12 Mt cost $14-29T | edit |
| `src/lib/services/provisional-bom.ts:79-85` | $3.2B per 1 GW ground station, from rq-2-20 | add the sourced range $0.4-4.1B, middle 1.7 | edit |
| `static/content/bom-specs/phase-2/power-relay-stations/proposal.md:34` | $2.7T at ~$340 per kg | same remark | edit (dated note) |
| `static/content/bom-specs/phase-2/ground-receiving-stations/proposal.md:30` | $2-5B | same remark | edit (dated note) |
| `src/lib/services/content.ts:228` | arrays "would deliver more per square metre" | add: and ground solar is cheaper than both unless they are made in space very cheaply | edit |
| `src/lib/explore/CONSENSUS-ISSUES.md:460` (CI-44) | "proposes to build them first" | dated update; add the three proposed issues | edit |
| `src/content/blog/research-resolutions/resolved-swarm-roi-threshold-humanity-power.md:53, 107-112` | swarm falls to $0.02-0.08 per kWh; ground $0.02-0.05 | $0.13-0.38 per kWh at the project's prices, $0.58-1.63 Earth-made; firm ground power $0.05-0.18 in 2035 | dated correction in the post |
| `src/content/research-questions/phase-2/rq-2-20-.../conclusion.md:39` | $0.02-0.20 per kWh | leave: deliberation record. A dated note on the question page | notice |
| `src/lib/explore/core/economics.ts:19-21` | viewer picks 1, 5 or 10 cents | no change needed: assumed selling prices, not costs. Firm power is worth 5-18 cents | none |
| `film/src/story.ts:218` | "Then the power comes home" from the swarm | already SITE-UPDATES S-03; the text beside the film should now say ground solar comes first | text beside the film |
| `film/src/story.ts:219` | "A third of a terawatt" | stale since A-011 (0.16 TW), not by this study; already S-01 | film re-render |
| `SITE-UPDATES.md:17` (S-03) | "the plan puts arrays in geostationary orbit first" | ground first, if the bet is accepted | edit |

## Reproduce

In `publications/scripts`: `python run_earth_power_prices.py` (7 s), `pytest tests/test_earth_power_prices.py tests/test_earth_power_options.py` (25 tests, 1 s). Sources: `SOURCES.md` here.
Brief for an outside engineer: `publications/handover/earth-power-routes-brief.md`. Not sent to anyone.
