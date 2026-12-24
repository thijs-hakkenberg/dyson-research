# Does the assembly node have to wait for KDP-0B? (A-036; rq-1-52, rq-0-63)

## 1. Design (2026-12-24, written before the code)

**Decision it informs.** The plan holds the node's launch until KDP-0B. The result that would change it: releasing the node on
tug and mating evidence ends Phase 1 years sooner at a price per year, and a risk of loss, that a funder could accept.

**Computed.** End of Phase 1, spend per year, Phase 1 money spent when KDP-0B is decided, money lost if 0B is cancelled, if the
whole programme stops, or if the node's design proves wrong. All options see the draws of `phase1_start_model.py`.

**Switches kept apart:** node build, node launch, tug fleet, lunar equipment. Each waits for KDP-0B, for the tug and
mating evidence, or for nothing. The earlier study's "five years" released all of them together.

**Options.** W: node build and launch wait. H: build on evidence, launch waits. E: build and launch on evidence.
F: build at once, launch on evidence. S: a node of one fifth scale on evidence, the full node after KDP-0B.

**Hand calculation (start in year 4, all development early).** Evidence and review: year 8.5. Node design ends 8.6, build takes
2.4: node in year 11. Control system is ready in 12.4, first batch 13.6. If the tug fleet still waits for KDP-0B (13.7) it is ready in
16.1; first hundred 20.9; the rest 9.5 to 10: end about year 31, no better than the plan. If the fleet is released too it
is ready in 14.0: end about year 28.5. So the node alone should save almost nothing, node and tugs together about two years.

**What would make the answer go the other way.** A high chance that KDP-0B moves the node or stops the programme; a design
that fails because it was built before its technology was ready; or a tug gate that is itself late.

**Left out, and the direction it pushes.** No launch or receiver cost for Phase 1 (all options). No income for an earlier end. No value
for what an early node teaches the swarm (against E and S). Orbit of the node is not chosen (rq-1-19), which favours E.

*Changed after the first run:* option H2 (tugs built on evidence too, both launched after KDP-0B) and T (only the tugs) were added to see
what each release is worth, and a variant without lunar supply, because lunar work turned out to hold much of the date and the money.

## 2. Short answer

Screening model, 20,000 draws, medians with P10–P90 in brackets, constant dollars, programme years.

1. **The node need not wait for KDP-0B, but that alone saves nothing.** In today's plan (design and pilot from year 8, everything
   else after KDP-0B) releasing the node moves the end of Phase 1 by 0.0 years. Robots, control system and tugs hold it.
2. **"About five years sooner" is a package, not the node.** Starting in year 4, developing robots, control and tugs before the
   gate, and flying node and tugs on evidence ends Phase 1 in year 29.5 (27–32) instead of 35.0 (32–38): 5.5 years (3.7–7.1). Of the
   mean 5.4, 3.1 come from the early development with the node still waiting, and 2.3 from releasing node and tugs.
3. **Those 2.3 years shrink to 0.9** if the evidence comes when the TRL panel expects it (year 11.4 instead of 8.5).
4. **Price against a node that waits, same start:** no extra money on average (–$0.7B), but $11.6B more is spent before KDP-0B. If all
   of Phase 1 then stops, that is lost. With a year worth $1B / 2B / 4B the order turns at a 21% / 31% / 46% chance of such a stop.
   At a real discount rate of 2% a year must be worth $4.6B, more than the power of 1,000 collectors can earn ($1.3–4.3B at an assumed $50–100 per MWh).
5. **0B going ahead in only 16% of draws makes waiting worth less, not the early node.** The gate changes the node in 6% of draws.
   Waiting then saves $2.5B (1.0–6.8), or $0.2B averaged over all draws. If 0B is cancelled the node loses about $0.5B of parts
   for asteroid metal and goes on with material from Earth, as its specification already says.
6. **Month 180 does not leave room.** It keeps 68% of the cases in which 0B would pass, and none that need a second pathfinder.
   Month 216 keeps 85%, month 240 93%.

## 3. What KDP-0B tells the node

Criteria from `phase-0-readiness.json` (site). "Node" = the node or its supply by tug fails without it.

