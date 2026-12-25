# Paper 05 recheck (A-033), 24 December 2026

Screening model. Paper version B.

## Short answer

The archived code gives the printed 90.4%, but the paper prints other equations and inputs than the code runs. **No choice of water source
follows from this model**: depending on which printed or physically needed correction is made, the asteroid is cheaper in
3% to 100% of draws. The audit's figures are right as arithmetic: 62% with either the printed transit equation or the printed vehicle table, and
27% with both (audit: 28%). They still use a production limit the paper does not print. With everything as printed and the misprinted
payload equation corrected, it is 72%. If the tug may not make more trips than fit in 30 years, it is 5%.

## Design

The task was written before the runs. This text was written after first exploratory runs, so it is not a pre-registration.

- Decision: whether the plan may prefer asteroid water over lunar ice, or the other way round.
- What would change it: one source ahead in at least 80% of draws under every defensible reading.
- Equal terms: the same 100,000 draws for every case.
- Hand calculation: at 5.35 years and 5%, delay costs 1.05^5.35 = 1.30. The archived medians are 3,294 and 4,811 $/kg, a ratio of 0.68; times
  1.30 is 0.89, close to even. Found: 0.91 and 62%. Trips: 30 / (2 x 5.35) = 2.8 round trips, against 10-30 in the code.

## Results ($/kg, P10 / P50 / P90)

