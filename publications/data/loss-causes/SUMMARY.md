# A-049: how many collectors are lost to causes that ignore distance from the Sun?

Questions rq-2-2 (film life) and rq-1-19 (orbit), issue CI-91, item bom-2-1. Literature search and screening model, 2026-12-26.

## Short answer

**If collectors fail about as often as satellites, 21% (9–41%) of units at 0.81 AU are lost to causes that ignore distance, and the bet on
0.81 AU stands. Whether they do is unknown: no large sheet has a failure record.** The largest sail flown is 200 m², 250 times smaller than ours.

| One collector | 0.70 AU | **0.81 AU** | 1.0 AU |
|---|---|---|---|
| Lost to causes that ignore distance | 14% (6–26) | **21% (9–41)** | 31% (13–60) |
| … if every random loss ignores distance | 17% (7–37) | 28% (12–59) | not run |
| Ended by film wear | 69% (41–86) | 57% (24–81) | 50% (15–78) |
| Life of the film alone, years | 19 (14–22) | 36 (24–55) | 59 (35–108) |
| **Mean life of a unit, years** | 14 (11–18) | **25 (17–37)** | 38 (24–63) |
| Draws with more than 80% | 0% | 0% | 0.5% |

The rest are random losses that sunlight, heat or dust speeds up. Medians do not add up to 100%.

- **0.81 AU costs 0.90 (0.83–0.96) of 0.70 AU per MWh and wins 99.7% of draws**, by more than 5% in 86%. A third fewer units are built each year (0.68, 0.50–0.83).
- **The 80% was about right, as a cautious value, when counted at 0.70 AU.** With 80–90% of units lost at random there, 0.81 still wins 65% of draws; above 90% it wins 27%. The
  tie of a single draw lies at 87% (66–97%). Counted **at 0.81 AU**, where the film lasts longer, the tie of all draws lies near 99%. So a share of 80% seen in a swarm at 0.81 AU is no alarm.
- **A share is a poor trigger.** Early losses raise it and leave the orbit alone: with half of all units dead on arrival, 0.81 costs 0.86.
- **New weak spot: replacing units by plan.** If collectors are swapped for better ones before they are 13 years old, film life hardly counts and 0.81 costs 1–2% more than 0.70. It also lifts the share above 80% in
  93% of draws at 0.81 AU (replacement after 10 years). SpaceX replaces after about five.
- The zeros in the table follow from our ranges and are no proof. If units fail ten times as often and every loss ignores distance, 45% of
  draws pass 80% at 0.70 AU (73% at 0.81), and 0.81 still costs 0.97 (0.89–1.03).

## Records

Read in full or in the parts that matter, unless marked. Details and access: `research/rq-2-2-loss-causes/`.