| KDP-0B criterion | Technologies | Needed by the node? |
|---|---|---|
| Core, TRL 6 | T01 tug thrusters, T02 large arrays, T14 propellant feed | **Yes, for tugs**; the Phase 1 tug (bom-1-6) may be smaller than the 1–2.5 MW rated here |
| | T03 heat rejection | **Yes**, tug part and as a basis for the node's 2.4–4 MW radiators; the ore-plant part no |
| | T10 autonomy, T21 robotic maintenance | **Partly**: proximity operations and module exchange yes; 90 days of mining no |
| | T04, T05, T08, T15, T16, T19, T22, T24 | No: digging, sorting, containment, site power, anchoring, ore handling, metal products, dust seals |
| Disputed members, TRL 6 | T25 navigation at the cargo node, T26 deep-space command | **Yes** |
| | T11, T18 scouts and sampling | No |
| Metal route end to end | T05–T07, T17, T19, T22, T23 | No |
| Support | T12 docking and cargo transfer | **Yes**, at the size of Earth cargo; 150–300 t only for metal |
| | T20 storage; T09 power tethers | T20 useful; T09 no |
| Four gates | target, economics, licence | No: they prove that asteroid metal is available, worth buying and allowed |
| | demand | Runs the other way: it needs signed Phase 1 demand, which an early node helps to create (CI-65) |
| Integrated closure, water pilot, stop date | – | No |

So 8 of 26 technologies (T01, T02, T03, T10, T12, T21, T25, T26), plus T14, bear on the node, most in part.

**What KDP-0B does not test, and the node needs:** robotic assembly of collectors at the wanted first-pass success (95%, rq-1-22),
the node's own 1.5–2 MW supply and 2.4–4 MW heat rejection as one system (rq-1-20), and deployment of a finished collector.
The node's consensus asks for a one-fifth demonstrator first; the Phase 1 timeline has no such step.

**Functions that work on material from Earth:** all of Phase 1's: assembly from coils, film rolls and packaged electronics, docking,
storage, deployment, control. The consensus names Earth or pre-processed feedstock for Phase 1. Only a store and a feed line for
iron-nickel serve 0B.

## 4. Sourced development shares

Three ways, all in `development_shares.py`; ranges are what the model now uses.

| Item | Assumed before | Now | From |
|---|---|---|---|
| Node design, share of cost before launch | – | 0.41 (0.30–0.57) | spent by critical design review, 11 NASA projects |
| Node, share after launch | 0.30 (0.20–0.40) | 0.32 (0.17–0.44) | NASA projects 9% (4–17); space station 32%, or 44% with shuttle flights |
| Node design, share of total | 0.20 (0.15–0.30) | about 0.28 | the two above |
| Collectors, 1,000 units | 0.05 (0.03–0.08) | 0.03 (0.01–0.06) | 6 military satellite programmes, 85% learning; cost relations 0.01–0.045 |
| PV blankets, 5,000 | 0.08 (0.05–0.12) | 0.01 (0.003–0.02) | same |
| Robots, 50 | 0.40 (0.30–0.50) | 0.20 (0.10–0.36) | same |
| Tugs, 20 | 0.40 (0.30–0.50) | 0.30 (0.17–0.53) | same |
| Lunar drivers, plant, catcher | 0.15 (0.10–0.25) | 0.41 (0.30–0.57) | as the node; few units |
| Control system | 0.60 (0.50–0.75) | unchanged | **still assumed** |

- Time: NASA projects took 7.6 years (5.7–10.3) from start to launch, half of it before critical design review. The Phase 1
  timeline gives the node 5 years, about 6 with slips. That is short for the largest object of the phase.
- Starting before technology is ready: research and development cost grew 34.9% with immature against 4.8% with mature
  technology; unit cost nearly 27% against under 1% (weighted averages, GAO-06-391). A robotic assembly mission is the nearest
  single case: OSAM-1 went from $626–753M and a launch in 2020 to $2.05B and December 2026, and was then cancelled.
- RAND's 35 programmes: more than two thirds of cost growth came from decisions (quantity, requirements, schedule), not errors.