| Case | Asteroid cheaper | Asteroid | Moon | Asteroid over Moon |
|---|---|---|---|---|
| Archived code | 90.6% (90.4% with the paper's 10,000 draws) | 2,534 / 3,290 / 4,285 | 3,706 / 4,790 / 6,269 | 0.47 / 0.69 / 0.99 |
| Printed transit equation only | 62.2% | 3,311 / 4,373 / 5,777 | as above | 0.62 / 0.91 / 1.33 |
| Printed vehicle table and ranges only | 62.0% | 2,727 / 3,556 / 4,629 | 2,984 / 3,877 / 5,198 | 0.62 / 0.91 / 1.32 |
| **Both** (audit's second figure) | **27.0%** | 3,552 / 4,710 / 6,223 | 2,984 / 3,877 / 5,198 | 0.81 / 1.21 / 1.77 |
| Printed production equation only | 100.0% | 1,519 / 1,845 / 2,194 | 3,261 / 3,980 / 4,897 | 0.35 / 0.46 / 0.60 |
| **All as printed, payload misprint corrected** | **71.5%** | 2,156 / 2,720 / 3,523 | 2,609 / 3,140 / 3,675 | 0.66 / 0.87 / 1.19 |
| All as printed, literally | 3.1% | 3,809 / 5,339 / 8,677 | 2,662 / 3,200 / 3,743 | 1.16 / 1.69 / 2.79 |
| Printed, payload corrected, trips fit in 30 years | 4.8% | 3,592 / 5,311 / 8,133 | 2,609 / 3,140 / 3,675 | 1.12 / 1.71 / 2.68 |
| Archived code, trips fit in 30 years | 28.8% | 4,251 / 5,688 / 7,622 | 3,706 / 4,790 / 6,269 | 0.80 / 1.19 / 1.74 |

**Do we agree with the audit?** On the numbers, yes, within a point. On "the equation and inputs the paper prints", only in part: its cases keep
the code's unprinted extraction rates (50 kg/h at the asteroid, 100 at the Moon), which hold the asteroid plant at about 260 t a year instead of
the 500 t the paper prints. That omission works against the asteroid. The trip count works more strongly for it.

## Paper against code

| Item | Paper | Code |
|---|---|---|
| Payload equation | 1 - exp(-dv/ve): the propellant share | exp(-dv/ve). The 83.2% in the text comes from this; the printed equation gives 16.8% |
| Delay cost | whole delivered cost x (1.05^tau - 1), "about 30%" | 5% of the *transport* cost, capped at one year: about 1% |
| Production | ramp to 500 t a year, no limit | capped at rate x availability x yield; the rates 50 and 100 kg/h are not printed |
| Lunar vehicle | 20 t, $200M, 50 trips, 2.4 km/s | 30 t, $300M, 10 trips, 2.5 km/s |
| Lunar ranges | $100-400M; 25-100 trips; 400-480 s | $200-500M; 5-15 trips; 420-470 s |
| Asteroid vehicle | 10 trips; range 5-20 | 20 trips; range 10-30 |
| Lunar payload share | 56.8% beside 2.4 km/s | 56.8% belongs to 2.5 km/s |
| Water share of the rock, energy per kg | sampled; water share is "driver no. 4" (rho = -0.33) | **not used in the cost at all** (rho = 0.01 and -0.02) |
| Surface base | $5B, no range | sampled $3-10B |
| Not printed | | propellant price, cost per trip ($2M and $5M), thrust 2 N, learning rates, 30 years, ramp |
| Fleet | capital $10B and $15B, *and* vehicle cost per trip | same: the fleet is paid twice |
| Medians | 3,333 and 4,845 | 3,294 and 4,811 |
| Influence on asteroid cost | yield -0.61, fleet +0.51, availability -0.37, water share -0.33, dv +0.28 | yield -0.64, fleet +0.52, availability -0.36, extraction capital +0.31, trips -0.18; dv -0.02 |

The medians differ by about 1% and two of the printed correlations cannot come from this code. We did not find the version that made them.

## Claims

| Claim | Verdict | Old | New |
|---|---|---|---|
| Asteroid cheaper in 90.4% | falls | 90.4% | 27% to 72% as printed; 5% if trips must fit |
| 31% cheaper at the median | falls | ratio 0.69 (0.47-0.99) | 0.87 (0.66-1.19) to 1.71 (1.12-2.68) |
| Point estimate: 2,805 against 3,784, 26% cheaper | falls | 0.74 | printed vehicle table: 3,121 against 3,149 |
| Delay "narrows but does not close" the gap | falls | ~1% in the code | 30%; changes 90% into 62% |
| Payload share of electric tugs is the main reason | falls | | dv and Isp had almost no influence (-0.02, 0.00) in the code |
| Water share is a top driver; Moon wins only below 4% water *and* above 6 km/s, below 5% chance | wrong | | water share has no effect; the paper's own run has the Moon ahead in 9.6% |
| Yield matters most for asteroid cost | holds only with the unprinted cap | -0.64 | no influence with the printed production equation |
| Both cost more than $1,050/kg from Earth | holds | | but $1,050 leaves out the trip beyond low orbit; not checked further |
| Local water cheaper than Earth at 10,000-100,000 t | not supported | | 14,000 t over 30 years: 1,940 and 2,733 $/kg. Below $1,050 only at ten times that, *if* capital does not grow |
| Phobos above $15,000/kg | holds | | 16,723 |

## What decides it, and what is assumed

All are assumed; the paper gives no source for them.
1. **Trips per tug and the thrust behind them.** 2 N on 50 t means 5.35 years one way. The printed 10 round trips take 107 years, in a 30-year
   programme. With trips limited to what fits, the asteroid is cheaper in 0 / 5 / 47 / 93 / 96% of draws at 1 / 2 / 4 / 10 / 20 N. Even odds need about
   4 N per 50 t, 2.7 years one way.
2. **Extraction rates** (50 and 100 kg/h): 27% against 72%.
3. **Vehicle price and velocity change** (rank correlation 0.50 and 0.75 with trips limited).

## Attacks

- Our array version equals the archived model on all test draws; the second seed gives 27.1%.
- Paying the fleet once instead of twice: 98.6% on the archived code, 1.2% with trips limited. It widens whichever lead there is.
- The delay equation was checked another way: discounting the kilograms to their delivery date gives the same factor, 1.05^tau. The printed equation is right; the code is not.
- Where the asteroid wins: 10 N (about 200 kW of electric power at 60% efficiency, whose mass the model leaves out): 93%.

## Limits

No dry mass, power plant or return-trip propellant for either vehicle: "payload" includes the vehicle. Leaving out the electric power
plant favours the asteroid; leaving out the lander's flight back to the Moon favours the Moon. Ore grade costs nothing, which favours
the Moon (2-10% water against 5-15%). The lunar route has no electric leg after ascent, which favours the asteroid. The net
direction is not known. Ranges are the paper's.

## What it changes in the plan

The bet: choose no water source. D-05 (proposed) already keeps water as a desk study and a pilot only at a C-type target, so no Phase 0 baseline
or cost moves. "Design for asteroid water, Moon as hedge" loses its support. **Reconsider** when a tug design shows its round trip:
under ~5 years favours the asteroid, above favours the Moon; and once ore grade enters the cost.

## Site updates needed

Search terms: 90.4, 90%, 2,805, 3,333, 3,784, 4,845, 34%, Paper 05, water-extraction, val-011, lunar + cheaper/hedge, payload fraction, rq-0-27.
None in the explorer, `film/`, simulators, phase costs or BOM consensus texts. rq-0-27 already carries a notice and does not quote the paper.

| Where | Now | Should be | Kind |
|---|---|---|---|
| `src/content/blog/research/asteroid-vs-lunar-water-extraction-comparison.md:4,22-86` | 90.4%, $3,333 against $4,845, "Asteroids still win decisively", "design for C-type NEA extraction as the primary pathway", "under review" | no source is favoured; 27-72% as printed, 5% with trips that fit; delay costs 30% but was counted as 1%; water share not in the model | dated correction, new summary line |
| `src/content/validations/index.yaml:260-292` (val-011) | "cheaper in 90%+", partially validated, confidence 60 | unvalidated; a model is not a validation; result does not hold | edit |
| `src/content/blog/research/feasibility-reassessment-march-2026.md:69-75` | "Asteroids Win, and Now We Know Why" | overtaken | dated correction |
| `src/content/blog/announcements/pre-outreach-preparation-complete.md:44` | "win 90% of scenarios" | overtaken | dated correction |
| `src/lib/services/trl-assessment-legacy.ts:117,122,137` | 90%, $3,333/$4,845, "lunar is 34% more expensive" | same text, marked overtaken (it is the record of March 2026) | notice |
| `src/content/publications/index.yaml:38-44` | no note on Paper 05 | "paper and code disagree; no result to cite" | notice |
| `src/content/research-questions/phase-2/rq-2-32-comparative-feedstock-economics-multi-source.md` | open, does not mention the check | add: Paper 05 does not answer the water part; round-trip time and ore grade come first | edit |

**Proposed issue:** the water comparison lets a tug make 10-30 round trips of 10.7 years in a 30-year programme, and leaves ore grade out of the cost.

## Reproduce

`cd publications/scripts && python run_water_recheck.py -v` (7 seconds), tests: `pytest tests/test_paper_rechecks.py`. The original model is unchanged.
