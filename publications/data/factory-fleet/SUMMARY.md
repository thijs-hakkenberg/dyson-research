# How many factories, how fast do they copy, and what limits them? (A-015; rq-2-34, rq-1-44, rq-0-45; P2-F03, CI-39, CI-49, CI-85)

> **27 December 2026 (A-078):** the machine shop on Earth named here as the test that settles the copy time does not. It explains 4% of the uncertainty; a refinery test 53%.

Screening model, 26 December 2026. Middle values with P10-P90 in brackets. No machine has shown the number that decides the copy time, so read the years as a test of the plan, not as a forecast.

## Short answer

**Copying in 12-24 months is possible on paper, but only if nearly the whole factory works on it.** From mass flow alone a copy takes **19 months** (10-37) with 90% of the time spent on it, and 57 months (30-111) at the 30% the consensus recommends.
After failures, factory life and spares the fleet doubles every **30 months** (13-134). At 30% it never doubles in 57% of draws.

**Sending 1 TW to Earth is not a Phase 2 goal that factories can carry.** Wear alone takes about **3,800 factories** (1,900-8,700), once the laser sheet, spares and replacement of factories are counted. The bet of 2,600 misses 1 TW in 78% of draws.
Earth would have to supply some 510,000 t of parts a year (280,000-970,000), about 7,400 launches (4,100-14,000). Those parts alone cost about $130 per MWh (62-280).

**A swarm that uses its power on board needs about 90 factories** (50-190) for 1 TW, because it skips the lossy beam. That leaves out the load itself, which would weigh far more than the collectors (see attacks).

**New bet: aim for at most 320 factories, with a stop at 40.** Do not size the fleet for beamed power.

## 1. Output per kilogram of factory: the number A-050 needs