Effect on the earlier study: dates do not move. Year 8 (design and pilot) now costs $1.8B a year (1.2–2.7) in years 4–10 and has
$8.5B (4–18) at risk, instead of $2.0B and $11B. Year 4: $3.0B (2.0–4.8) and $12B (6–24), instead of $3.5B and $16B.

## 5. Results

All start in year 4 with robots, control, tugs and lunar design developed before the gate, except the first row.
"At risk" is Phase 1 money spent at KDP-0B, P10–P90; "stop" is the mean loss if all of Phase 1 stops there at a 10 / 25 / 50% chance.

| Option | Node in use | Phase 1 ends | $B/yr, years 4–10 | $B/yr, years 10–15 | At risk, $B | Stop, $B |
|---|---|---|---|---|---|---|
| Plan: year 8, all but design and pilot waits | 16.7 (15–18) | 35.0 (32–38) | 1.8 (1.2–2.7) | 4.0 (1.9–10) | 8.5 (4–18) | 1.0 / 2.5 / 5.0 |
| W node waits | 16.4 (14–18) | 32.0 (29–35) | 6.3 (3.7–13) | 3.7 (1.7–10) | 35 (17–82) | 4.5 / 11 / 23 |
| H node built on evidence, launched after KDP-0B | 14.2 (12–16) | 30.8 (28–33) | 6.8 (3.9–14) | 4.7 (2.3–11) | 43 (21–95) | 5.3 / 13 / 27 |
| H2 the same for node and tugs | 14.2 (12–16) | 30.1 (28–33) | 6.8 (3.9–14) | 4.9 (2.6–11) | 44 (22–96) | 5.5 / 14 / 27 |
| E1 node flies on evidence, tugs wait | 11.7 (11–14) | 30.8 (28–33) | 6.8 (3.9–14) | 5.0 (2.7–11) | 44 (22–97) | 5.5 / 14 / 27 |
| **E2 node and tugs fly on evidence** | 11.7 (11–14) | 29.5 (27–32) | 6.8 (3.9–14) | 5.5 (3.0–11) | 46 (23–100) | 5.7 / 14 / 28 |
| F as E2, node built before the evidence | 11.6 (11–13) | 29.5 (27–32) | 6.9 (4.0–14) | 5.5 (3.0–11) | 47 (23–102) | 5.8 / 14 / 29 |
| S one-fifth node on evidence, full node after KDP-0B | 16.4 (14–18) | 29.5 (27–32) | 6.7 (3.8–14) | 5.6 (3.0–12) | 44 (22–96) | 5.4 / 14 / 27 |

Against W on the same draws:

| Option | Mean years saved (P10–P90) | Mean extra cost, $B | $B per year saved | A year must be worth, at 2% | Stop chance at which the order turns, year worth $1B / 2B / 4B / 8B |
|---|---|---|---|---|---|
| H | 1.1 (0–2.0) | 1.0 | 1.0 | $6.5B | 1 / 12 / 28 / 48% |
| H2 | 1.7 (0–2.9) | 0.9 | 0.6 | $5.6B | 7 / 21 / 39 / 58% |
| E1 | 1.1 (0–2.2) | –0.6 | below 0 | $4.7B | 16 / 23 / 35 / 51% |
| E2 | 2.3 (0–4.1) | –0.7 | below 0 | $4.6B | 21 / 31 / 46 / 62% |
| F | 2.3 (0–4.1) | 0.0 | 0 | $5.1B | 15 / 27 / 42 / 59% |
| S | 2.2 (0–4.0) | 5.1 | 2.3 | $8.1B | 0 / 0 / 29 / 58% |

- **Waiting with the launch only (H2 against E2)** costs 0.6 years and $1.7B in stored hardware and idle teams. Most of the gain is
  in building early.
- **Building ahead of the evidence (F) saves nothing** and costs $0.7B more: the control system is not ready sooner.
- **The small node** does as well on time and proves assembly, for $5.9B more than E2. It wins on money only if the
  first full node has a fault that forces about three quarters of its build to be repeated.
- **If the design proves wrong** (15% chance assumed) the loss is $3.6B (1.4–8.5), $0.8B averaged over all draws.
- **If 0B is cancelled** the loss is about $0.5B. No source gives the chance that all of Phase 1 stops at KDP-0B.

