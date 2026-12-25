# Paper 01 recheck (A-029), 24 December 2026

Screening model. Paper version AP (newest); the site describes version AM. Headline numbers are the same in both.

## Short answer

The printed 85% reproduces exactly, but it does not survive equal terms. If Earth delivers on the same dates as the plant
on the Moon, local production becomes cheaper in **54%** of draws. If the first unit costs what the paper itself says a truss costs
($15-30M instead of $50-100M), it is **26%**. **With both, it is 3.5%.** The audit's 54% and 26% are right, but they are two separate
changes: 26% is the truss price *alone*, on the paper's own dates.

The paper therefore does not show that local production beats launch for a truss at up to 40,000 units (74,000 t). It does not
show the opposite for the swarm either: a larger plant whose capital grows slower than its output reaches 44%.

## Design

The task was written before the runs. This text was written after first exploratory runs with 2,000 draws, so it is not a
pre-registration.

- Decision: whether the plan may count on moving production into space at about 4,300 units.
- What would change it: crossover in less than half of the draws on equal terms.
- Equal terms: same draws, same delivery date for unit n, same product. The date used is the later (local) one, because Earth can
  wait and a plant that does not exist cannot deliver earlier. The value of Earth's earlier delivery is left out, which favours
  local production.
- Hand calculation: local units arrive about 5.5 + 1.1 years after the programme starts, at about 82% of the yearly rate. Moving Earth to those
  dates cuts its present value by 1.05^-6.6 = 0.72, and the slower rate takes off up to another 18%. That works like raising the capital from
  $65B to $90-110B, for which the paper's own table gives about 62-72%; the running cost, which does not shrink with it, pushes
  it lower. Found: 54%.

## Results (10,000 draws, r = 5%, horizon 40,000 units)

| Case | Crossover | By 20,000 units | Crossover unit, if any (P10 / P50 / P90) | Local cost over Earth cost at 20,000 units (P10 / P50 / P90) |
|---|---|---|---|---|
| Paper | 85.1% | 80.6% | 1,308 / 4,311 / 14,860 | 0.32 / 0.62 / 1.25 |
| Equal dates | 53.8% | 50.3% | 1,880 / 5,620 / 17,182 | 0.51 / 1.00 / 1.99 |
| Truss price on Earth, paper's dates | 25.6% | 20.3% | 4,340 / 11,007 / 26,206 | 0.81 / 1.48 / 2.76 |
| **Equal dates and truss price** | **3.5%** | 2.9% | 5,374 / 11,576 / 23,833 | 1.31 / 2.36 / 4.40 |
| Equal dates, both routes make the costly product | 29.8% | 26.9% | 2,153 / 6,639 / 19,410 | 0.71 / 1.38 / 2.62 |

The last row reads "one price" the other way: the local first unit is raised by the same factor, 3.3 (assumed).

## Paper against code

| Item | Paper | Code | Effect |
|---|---|---|---|
| Headline, medians, P10/P90, r = 3% and 8% | 85.1%; 4,311; 1,308-14,860; 91.9%; 75.0% | same | none |
| All 19 sampled inputs, ranges, correlations (Table 1) | | same | none |
| Cost, vitamin, plateau, schedule equations | | same | none |
| Capital payments | from t0 - 5, also before year 0 | payments before year 0 are moved to year 0 | 84.9% against 85.1% |
| Local transport time in the "baseline" column of the configuration table | 0.5 yr | sampled 0.25-2.0 yr (Table 1 is right) | text only |
| Re-crossing equation | undiscounted K | discounted K | text only |
| Logistic saturation: floor of labour cost | "C_mat = m p_fuel" ($0.37M) | half the Wright cost at n_half | not rerun |
| Learnable launch cost at 4,400 units | "declines by less than 0.3%" | declines by 31% (4,400^-0.044 = 0.69) | text wrong; launch learning moves the lump-sum crossover from 4,185 to 4,374, not "identical" |
| Product | "unpressurized structural truss segment" | $75M first unit; the paper gives $15-30M for "beams, trusses" | decides the result |
| Archetype test for the truss | said to cover the lower price | changes only the vitamin share and price; the first unit stays $75M | the test does not test it |

The product mismatch is in the paper, not a coding error. The timing choice is stated in the paper, with its direction; what
is wrong is to read the outcome as an advantage of local production. Paying five years later is open to both routes.

## Claims

| Claim in AP | Verdict | Old | New: equal dates / also truss price |
|---|---|---|---|
| Crossover in 85.1% of draws | falls | 85.1% | 53.8% / 3.5% |
| 80.6% of all draws favour local production at 20,000 units | falls | 80.6% | 50.3% / 2.9% |
| Median crossover ~4,300 (if any) | weakens | 4,311 (1,308-14,860) | 5,620 (1,880-17,182) / 11,576 (5,374-23,833) |
| Median with censoring ~5,350 | falls | 5,350 | 19,585 / none within 40,000 |
| Point estimate 3,749 units | weakens | 3,749 | 6,762 / none |
| "Three factors prevent crossover" | wrong | | equal dates prevent it in 46% of draws, the truss price in 74%, both in 96% |
| The discount rate changes whether, not where | holds, stronger | 92 / 85 / 75% at 3 / 5 / 8% | 76 / 54 / 29% (equal dates) |
| No crossover only above ~20% discount | falls | none at 20% | point estimate: none at 10% (equal dates) |
| Needed chance of technical success, 69% at 7,500 units | falls | 69% | 95% / never |
| Learning plateau adds 11 points | holds | 74 to 85% (we get 75) | 41 to 54% |
| Capital and Earth learning dominate | holds | | rank correlation +0.68 and -0.53 / +0.74 and -0.41 |
| Hybrid worth it from 20,000 units; revenue limit $0.94M | not rerun | | both rest on the old dates and price; known indexing fault M24 also open |