| kg of product per kg of factory a year | Value | Standing |
|---|---|---|
| Film alone | 0.08 (0.04-0.14) | ground cell lines, scaled to a node |
| Collector with laser sheet, assembled mass | **0.14** (0.08-0.23) | same; the sheet is heavy per m2. About 55% of it is made locally |
| Collector without sheet | 0.08 (0.04-0.14) | same |
| **Machinery, at real uptime** | **0.66** (0.34-1.25) | **assumed**: 1.0 (0.3-3.0, ends of the range) running all the time, x uptime |
| Machinery, second method, added over the steps | 1.2 (0.8-1.8) | mostly assumed, one sourced step (refining) |
| Silicon crystal on the ground, whole PV site | 1.1-1.2 | IEA PVPS 2026; a precise product, polysilicon bought in |
| Design studies | 0.4 (Metzger 2013), 1.0 (NASA 1982, assumed there), 2.2 (General Dynamics 1979) | on paper |
| Consensus documents, metal output | 1.5 (Claude 4.5), 2.0 (Claude 4.6), 6 (GPT's 40 t a day over 2,400 t; 24-49 over its own 300-600 t) | no source given |

**The two rates differ by a factor of 5 to 9.** A factory that made machinery as slowly as it makes collectors would need 91 months (55-152) for a copy. The consensus film figure and its metal figure differ by 17-70 times, and the copy time rests on the metal figure.

**Film output holds up.** A silicon module site of 5 GW a year makes 25.5 million m2 with 21,700-24,200 t of machines: 1,050-1,180 m2 per tonne a year, or 710 with the steel of its buildings. With a third of a node being such machines, that gives 3,080 m2 a day (2,100-4,730). The consensus says 2,000-5,000.
This assumes that machines for space weigh what they weigh on Earth and need no people.

| Copy time, months | Whole factory | 90% of its time | 30% |
|---|---|---|---|
| Mass flow only: 2,400 t x closure / own output | 17 (9-33) | **19 (10-37)** | 57 (30-111) |
| Fleet doubles, after failures, life and spares | - | **30 (13-134)**; never in 3% | never in 57% |
| The same, if each new machine works at once | - | 19 (8-61) | 330 (39-never) |
| Second method | - | 11 (7-16) | - |

- At 90% the copy takes less than 24 months in 68% of draws, at 30% in 3%.
- Output needed, running all the time: 1.5 kg per kg for 12 months, 1.0 for 18, 0.76 for 24, 0.51 for 36 (at 90%); three times that at 30%.
- **For A-050:** use a doubling time of 30 months (13-134) with whole copies, or 19 (8-61) if machines work at once, and 0.14 kg of collector per kg of factory. Do not use the metal output of the consensus as collector output.

## 2. Two cases

Same draws, dates and factory; goal is usable electric power, on Earth (A) or on the collector (B). Years count from the start of Phase 2; "never" means not within 150 years.

| | Factories | 100 GW, year | never | 1 TW, year | never | Launches a year at the peak |
|---|---|---|---|---|---|---|
| **A, sends power away** | 640 | 47 (22-never) | 22% | - | 100% | 1,200 |
| | 1,280 | 31 (16-118) | 8% | never | 98% | 2,500 (1,400-4,100) |
| | 2,560 (old bet) | 28 (14-108) | 7% | never (64-never) | 78% | 4,900 |
| | 5,120 | 28 (13-114) | 8% | 72 (34-never) | 34% | 9,800 (5,100-16,300) |
| | 10,240 | 29 (13-120) | 8% | 45 (28-never) | 13% | 19,600 |
| | 20,480 | 31 (14-121) | 8% | 41 (26-145) | 10% | 39,200 |
| **B, load on board (load not counted)** | 40 | 15 (8-46) | 4% | - | 97% | 44 |
| | 80 | 13 (7-49) | 5% | never (39-never) | 63% | 87 |
| | 160 | 14 (7-55) | 5% | 38 (20-never) | 17% | 175 |
| | **320** | 16 (7-58) | 5% | **25 (13-86)** | 6% | 350 (190-570) |
| | 640 | 18 (8-59) | 5% | 22 (11-84) | 6% | 700 |

| Holding 1 TW | A | B, without its load |
|---|---|---|
| Collectors in place | 744,000 (534,000-1,040,000) | 26,700 |
| Worn out each year | 27,700 (17,100-45,900) | 990 (700-1,470) |
| Factories | **3,800 (1,900-8,700)** | **92 (50-190)** |
| Imports, t a year | 510,000 (280,000-970,000) | 5,900 (3,400-10,600) |
| Launches of 100 t a year | 7,400 (4,100-13,900) | 84 (48-153) |
| Cost of those imports a year | $1.2T ($0.5-2.5T) | $13B ($6-28B) |
| The same per MWh | $131 (62-281) | $1.5 (0.7-3.1) |
| Imports until 1 TW stands | 23 Mt (13-42), $51T with 5,120 factories | 0.26 Mt (0.18-0.43), $0.6T with 320 |

"Until 1 TW stands" covers only the draws that get there.

- **From 1,700 to 3,800.** The earlier figure counted film only. The laser sheet needs 1.45 times the factory time (1.3-1.75), the ground-based film rate is close to the old one, and holding the fleet itself takes about a quarter of all factory time.
- **The laser sheet per collector:** tile coating 10 t-years of machine time, laser chips 5.5, placing parts 1, against 41 for the film. This rests on area and chip count; the weight of a laser chip factory has no source.
- **Imports sit in the collectors, not in the factories.** Of the yearly imports in case A about 80% are parts for collectors. The 195,000 t of CI-49 is real but small beside 23 Mt.
- **Power for the factories** (CI-85), 20-50 MW each, is taken from the swarm in every run. 320 factories need 11 GW, 5,120 need about 180 GW: 0.6% of what the 1 TW swarm of case A makes at the collectors (31 TW).

## 3. When imports stop being the limit

At 100 t a launch and 1.44 t to low orbit per tonne at work. For scale: two Starship sites are cleared for 69 launches a year (`material-demand`).

| Share made locally that is needed | 100 launches a year | 1,000 | 3,000 | 10,000 |
|---|---|---|---|---|
| **Collector, case A, hold 1 TW** | 99% | **92% (86-96)** | 76% (58-87) | 21% (0-56) |
| Collector, case B, hold 1 TW | 41% (0-66) | none | none | none |
| Factory, last doubling to 320 | 96% (92-98) | 59% | none | none |
| Factory, last doubling to 1,280 | 99% | 90% (80-95) | 69% | none |
| Factory, last doubling to 5,120 | 99.7% | 97% (95-99) | 92% (85-96) | 74% |

- Expected local share: 31% of a collector as designed now, 55% (47-62) after a redesign, 73% (66-80) without the laser sheet. Factories 90-98%.
- **So in case A imports stay the limit** unless electronics and lasers are made in space. With 1,000 launches a year the swarm can hold 180 GW (90-320). With the best fleet size, 640, it still never reaches 100 GW in 35% of draws; more factories make it worse, because their own parts use up the launches.
- **In case B, 94% closure is enough** for 320 factories at about 100-350 launches a year. With only 100 launches, 1 TW is missed in 77% of draws.

## 4. Copying errors (rq-0-45)

A copy loses a fixed share of the quality its parent had: S = q^n, the form used by Kowald (2015), who took 5% as an illustration; rq-0-45 mentions 1%. **No measured value exists.** Generations: 9 for 2,560 factories, 25 and 38 for much larger fleets.

| Lost per copy | Quality after 9 / 25 / 38 copies, uncorrected | Time for all copies against perfect | Faults to find and repair in each copy to hold 95% | To hold 99% |
|---|---|---|---|---|
| 1% | 0.91 / 0.78 / 0.68 | 1.04 / 1.13 / 1.21 | 16% | 50% |
| 2% | 0.83 / 0.60 / 0.46 | 1.09 / 1.29 / 1.49 | 28% | 66% |
| 5% | 0.63 / 0.28 / 0.14 | 1.24 / 1.98 / 3.0 | 49% | 83% |

- **For 320 factories (6 copies) uncorrected loss is a nuisance; for A-050 (25-38) it stops growth.** For a fleet at the quality of its tenth copy, 2% per copy raises the chance of missing 1 TW in case A from 34% to 55%, 5% to 83%.
- **Modest inspection holds it,** because repair resets the start of every copy. Finding a third to a half of the faults is enough at 2-5%.
- **What inspection never looks for keeps adding up.** With 2% lost, 90% of visible faults repaired and a fifth hidden, quality is 0.90 after 25 copies and 0.86 after 38; with half hidden 0.78 and 0.68.
- Copying the gauges too makes little difference as long as most faults are found (52% instead of 49% needed at 5%). Bringing master gauges and software checks from Earth costs a few kilograms and removes the doubt, so do that.
- The model says nothing about a design fault that all copies share.

## 5. Smallest useful cell production (rq-1-44)

| | Film a year |
|---|---|
| Phase 1, 900 collectors in 9.5 years | **4.7 km2** |
| One ground site of 5 GW a year | 25.5 km2 |
| Hold 1 TW, case B | 49 km2 (35-73) |
| Hold 1 TW, case A | 1,380 km2 (860-2,300) |

Phase 1 needs a fifth of one present-day silicon site by area, so its cell supply is a question of a light, space-proof film and not of volume. A swarm that beams 1 TW needs about 54 such sites for replacement alone.

## 6. What decides it, and what is assumed

- **Copy time:** the output of machinery per kilogram of factory (rank correlation -0.97). **Assumed.** Everything else is small.
- **Factories for wear, case A:** collector life (-0.47, no test behind it), the link (-0.43), film line output (-0.38, sourced on the ground), machinery output (-0.38, assumed), share of the node that is machines (-0.25), uptime (-0.25, assumed).
- **Assumed without any source:** uptime, factory failures (2-10% a year), weight of the laser chip lines, parts per tile, passes for coating, share made locally per class.

## 7. Attacks

| Attack | Factories for wear, A | A: 1 TW missed, 5,120 | B: 1 TW, 320 factories |
|---|---|---|---|
| Base | 3,800 (1,900-8,300) | 34% | year 25 (13-89), missed 6% |
| Machinery at 0.3 kg per kg | 19,200 | 100% | missed 99%, and **100 GW missed in 95%** |
| Machinery at 1 | 3,540 | 25% | year 23 (18-33), 0.4% |
| Machinery at 3 | 2,860 | 13% | year 11 (8-16), 0% |
| 30% of the time on copies | same | 80% | **missed 68%** |
| New machines work at once | same | 32% | year 19 (11-50), 3% |
| Film line at 2,500 m2 per t, no crystal or wafer needed | 2,140 | 13% | year 19, 5% |
| Film line at 700 m2 per t | 6,250 | 69% | year 35, 11% |
| Laser sheet takes three times the work | 6,280 | 66% | - |
| Collectors live half / twice as long | 7,570 / 1,890 | 78% / 14% | missed 17% / 5% |
| Factories fail 1% a year | 3,410 | 25% | year 22, 1% |
| Link of 20% instead of 3% | **600** (320-1,240) | 8% | - |
| 1,000 launches a year | same | 100% | unchanged |

- **Setting in which the old bet of 2,600 holds:** machinery at 3 kg per kg, light film lines, 98% closure and 1% failures, all at once. Then wear takes 1,600 (900-3,000) and 2,560 factories miss 1 TW in 17%. Imports still cost $103 per MWh, because they sit in the collectors.
- **Setting in which beaming works for the factories:** a link near 20%. Wear then takes 600 factories, imports cost $20 per MWh (10-41).
- **The load in case B is the weak point of the comparison.** At an assumed 5 kg per kW, renewed with the collector, 1 TW of computers with radiators weighs 5 Mt and takes 185,000 t a year, 30 times the collector parts. If all of it comes from Earth that is about 2,700 launches a year against 7,400 for A.
  Near 14 kg per kW the two cases import the same. Case B wins on factories in any case, but on imports only with a light or locally made load. A-048 has to give that mass.
- **Second method for copying** gives 11 months against 19. It leaves out integration, test and idle machines, so we keep the slower one and let the range cover both.
- **Old model:** with its film rate and nothing else counted the new code gives the 1,680 (950-2,910) of the film study within 8%. `swarm_buildup_model.py` is untouched and still gives its archived result.
- **Stability:** double draws and another seed move the share of misses by at most 1.5 points and medians by at most 3 years (1 TW, case A); half the time step moves them by less.

## 8. What it changes in the plan

**Would the plan change? Yes, on two of the three tests:** wear exceeds the old bet and what launches can feed (case A), and copying at the recommended 30% takes far longer than 24 months.

**Bet for bom-2-3: at most 320 factories (six doublings from five), with a stop at 40 (three doublings).**
- 40 factories give 100 GW on board in year 15 and need some 45 launches a year. Going from 40 to 320 costs little delay and lifts the chance of 1 TW from 3% to 94%.
- While copying, put about 90% of factory time into it. Drop the 30% rule.
- No fleet for beamed power. Ground solar and wind with storage stay first for Earth.

**Copy beyond 40 only if** a user for the power is signed, and the first two copies show at least 0.75 kg of machinery per kg of factory a year, running all the time (a copy within 24 months at 90%).
**Stop copying at all if** the first copy shows less than 0.5 (36 months or more), or factories are lost faster than about 10% a year.
**Go beyond 320 only if** the link is shown above about 20%, or at least 90% of a collector including its lasers is made in space, or A-050 finds a reason to grow the swarm itself.

**What would settle it:** a small machine shop on Earth, running without people for a year, that makes its own parts, weighed in and out. That measures the number that decides the copy time. It belongs in Phase 1 (CI-48 notes that no work item develops copying).

**Hand over.** A-050: section 1 and the table of section 4. A-048: the mass of the load per kW, and whether it can be made locally. rq-2-20: years and collectors for 100 GW and 1 TW from section 2.

## 9. Limits

- Ore supply, travel between asteroids, first design and commissioning are left out; all make growth slower.
- Any part of a factory can switch between copying and collectors. Real lines cannot, which makes growth slower.
- Machine weights are those of ground plants with gravity, air and people. Lighter machines are possible, extra shielding and radiators too.
- Ground stations, relays, their mass and cost are in the timing but not in the import cost.
- Import prices per kg stay the same whatever the volume.
- The PV site buys polysilicon, glass and gases. Its machines are therefore a low estimate for a node that starts from ore.

## 10. Sources

Opened:
- [IEA PVPS T12-33:2026](https://iea-pvps.org/wp-content/uploads/2026/07/IEA-PVPS-T12-33-2026-REPORT-LCI-2026.pdf), full text searched: machines of 2,700 t (wafer), 2,480 t (cell), 3,010 t (panel), 6,550 t (services), tables 56-59; yearly output of the 5 GW site. The mass of the crystal pullers is derived: 0.0367 kg of machine per kg of ingot over the life of the plant gives 6,960-9,500 t.
- Brailovsky et al. 2024, [Energies 17, 2540](https://www.mdpi.com/1996-1073/17/11/2540), page text: same site, 10-year life of machines.
- [NASA CP-2255, self-replicating lunar factory](https://nss.org/wp-content/uploads/2017/07/1982-Self-Replicating-Lunar-Factory.pdf), text searched: a 100 t seed is *assumed* to make 100 t a year.
- Metzger et al. 2013, [Bootstrapping Space Industry](https://sciences.ucf.edu/class/wp-content/uploads/sites/23/2017/04/Bootstrapping-Space-Industry.pdf), text searched: first set 7.7 t, about 6 t in two years.
- Kowald 2015, [arXiv 1605.02169](https://arxiv.org/pdf/1605.02169), first half read: S = q^n, 5% per copy as an illustration.
- [Coherent SES30](https://www.coherent.com/components-accessories/diode-lasers/single-emitters/SES30-975X-230-10), page: 30 W from a 230 um stripe. The length of 4.2 mm was seen in a search result only.
- [Siemens HS60](https://www.exapro.com/siemens-hs60-p260429330), dealer page: 3,500 kg, 60,000 parts an hour in theory.
- [Taipei Times 2019](https://www.taipeitimes.com/News/biz/archives/2019/09/17/2003722400), page: WIN Semiconductors goes to 41,000 wafers a month by adding 5,000. Wafer size (six inch) from search results.
- Consensus and model documents of bom-2-3. General Dynamics 1979 as read for `material-demand`.

Seen in search results only: Haas VF-2 (3,539 kg, 22.4 kW), used in the second method; a display coating machine of 280 t for 10 m2 glass (Applied Materials, page refused), not used. **No figure was found for the weight of a whole display line or laser chip factory**; the sheet therefore uses solar lines plus a chip estimate.

## 11. Proposed issues

1. The consensus of bom-2-3 gives factories 30% of their time for copying and a copy time of 18-24 months. With Claude's own 10 t a day that takes 25 months at full uptime; the metal output needed for 18 months at 30% is 1.4 times what it states.
2. Claude 4.6 gives a copy in 7 months at 60% of 5,000 t a year; its own numbers give 9.8.
3. rq-0-28 and rq-0-45 say a foundry makes about 25 copies of itself in 12 months. That is one over the imported share (4%), which limits copies per tonne imported, not per year. It would take about 25 kg of machinery per kg of factory a year; the best design study has 2.2.
4. The film output and the metal output of one node in bom-2-3 differ by 17-70 times in mass, so it is unclear what the rest of the metal is for.
5. The $150B of bom-2-3 names no imports; the budget post of February has $80B for all imported parts of Phase 2. 320 factories take 46,000 t of parts for the factories, and some 260,000 t in all with their collectors until 1 TW on board, about $0.6T ($0.3-1.1T).

## 12. Site updates needed

Line numbers from dyson-audit at 704c240. Searched: factories, factory, replicat, copies itself, 1,300, 2,600, 1,280, 2,560, 5,120, 320, 12-month, 18-24, closure, bom-2-3, 25 copies. Model specs and deliberation records left alone.

| file:line | says now | should say | kind |
|---|---|---|---|
| `src/content/research-questions/phase-2/rq-2-34-factory-fleet-size.md:30` | the bet of 2,600 needs a new look; 1,700 at 0.81 AU | 3,800 (1,900-8,700) with sheet, spares and factory life; 92 (50-190) for power used on board | dated update |
| same file `:36-53` | table with the 8-12% link; sheet not counted | tables of section 2 | edit |
| same file `:55-73` | bet 2,600, stop at 1,300 decided at 100 GW; four next steps | at most 320, stop at 40, triggers of section 8; the four steps are done | edit |
| `src/content/research-questions/phase-0/rq-0-45-autonomous-replication-failure-modes.md:27` | about 25 copies per 12 months | that figure mixes imports with speed; a copy takes 19 months (10-37) at best effort | dated note |
| same file, "Why This Matters" | 1% a copy gives 10% after 10 | add 25 and 38 copies and the inspection needed (section 4); state: first model, no measured loss | edit |
| `src/content/research-questions/phase-0/rq-0-28-isru-cost-methodology-validation.md:93` | each foundry makes ~25 copies per 12 months | same note | dated note |
| `src/content/research-questions/phase-1/rq-1-44-minimum-viable-pv-production-rate.md` | open, no figure; Phase 2 "millions to billions of units" | 4.7 km2 a year for Phase 1, a fifth of one 5 GW site; 49 or 1,380 km2 a year to hold 1 TW | edit |
| `src/content/research-questions/phase-2/rq-2-20-swarm-roi-threshold-humanity-power-needs.md:97` | 1 TW needs 160,000-250,000 collectors | 744,000 (534,000-1,040,000) for power on Earth, 26,700 for power on board, at 0.81 AU | dated update |
| `src/content/research-questions/phase-2/rq-2-17-fleet-coordination-scale-constraints.md:26` | copy cycles of 18-24 months, 30% of capacity on copies | 19 months at 90% effort, doubling in 30; at 30% the fleet fails to grow in 57% of draws | dated note |
| `src/lib/services/content.ts:284`, `:294`; `src/lib/services/bom/bom-data.ts:322` | 12-month replication cycle produces all subsequent capacity | copy 19 months (10-37), fleet doubles in about 30; imports not in the $150B | edit, both files together |
| `src/lib/services/content.ts:285-286`, `bom-data.ts:316` | 5 self-replicating facilities | 5 at the start, up to 320 | edit after adoption |
| `src/lib/services/content.ts:215` | "self-sustaining production capacity" | add: electronics and lasers still come from Earth | edit |
| `src/lib/explore/CONSENSUS-ISSUES.md:432` (CI-39) | floor 1,700 at 0.81 AU | 3,800 or 92, by use | dated update |
| same file `:500` (CI-49) | 195,000 t for 1,300 factories | 46,000 t for 320; imports for collectors are far larger | dated update |
| same file `:618` (CI-85) | up to 256 GW | 11 GW for 320 factories; counted in the model since this study | dated update |
| `src/lib/explore/core/tours.ts:692` | aim to copy themselves every 18-24 months | add: our estimate is 19 months of nearly full effort, never shown | edit |
| `src/lib/explore/core/tours.ts:857`, `sandboxes.ts:157-162` | copy times of 12, 14 and 18 months per model | keep as the models' claims; add that mass flow gives 19 (10-37), and the simulator has no losses of factories | notice |
| `src/lib/services/simulation/self-replication/` | copy time is an input; factories never fail or wear out; quality lowers closure only | output per kg, factory life and failures as inputs | simulator repair |
| `src/content/blog/research/self-replication-closure-threshold-findings.md` | quality beats closure | holds for many generations; add that output per kilogram and factory losses decide the copy time, and that repair in each copy holds quality | dated correction |
| `src/content/blog/research-resolutions/budget-methodology-revision-capacity-cost-model.md:75-77` | foundries are the main cost driver, not the collectors; $80B of imports | with beamed power the imported collector parts cost far more ($1.2T a year at 1 TW) | dated correction |
| `film/PHASING.md:16` | 530 factories for replacements | 3,800 (1,900-8,700) for beamed power, 92 without; changes S-04 | edit |
| `film/PHASING.md:30` | growth stops at 320 to keep them countable; the plan gives no number | 320 is now the proposed bet | edit after adoption |
| `film/PHASING.md:41`, `film/src/story.ts:238` | one collector every 10-25 days | every 24 days (15-36), or 35 (23-54) with a laser sheet; if the film keeps showing the beam | film text, with S-01 to S-03 |

SITE-UPDATES rows: S-04 changed (the 1,700 is superseded); S-01, S-02 and S-03 touched by the film text only. Others neither confirmed nor changed.

## 13. Reproduce

```bash
cd publications/scripts
PYTHONDONTWRITEBYTECODE=1 python run_factory_fleet.py            # about 10 s, one core; writes results.json
PYTHONDONTWRITEBYTECODE=1 python -m pytest tests/test_factory_fleet.py tests/test_phase12_gaps.py
```
6,000 draws, seed 3; attacks 3,000. Files: `factory_fleet_model.py`, `run_factory_fleet.py`, `tests/test_factory_fleet.py`, `results.json`.

## Design (written before the model code)

**Decision it informs.** The bet on the number of copying factories (2,600), and whether Phase 2 can copy factories in 12-24 months. A-050 (1% of the Sun) uses the copy time.

**What would change the plan.** (1) Factories needed for wear alone exceed what can be built. (2) The copy time that follows from mass flow is much longer than 24 months. (3) Imports for the swarm exceed any launch rate we can defend.

**Computed.** Output per tonne of machine per year on the ground against the node; build time = factory mass x closure / own output; factories, years, imports and cost for a swarm that
sends power away (with laser sheet) and one that uses it on board (without); closure at which imports fit a launch rate; loss of quality over 9, 25 and 38 generations.

**Equal terms.** Same draws, same dates, 0.81 AU, same factory and film in both cases. Goal is the same product, usable electric power: on Earth in case A, on the collector in case B. The load of case B is not in the main figures, only in an attack.

**Hand calculation.**
- Film: 2,900 m2 a day x 365 = 1.06 million m2 a year from 2,400 t = 440 m2 per tonne. A silicon module site of 5 GW a year: 25.5 million m2 from 22,000-24,000 t of machines = 1,050-1,180 m2 per tonne. A node also mines, refines, makes power and sheds heat;
  about a third of its mass is process machinery and robots, so ground machines would give about 370 m2 per tonne of node. Same order as the claim.
- In kilograms: 0.2 kg/m2 x 440 = 0.09 kg of film per kg of factory a year. The metal output of the same documents, 10-40 t a day, is 1.5-6 kg per kg. These differ by 17-70 times.
- Copying at 1 kg per kg a year, 70% uptime, 94% closure: 0.94 / 0.7 = 1.3 years with all capacity, 1.5 at 90%, 4.5 at the 30% the consensus recommends.
- Laser sheet: 11,310 m2 at 1,070 m2 per tonne = 11 t-years, laser chips about 5, placing parts about 2; film 47. So a collector with sheet needs about 1.4 times the factory time.
- Wear at 1 TW, 0.81 AU: 740,000 / 27 years = 27,000 a year / 14.6 per factory = 1,900, x 1.4 for the sheet, / 0.8 for spares and replacing factories = about 3,200.
- Imports: 31 t x 45% = 14 t per collector, 27,000 a year = 380,000 t a year, some 5,500 launches a year. Imported factory parts, 150 t x 3,200 = 0.5 Mt once, are small beside that.

**Left out, and the direction.** Ore supply and travel between asteroids (more time), design and commissioning of the first factories (more time), learning (less), the load in case B (far more mass).

**Against the results.** Copy time, film rate and wear come out as in the hand calculation (19 months against 18, 3,080 m2 a day, 3,800 factories against 3,200). Imports are a third higher, because replaced factories and spares were left out by hand.