### Start year and lunar work

Lunar design is most of the money at risk. The timeline makes the full swarm wait for the lunar drivers (through "ISRU Transition
Decision"), while the node text makes the first 1,000–2,000 collectors on Earth (CI-35). If Phase 1 needs no lunar supply:

| No lunar work before KDP-0B, first 1,000 from Earth | Phase 1 ends | Years saved against the plan | $B/yr, years 4–10 | At risk, $B | A year must be worth, at 2% |
|---|---|---|---|---|---|
| Plan | 34.8 (32–38) | – | 1.8 (1.2–2.7) | 8.5 (4–18) | – |
| E2 from year 4 | 29.1 (27–32) | 5.4 (3.5–7.5) | 4.0 (2.6–6.6) | 28 (14–54) | $5.2B |
| **E2 from year 6** | 30.5 (28–33) | 4.1 (2.0–6.1) | 2.7 (1.8–4.2) | 22 (10–44) | $5.0B |
| E2 from year 8 | 32.5 (30–35) | 2.2 (0–4.2) | 1.9 (1.3–2.7) | 14 (5–32) | $4.8B |

If the swarm does need lunar supply and that work waits for KDP-0B, E2 saves 0.0 years: then the drivers set the date.

Under a yearly cap, money sets the date. E2 from year 4 against the plan: year 59 against 63 at $5B a year, 38 against 42 at $10B,
31 against 36 at $20B (lower bounds).

## 6. Month 180

| Automatic stop at month | 156 | 180 | 192 | 216 | 240 | 264 |
|---|---|---|---|---|---|---|
| Full 0A: kept of the cases that would pass | 34% | 68% | 77% | 85% | 93% | 98% |
| Smaller 0A: the same | 8% | 48% | 65% | 81% | 88% | 95% |
| Chance that 0B goes ahead, full / smaller 0A | 8 / 2% | 16 / 10% | 18 / 14% | 20 / 17% | 21 / 19% | 23 / 20% |
| Mean extra 0A cost, full 0A | –$0.7B | 0 | $0.2B | $0.5B | $0.7B | $0.7B |

- Without a stop, KDP-0B falls in year 13.6 (11.3–19.6), P95 21.1.
- If nothing goes wrong 6% of cases pass month 180. With a second scout wave 33% do, with a second pathfinder 100%. So the plan's
  own fallback "re-fly if inside the sunset" cannot be used.
- **Stop date that fits a pathfinder that waits for its target: month 216 (year 18).** For 90% kept, month 240. An alternative
  that caps spending better: the last pathfinder must be launched by month 180. That keeps 86%.
- With today's plan a later stop delays Phase 1: 0.7 years on average at month 216. With node and tugs released and the first 1,000
  collectors supplied from Earth it is 0.1 year. Releasing the node is what makes a later stop cheap.
- Whether 0B is worth the wait is not in the model: it passes demand and economics in 30% of draws, which is assumed.

## 7. What decides it, and attacks

| Change (start in year 4, against W) | Years saved by E2 | Extra at risk, $B | Turning chance, year worth $4B |
|---|---|---|---|
| Base | 2.3 | 11.6 | 46% |
| **Evidence when the TRL panel expects it** (year 11.4) | **0.9** | 6.7 | 34% |
| **KDP-0B as early as it can be** (year 10.6) | **0.4** | 4.6 | 18% |
| Start in year 8 | 0.3 | 3.4 | 9% |
| Every early node has a fault, whole build repeated | 2.0, costs $7.6B more | 11.6 | 4% |
| 0B passes demand and economics always, gate redoes 60% of the node | 3.1, costs $1.5B more | 11.6 | 49% |
| First 100 collectors in half the time | 1.3 | 13.4 | 30% |
| Node takes half as long again | 2.2 | 6.8 | 56% |
| Smaller 0A (gate at 10.7) | 1.4 | 6.6 | 44% |
| Old assumed shares | 2.3 | 13.5 | 41% |

- **Waiting wins** if a second gate pushes the evidence close to KDP-0B, if a year is worth less than about $4–5B and money costs 2% a year,
  if a stop of all Phase 1 at KDP-0B is more likely than the turning chance, or if early nodes nearly always need rebuilding.
- **Other method:** the hand sums agree on the order. They gave 31 for the tugs waiting and 28.5 for both released; the model has 30.8
  and 29.5. The last year comes from the lunar drivers, which the hand sum left out. With one common gate and the old rework
  rule the new code gives the dates of `phase1_start_model.py` exactly (test). That is consistency, not independent proof.
- Another seed and 40,000 draws move no median by more than 0.1 year.
- **Assumed and influential:** length of the robot demonstration (2.5–5 years; a year longer moves E2 by 0.7 years), chance and size of a
  design fault, chance that the gate moves the node, rate at which idle teams are paid, value of a year.

## 8. Limits

- "Evidence" is a thruster wear test and a mating demonstration, reviewed. It has no assembly demonstration, and the panel's dates are for 1–2.5 MW
  tugs. Section 7 shows what a stricter reading does.
- GAO-06-391 is from 2006 and covers military programmes; R&D there includes the first satellites, so the shares are upper values.
  The cost relations are used far above their mass range for the node. Learning of 85% to 1,000 units is an extrapolation.
- Critical-design shares assume that development money flows evenly. JWST and LCRD are outliers in cost and share.
- Not opened: the study of Dubos, Saleh and Braun on readiness and schedule slip, the CNA study on overlap, and DoD acquisition reports
  (servers refused). RAND TR-343 gives no figures on its page.
- The node's orbit is open (rq-1-19, rq-0-59). Moving it after launch is only in the model as repeated work.
- No launch or receiver cost in Phase 1, and nothing on whether anyone would fund it.

## 9. What it changes in the plan

**Bet:** give the node its own gate, in place of KDP-0B. It asks for tug propulsion (wear test), docking and cargo transfer, navigation and
command at the node, and a demonstration of robotic assembly. Node build and tug fleet follow that gate, launch included. Robots, control,
node and tug development start about 2.5 years before it, year 6 today. No lunar design before KDP-0B, provided the first 1,000 collectors are made on Earth.
From year 6 to year 4 gains another 1.4 years for $1.3B a year more in years 4–10 and $6B more at risk.

**Reconsider when** the evidence is forecast within about two years of KDP-0B; a funder names a chance of stopping Phase 1 at KDP-0B above
about 30%; the assembly demonstration fails; the swarm turns out to need lunar material before unit 1,000; or 2% or more is charged on money and no
one values a year above about $5B.

**Stop date:** evidence for month 216, or for "last pathfinder launched by month 180". Ruling G-1.6 (the stop is automatic) stands; only the number moves.
This answers the "Also open" part of rq-0-69 with data.

**Proposed issues** (not resolved here):
1. The node consensus wants a one-fifth demonstrator before the full node; no timeline step, cost line or gate contains it, and no gate tests robotic assembly.
2. The timeline lets the full swarm of 1,000 wait for lunar drivers, while the first 1,000–2,000 collectors are to be made on Earth (extends CI-35).
3. The gate table allows a second pathfinder "if inside the sunset"; in the schedule it never is.
4. The timeline gives the node 5 years from design to launch; 11 NASA projects, nearly all far cheaper than the node, took 7.6.

## Site updates needed

Searched in `src/`, `static/content` and `film/`: KDP-0B, rq-1-52, rq-0-63, node launch, node waits, month 180, sunset, year 4/8/13.7/35, $2.0B, $3.5B, $7.8B, $11B, $16B,
10%/16% with 0B, ASSUMED_PHASE0_START, bom-1-4. Deliberation records and model specifications are left out.

| `file:line` | Says now | Should say | Kind |
|---|---|---|---|
| `src/content/research-questions/phase-1/rq-1-52-phase-1-start-overlap.md:34-39` | $2.0B and $11B (year 8), $3.5B and $16B (year 4) | $1.8B and $8.5B; $3.0B and $12B, with sourced development shares | edit |
| same `:41-43` | year 4 pays if the node may fly on tug and mating evidence (end in year 30); shares are assumed | the node alone saves 0.0 years; the package ends in 29.5 (27–32); shares now sourced except the control system | edit, new dated result |
| same `:61` | node launch only after KDP-0B, start in year 8 | own node gate; start about 2.5 years before it, year 6 today | edit (bet) |
| same `:65` | revisit triggers | triggers of section 9 | edit |
| `src/content/research-questions/phase-0/rq-0-63-integrated-0a-0b-schedule.md:33-35` | a third of runs reach month 180 | add: month 180 keeps 68% of passing cases, month 216 85%, month 240 93%; a second pathfinder never fits | edit |
| `src/content/research-questions/phase-0/rq-0-69-phase-0-sunset-rule.md`, Status section | routed to evidence questions; schedule unknown | add the table of section 6 and the launch-by rule as evidence; ruling G-1.6 unchanged | edit |
| `src/content/research-questions/phase-0/rq-0-83-sunset-preservation-licence-recovery.md:31` | what happens at month 180 is open | add a pointer to the same evidence | edit |
| `src/lib/explore/CONSENSUS-ISSUES.md:396-398` (CI-35) | node launch after KDP-0B; year 8 as good as year 4 | update with this result and proposed issue 2 | edit |
| same `:529-531` (CI-65) | early design removes the contradiction | add: an own node gate removes it for the hardware too | edit |
| same `:507-511` (CI-53) | 0B from 16% to 10% | add: with month 216 the smaller 0A gives 17% | edit |
| `src/lib/services/content.ts:786-796` | node launch, months 48–72 after design only | add the node gate and the assembly demonstrator as steps before it | edit |
| `src/lib/services/content.ts:691` | integrated schedule is open (rq-0-63) | a screening schedule exists | edit (comment) |
| `src/lib/data/phase-0-readiness.json:5938` (generated) | month 180 | no change until the number is decided; add the evidence at the source file | waits on the bet |
| `src/routes/analysis/decision-gates/+page.svelte:100` | KDP-0B must pass before the month-180 stop | add that a third of simulated schedules miss it | edit |
| `src/content/blog/research/phase-0-technology-readiness-rebaselined.md:59` | month 180 is the stop | dated note: the schedule model finds it too early for a second pathfinder | dated correction |
| `src/lib/explore/hud/GatePanel.svelte:58-59` | must pass by month 180 | no change until the number is decided | waits on the bet |
| `src/lib/explore/core/timeline.ts:12,44` | phases in sequence from 2030 | overlap once rq-1-52 is accepted; still no source for the start year (CI-15) | waits on the bet |
| `film/PHASING.md:12` | "how much is open" | Phase 1 ends 4–5.5 years sooner with its own node gate | edit |

No film scene, publication page or home page figure depends on these numbers. BOM text of bom-1-4 in `content.ts` does not state a launch condition.

## 10. Sources

- [GAO-20-405](https://www.gao.gov/assets/gao-20-405.pdf), cost and dates of 11 NASA projects (full text; project pages read).
- [GAO-06-391](https://www.gao.gov/assets/gao-06-391.pdf), growth with mature and immature technology; AEHF, GPS II, MUOS, NPOESS, SBIRS, WGS (full text; those pages read).
- [GAO/NSIAD-98-147](https://www.gao.gov/assets/nsiad-98-147.pdf), space station funding, table 1 (full text).
- [NASA OIG IG-24-002](https://oig.nasa.gov/wp-content/uploads/2023/10/ig-24-002.pdf), OSAM-1 (full text; cost history read). Cancelled: [NASA](https://www.nasa.gov/missions/update-on-status-of-nasas-osam-1-project/) (page read).
- University of Maryland, ENAE 483 [cost estimation notes](https://spacecraft.ssl.umd.edu/academics/483F24/483F24L07.costing/483F24L07.costing.pdf) (full text).
- RAND [MG-670](https://www.rand.org/pubs/monographs/MG670.html) (summary page only).
- Value of the power of 1,000 collectors, slips, gate chances: `publications/data/phase1-start-schedule/SUMMARY.md`.

## 11. Reproduce

`python publications/scripts/run_node_evidence.py` (17 s on one core) writes `results.json`; a second run gives the same file.
`pytest publications/scripts/tests/test_node_evidence.py`: 12 tests; with `test_phase1_start.py` 21 pass.