Without discounting, dates do not matter: 97% at the spacecraft price, 52% at the truss price. So the truss price also decides on its own.

## What decides it, and what is assumed

1. **Product price** (15-30 against 50-100 $M): both from the paper, neither from a quote. Assumed.
2. **Delivery dates**: a choice of comparison, not an input.
3. **Plant capital** ($65B median for 925 t a year): the paper calls it order of magnitude. Assumed. Half of the draws cross
   at about $70B (costly product) or about **$12B (truss)**, that is ~$13M per tonne of yearly output.
4. **Earth learning rate** 0.85.

## Attacks

- Second writing of the equations (`isru_recheck.py`) gives the same crossover unit as `find_crossover` on all 40 test draws, both date
  rules. "Consistent": same equations.
- Two halves of the sample: 85.1/85.1, 54.0/53.6, 3.5/3.5.
- Slower Earth learning (0.90) with truss price and equal dates: 14.5%. r = 3%: 12.1%.
- Where local production wins: capital at a tenth gives 99% (66% truss). 100 times the output with capital growing as
  output^0.6 gives 92% (44% truss); with capital growing in proportion, 30% (1.4% truss). The 0.6 is assumed. So the scale of the
  plant, not the unit count, is the open question for the swarm.

## Limits

Everything else is as in the paper: ranges, the $5M local first unit, one product, no failure of the plant, no yield loss, no
value for early delivery. The last three favour local production. Launch capacity is not a limit in the model; for
the swarm it is a separate reason for local production, which this paper does not test.

## What it changes in the plan

The bet: keep local production as the long-term route, but do not plan a switch at a unit count. Decide on the plant's capital per
tonne of yearly output. **Reconsider** when a design shows less than about $13M per tonne a year for simple structures (about $75M
for spacecraft-class products), or when launch capacity, not cost, is shown to bind. This agrees with rq-0-61, where Phase 0B
iron costs about five times Earth supply.

## Site updates needed

Search terms: 85%, 85.1, 4,311, 4,300, 3,749, 4,374, 5,350, 3,500 units, crossover, ISRU transition, rq-1-12, both blog slugs, Paper 01.
None in the explorer or `film/`. No phase cost is derived from the paper: `content.ts` and `bom-data` prices do not use it.

| Where | Now | Should be | Kind |
|---|---|---|---|
| `src/content/research-questions/phase-1/rq-1-12-isru-manufacturing-transition-point.md:56` | "Under review ... We have not checked that yet"; 26% "at the paper's own truss price" | checked: 54% equal dates, 26% truss price alone, 3.5% both | edit |
| same file, `:7` and `:60-104` | answered; 85%, ~4,300, switch at 3,700-4,300, hybrid from 20,000 | status investigating; new answer with table and capital trigger | edit |
| same file, `:118` | "optimal transition at ~3,500 units", completed | open | edit |
| `src/lib/services/content.ts:145` | "ISRU transition at ~4,300 units (... 85% convergence probability)" | "transition depends on plant capital; no unit count is supported" | edit |
| `src/lib/services/content.ts:898` | ISRU Transition Decision, months 120-132, no criterion | criterion: capital per tonne of yearly output | edit |
| `src/content/blog/research/isru-economic-crossover-paper.md:4,21,64-71,84,134-136,176` | 85% in the summary; "that check is open"; "Phase 1 Strategy is Confirmed"; "ready for submission" | result of this check | dated correction |
| same post, `:92-97` | 92 / 89 / 85 / 77% at 0 / 3 / 5 / 8% | code gives 96.6 / 91.9 / 85.1 / 75.0% | dated correction |
| same post, parameter section | "6-dimensional copula", "20 parameters" | 3 correlated inputs in the headline run, 19 sampled | dated correction |
| `src/content/blog/research/isru-crossover-point-findings.md:4,38,49,82-97,132-137` | ~3,500 units; "rigorous, peer-reviewed"; 85% | link to the check; not peer-reviewed | dated correction |
| `src/content/blog/research/nasa-thinkplatform-orbital-shipyard.md:38` | median ~4,300, never in 15% of runs | never in 46% (equal dates) to 96% (also truss price) | dated correction |
| `src/content/blog/announcements/from-theory-to-experiment-validation-tracking.md:31` | "ISRU costs cross over Earth launch at ~3,500 units" | overtaken | dated correction |
| `src/content/publications/index.yaml:6-12` | no note on Paper 01 | "headline does not hold on equal terms; revision needed" | notice |
| `src/lib/services/simulation/isru-economics/monte-carlo.ts:53` | default Earth output 100 units a year, local 500: Earth needs 100 years for 10,000 units, local 25 | same yearly output and dates; truss price selectable | simulator repair |
| `src/lib/services/simulation/isru-economics/cost-model.ts:244-330` | compares year-end totals at different unit counts | compare at the same count | simulator repair |
| `src/lib/components/questions/QuestionDetail.svelte:84` and the simulator page | "Find the ... crossover point" | notice until repaired | notice |

The browser simulator was run unchanged (300 runs, `browser-simulator.txt`): crossover in 64% by default. With Earth also at 500 a year it says 100%, with a
crossover at unit 1 in the low tail. That is the year-end fault, so neither number is usable.

**Proposed issues:** (1) the assembly-node text and the rq-1-12 recommendation rest on a crossover that fails on equal terms;
(2) the local-production simulator gives the routes different yearly output and compares unequal unit counts.

## Reproduce

`cd publications/scripts && python run_isru_recheck.py` (3.4 minutes, one core), tests: `pytest tests/test_paper_rechecks.py`.
In the original code: `run_mc_loop(..., common_schedule=True)`; the default is unchanged.