| Record | Units, period | Lost early | Lost later, a year |
|---|---|---|---|
| Starlink 2019–2020 ([McDowell](https://planet4589.org/space/con/star/stats.html)) | 953 | 2.3% | 1.7% dead without control |
| Starlink 2021–2022 / 2023 / 2024–2025 (same) | 2,602 / 1,984 / 5,131 | 1.3 / 1.4 / 0.5% | 0.31 / 0.26 / 0.10% |
| … dead or lowered on purpose, same groups | | | 10 / 3.5 / 1.7%: upper bound, mostly policy |
| OneWeb 2020–2024 (same) | 650 | 0.2% | 0.07% (0.02–0.14) |
| Iridium Next, 2017–2026 (same) | 80 | 0 | none; below 0.33% (90% confidence) |
| Iridium, first generation (same) | 97, about 20 years each (assumed) | 2% | 1.6% |
| Starlink, survival curves ([arXiv](https://arxiv.org/abs/2603.25835)) | six years of orbits | raised | 4.6%, planned lowering included |
| 1,584 satellites 1990–2008 (Castet and Saleh, abstract; numbers from [Langer](https://s3vi.ndc.nasa.gov/ssri-kb/static/resources/document.pdf)) | 98 failures | 2.8% in year 1 | 9% in 15 years |
| 722 spacecraft (Fox et al., from Langer) | – | 3.5% in year 1 | 22% in 20 years |
| Small satellites 1990–2010 (Monas et al., from Langer) | 222 with anomalies | 40% in year 1 | 73% in 20 years |
| Sheets and sails 1999–2024 ([review](https://arxiv.org/abs/2411.12492)) | 7 opened | 1 tore: 16% (4–37) | no record |

Two launches with 8 or more early losses (a storm, a launch fault), one bad batch of 13, and launch failures are left out. A satellite counts its years even after it was lowered, so rates are a little low.

**Causes.** 300 satellites, over 2,500 reports ([Hecht 1985](https://everyspec.com/USAF/USAF-RADC/RADC-TR-85-229_20583/)): design 25%, environment 21%, parts 16%, quality 8%, operation 5%, other 6%, unknown
19%. Solar arrays, 458 anomalies ([Lao 2024](https://spw.aerospace.org/files/2024/07/5_EG3_Y.-Lao_Presentation.pdf)): environment is 24% of those with a cause, but 8% in low orbit. Wheels: bearings cause twice as many
major faults as all else ([Aerospace 2011](https://discovery.larc.nasa.gov/PDF_FILES/ATR-2011(5389)-1_ReactionWheelProcurementRecommendations.pdf)). Neither source says how many units were watched, so neither gives a rate.

**How each cause depends on distance**

| Cause | Law | Why |
|---|---|---|
| Opening, faults at first switch-on | none | happens before the unit leaves, at the same place for every orbit |
| Design, workmanship, software, cosmic rays, hits between units | none | in the unit or in the spacing; cosmic rays change 2–7% per AU ([Helios](https://arxiv.org/abs/1905.01052)) |
| Parts and electronics | heat | their own radiator sets it; follows 0–50% of the film (assumed). Only the extra failures count as heat |
| Particles, charging, light | power –2 | a fifth of random losses (5–34%) |
| Dust | power –1.8 (–1.3 to –3) | density –1.3 from Helios ([Grün and Zook](https://doi.org/10.1017/S0074180900066912)), speed –0.5 |
| Replacement by plan | none | a decision |
| Film wear | A-017 | light, heat, protons; 10% (0–30) of it ignores distance (assumed) |

Dust does not wear the film away: all grains together cut about 1 part in 10 million of the area a year at 1 AU (own sum from the Grün law; holes are larger than grains, by a
factor of a few to tens). It ends a unit only by hitting the bus: 0.2% a year (0.03–1.3) at 0.81 AU, on assumed areas.

## What decides it

1. **Random loss a year** (0.1 / 1 / 5%) sets the share: rank correlation 0.90. From satellites; for a sheet it is **assumed**.
2. **Film life at 0.70 AU** (10 / 20 / 25 years, consensus, **no test behind it**) weighs most in the cost, 0.39; then propellant and emitter mass, 0.33 each.
3. **Assumed** as well: how sharply film life ends, the area and grain that end a unit, heat of the electronics.

Every random loss ignores distance; cost at 0.81 against 0.70 AU, share lost at 0.70 / 0.81:

| Film at 0.70 AU lasts | 0.1% a year | 1% | 3% | 10% |
|---|---|---|---|---|
| 5 years | 0.73, 3 / 4% | 0.74, 8 / 12% | 0.75, 16 / 28% | 0.80, 41 / 62% |
| 10 years | 0.82, 4 / 5% | 0.83, 12 / 21% | 0.85, 28 / 46% | 0.91, 63 / 84% |
| 20 years | 0.91, 5 / 7% | 0.92, 21 / 35% | 0.94, 46 / 68% | 0.99, 85 / 97% |
| 40 years | 0.98, 7 / 11% | 0.99, 35 / 55% | **1.00**, 70 / 89% | 1.02, 97 / 100% |
| 80 years | 1.02, 11 / 18% | 1.02, 56 / 78% | 1.02, 90 / 98% | 1.03, 100 / 100% |

A long film life raises the share by itself, as asked. It also ends the case for 0.81 AU by itself: at 80 years and 0.1% a year the share is 11% and 0.81 loses.

## Attacks

| Attack | Share at 0.70 AU | Cost at 0.81 (P10–P90) | 0.81 wins |
|---|---|---|---|
| Every random loss ignores distance | 17% | 0.91 (0.84–0.97) | 99% |
| Ten times the random losses, causes as sourced | 44% | 0.91 (0.82–0.96) | 99% |
| **Ten times, and all ignore distance** | 77% | **0.97 (0.89–1.03)** | 72% |
| Falling failure rate of small satellites in place of ours | 72% | 0.90 (0.83–0.96) | 99% |
| Falling failure rate of 1,584 satellites | 10% | 0.90 (0.83–0.96) | 99% |
| Film as in A-017 (30% of wear ignores distance), random losses on top | 14% | 0.93 (0.86–0.99) | 96% |
| Film lasts 4 times the consensus | 28% | 0.99 (0.94–1.03) | 57% |
| Film at its weakest link to distance, 3 times the losses, all ignoring distance | 38% | 1.00 (0.96–1.03) | 44% |
| Emitter and bus outlive the film | 14% | 0.97 (0.91–1.01) | 85% |
| Replaced by plan at 5 / 10 / 15 / 25 years | 94 / 85 / 65 / 21% | 1.02 / 1.01 / 0.99 / 0.94 | 29 / 39 / 60 / 95% |

- **No attack makes 0.81 more than about 3% dearer at the median**, the worst corner of the grid included. The loss is small, the gain is large.
- **If the bet falls against 0.70 AU, 0.70 is still no choice:** Venus scatters a ring there (A-037). The other calm orbit is 0.65 AU, and it does worse: with ten times the
  losses 0.81 costs 0.90 (0.74–1.01) of 0.65, with replacement at 10 years 0.97 (0.86–1.04). 0.65 comes first only if film life plays no part at all, by about 3–4%.
- **Further out** is no better in a way that counts: 0.85 and 0.90 AU cost 0.99 of 0.81.
- With causes as sourced no failure rate flips the bet, because a part of the losses then grows towards the Sun. We do not lean on that: it rests on
  satellites near the Earth. The flips above count every random loss as ignoring distance.
- Drawing 400,000 units one by one gives the same shares and lives as the integral. Without random losses the model returns A-017. Same equations, so "consistent", not validated.
- Double the draws or another seed changes no share by more than 0.001.

**Against the hand calculation.** Shares agree (21% and 39% by hand for 1% a year, 21% and 35% here). The tie was put at 89%; it is 87% draw by draw.
The hand sum missed planned replacement and that early losses do not matter.

## What a collector must reach

For film of 20 years at 0.70 AU, about 40 at 0.81; 3% early losses.

| Film ends at least | Random losses a year, 0.70 AU | 0.81 AU | Failures per 10⁹ hours for all single points together, 0.81 AU |
|---|---|---|---|
| half of all units | 3.4% | **1.7%** | 1,900 |
| 80% | 1.0% | 0.5% | 550 |
| 90% | 0.4% | 0.2% | 210 |

- The best fleets reach 0.1–0.3% a year, but for five years and with little sheet. The older ones, at 1.6–1.7%, just pass the first row.
- **Electronics:** no single point of failure in control, pointing and link. With two of each and one failure in ten striking both (assumed), a unit goal of 1% a year over 40
  years allows each box 1.0% a year (1,200 per 10⁹ hours); a goal of 0.3% allows 0.46%. Without a spare: 0.33% and 0.1%.
- **Film strings:** at most 0.26% may fail each year to lose 10% of output in 40 years, so each string needs its own switch and none may take its neighbour along.
- Electronics that last 40 years are harder than film that does. At 0.81 AU the unit reaches 73% (49–88) of its film life, at 0.70 AU 81%.

## Replacement traffic (for A-050)

In a swarm of constant size, units needed a year = units / mean life.

| | 100,000 units, 0.70 AU | 100,000, 0.81 AU | 10¹² units, 0.81 AU |
|---|---|---|---|
| Replaced a year | 7,000 (5,500–9,500) | **4,000 (2,700–6,000)** | 4.0×10¹⁰ (2.7–6.0), 1,300 a second |
| Mass, t a year | 224,000 | 128,000 (77,000–213,000) | 1.3×10¹² (0.8–2.1) |
| Of these, dead at random and adrift | 1,900 | 1,500 (540–3,700) | 1.5×10¹⁰ (0.5–3.7) |
| Dead on arrival | 200 | 110 (40–320) | 1.1×10⁹ |

- Hand over: life 25 years (17–37) at 0.81 AU, 14 (11–18) at 0.70, 38 (24–63) at 1.0. The share replaced each year is 4.0%, 7.0% and 2.7%. A growing swarm is young and needs less.
- Same number of units, not the same power: a unit at 0.81 AU makes 0.83 of one at 0.70.
- 10¹² units lie 70 times above the 14 billion at which A-038 found that hits multiply in one ring within a century. Dead units must then be fetched, or spread over many orbits.
- The factories of A-017 for replacement at 1 TW rise by about 10% (–21 to +63) at 0.81 AU, to roughly 1,850, and by 24% at 0.70, to 2,700. Scaled, not rerun.

## The test that would settle it

The records cannot be transferred: they hold no sheet above 200 m², no film working for years as structure, no fleet inside 1 AU. What is needed:
- **Opening:** 22 openings without a fault show less than 10% early loss (90% confidence), 77 less than 3%. Ground and orbit, at a scale where the folds are the real ones.
- **Random loss:** 230 unit-years without a loss show less than 1% a year; 77 less than 3%; 23 less than 10%. The first 100 collectors give the answer on 3% within a year, on 1% in
  2.3 years (3.9 with one loss). Any orbit will do for causes that ignore distance.
- Record the cause and the age of each loss, and keep planned replacement apart. The SpaceX report shows how a count becomes useless without that.

The film test of A-017 cannot see any of this.

## What it changes in the plan

- **Orbit row (rq-1-19): keep about 0.81 AU (0.81–0.85).** 0.65 AU remains the second choice.
- **Proposed trigger**, in place of "more than ~80% of units are lost to causes that ignore distance": "random losses that ignore distance pass 10% a year (3% if film
  lasts 40 years at 0.70 AU), or units are replaced by plan before about 13 years, or film lasts beyond about 45 years at 0.70 AU". The part on 1.1 times the life stays.
- **New bet: a collector may lose 1% a year at random (reconsider above 1.7%, where film ends fewer than half of the units), with no single point of failure.** To be checked on the first 100.
- **Life in the plan:** use the mean life of a unit, 25 years (17–37) at 0.81 AU, not the film life.

**Proposed issues**
1. No failure rate of collectors has a source: 2–3% (bom-1-7, one model), 1–3% (rq-1-41, rq-1-42), 2% (rq-2-7; its simulator allows 1–5%), 3% (fleet simulator), 0.1–1% (rq-2-8, `conclusion.md:49`). Satellites give 0.1–1.7%.
2. The film life of 10–25 years and a random rate of 2–3% do not fit together at 0.81 AU: film would then end fewer than half of the units.
3. A published hole rate for thin film (arXiv 2204.08361, 1.3×10⁻⁶ cm² per m² a year) is about 600 times below the bare cross-section of the dust in its own flux law. We do not use it.

## Site updates needed

S-12 of `SITE-UPDATES.md` stays valid; film life there is for film alone, so add the mean life of a unit (25 against 14 years). S-14 unchanged. New rows:

| `file:line` | Says now | Should say | Kind |
|---|---|---|---|
| `src/content/research-questions/phase-1/rq-1-19-orbital-location-trade-analysis.md:66` | the bet falls if more than about 80% of units are lost to causes that ignore distance | 21% (9–41%) at 0.81 AU if collectors fail like satellites; no record of large sheets; new trigger | dated correction |
| `src/lib/explore/CONSENSUS-ISSUES.md:637-639` (CI-91) | the share is assumed, open | sourced from satellites, not transferable to a sheet; trigger as proposed | edit |
| `src/content/research-questions/phase-2/rq-2-2-membrane-long-term-degradation.md:33` | the rate of film degradation shapes the mission | add: film ends about 57% (24–81%) of units at 0.81 AU; the rest fail before | dated note |
| `src/content/research-questions/phase-2/rq-2-12-failure-mode-distribution.md:56` | build failure models from MIL-HDBK-217 | records show a falling rate that such constant-rate models miss; causes and rates in `research/rq-2-2-loss-causes/` | dated note |
| `src/content/research-questions/phase-2/rq-2-7-depot-spacing-logistics-architecture.md:74` | 2% annual failure rate, no source | satellites 0.1–1.7%; planning value 1% | dated note |
| `src/content/blog/research/depot-spacing-logistics-findings.md:29`, `:78` | 2% annual failure rate = 200,000 failures a year | the same note: 1% as planning value, 0.1–1.7% in satellites | dated correction in the post |
| `src/lib/services/simulation/depot-logistics/monte-carlo.ts:32`, `src/lib/services/simulation/fleet-logistics/monte-carlo.ts:26` | 2% and 3% a year, no source | one shared default of 1%, with source; results on the pages rerun | simulator repair |
| `src/content/research-questions/phase-1/rq-1-5-membrane-deployment-reliability.md:49` | 99% needs about 300 openings without failure | right; add the flight record: 1 of 7 sails tore, largest 200 m² | dated note |
| `src/content/research-questions/phase-2/rq-2-34-factory-fleet-size.md:30` | 2,200 factories at 0.70 AU, 1,700 at 0.81, for wear alone | about 2,700 and 1,850 with random losses (scaled) | dated correction |
| `src/lib/explore/CONSENSUS-ISSUES.md:440` | the same | the same | edit |
| `static/content/bom-specs/phase-2/collector-satellites/consensus.md:29` | life 10–25 years | dated note: film alone; a unit lasts 14 years (11–18) at 0.70 AU and 25 (17–37) at 0.81 if it fails like a satellite | dated note |
| `src/lib/services/simulation/reliability-model.ts:171-190` | 5% early losses, wear from year 8, no source | 3% (0.5–15) early; wear set by film life | simulator repair |

Search terms: `0.81`, `80%`, `ignore distance`, `failure rate`, `fail … a year`, `MTBF`, `infant`, `wear`, `lifetime`, `factories`. In `film/` nothing beyond S-04, whose 1,700 becomes about 1,850.

## Limits

- Every rate comes from satellites near the Earth. Common faults of a batch are left out; one bad batch can outweigh all of this.
- A unit either works or is lost. Partial loss, and repair, are left out; with 9 of 10 random losses repaired nothing changes in the orbit (0.90).
- The film model, costs and their limits are those of A-017 and A-037. The even split of wear over light, heat and protons is still assumed.
- Refused by servers: Koons 1999, the Southampton study of small satellites, Dubos et al. Weibull fits are second-hand, from the thesis.

## Rerun

`cd publications/scripts && python run_loss_causes.py` (about 95 s on one core of a busy machine, writes `results.json`); tests: `pytest tests/test_loss_causes.py` (12). Counts from McDowell's
pages were taken on 2026-12-25 and are typed into the model; the pages change daily.

---

## Design (2026-12-26, written after the search and before the code)

**Decision.** Does the swarm orbit stay at about 0.81 AU? The bet needs film wear to end most collectors.

**What would change it.** The share of units lost to causes that ignore distance lies above the flip in a sizable part of the draws
(we call 20% of draws sizable), or 0.81 AU is no longer cheaper than 0.70 AU at the median. Then the orbit is chosen on calm rings and cost with equal film life.

**Quantities.** (1) For one collector at 0.70, 0.81 and 1.0 AU: share of units lost to early failure, to random causes that ignore
distance, to random causes that depend on sunlight, heat or dust, and to film wear. (2) Mean life. (3) Cost per MWh and units built a
year at 0.81 against 0.70 AU, same draws. (4) The share at which the orbits tie. (5) Failure rate that lets film end the life.

**Model.** Three competing risks. Early: a chance to fail at the start. Random: a constant rate, measured near the Earth, split over causes with
their own law of distance. Wear: Weibull around the film life of A-017, without its "steady" part, which this study replaces. Cost uses the
expected discounted output of a unit whose life is random (renewal), in place of one fixed life.

**Equal terms.** Same unit, same draws, same early failures at every distance: a unit is deployed and checked before it leaves.

**Two different shares.** A-017 varied the share of the *wear rate at 0.70 AU* that ignores distance and found a tie near 80%. The plan's
trigger speaks of the share of *units lost*. With wear-out these are not the same number; both are computed.

**Left out, and the direction.** Repair (removes random losses, favours 0.81). Partial loss of output (unknown). Longer trip inwards (favours
0.81). Failures that spread through a whole batch (ignore distance, favours 0.70).

**Hand calculation**
- Film alone lasts 2.3 times as long at 0.81 as at 0.70 AU (A-017 without its steady part), and about 5 times at 1.0.
- Random rate 1% a year, film 20 years at 0.70: lost before the film ends 1 - exp(-0.2) = 18%; at 0.81 with 46 years 37%; at 1.0 with 100 years 63%.
  With 3% early losses: about 21%, 39% and 64%. The share rises with distance because film lasts longer there.
- 80% at 0.70 AU needs a rate of 1.6 / 20 = 8% a year.
- Mean life: 18 against 37 years, ratio 2.0. The tie of 1.11 needs (1 - exp(-2.3x)) / (1 - exp(-x)) = 1.11, so x = 2.2 and a share of 89%:
  a rate of 11% a year with a film of 20 years, or 1% a year with a film of 220 years.
- So the bet should stand unless collectors fail ten times as often as satellites, or film lasts ten times the consensus.
