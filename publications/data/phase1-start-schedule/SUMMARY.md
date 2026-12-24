# When can Phase 1 start, and what does each start date cost per year? (A-012; rq-1-52, rq-0-63)

## 1. Design (2026-12-24, written before the code)

**Decision it informs.** The plan proposes to start Phase 1 design and an Earth-made pilot in year 4, with node launch
after KDP-0B. The result that would change it: year 4 costs clearly more per year, or puts clearly more money at risk,
than the years it saves are worth.

**Computed.** For each option and random draw: start and end of each activity, spend per year, end of Phase 1, total cost
(constant dollars and present value), Phase 1 money already spent when KDP-0B is decided, and expected rework.

**Options, on the same draws.**

| Code | Phase 1 starts | What may run before KDP-0B |
|---|---|---|
| A | after all of Phase 0 | nothing |
| C | at the KDP-0B decision | nothing |
| B1 | year 4, as proposed in rq-1-52 | collector design, blanket development, Earth-made pilot, node design |
| B2 | year 4 | B1 plus robots, control system, tugs, lunar equipment design |

Each once with the full 0A and once with a smaller 0A (d): the pathfinder and the 0B-only part of ground R&D wait for the
desk studies, and are cancelled if those say no. The start year is also swept, which gives the curve.
In every option the node's flight build starts only after KDP-0B.

**Hand calculation.** KDP-0B: ground R&D 3.7 yr, pathfinder build 4.7, window 0.5, cruise 1.9, surface work 0.75, review
0.5: year 12. If 0B goes ahead Phase 0 ends about year 17. Phase 1 takes about 25 years, so A ends in year 37 to 42 and C
about 36. B1 has the collector design and pilot done at the gate and saves 3 to 4 years over C; B2 saves about 6.
B1's early work is about $10B before cost growth, $14B with it, over 5 to 6 years: about $2.5B a year on top of about $1.2B
a year for 0A.

**What would make the answer go the other way.** Early work costs little against 0A, or the years saved are many.

**Left out, and the direction it pushes.** No resource limits between activities (flatters early starts). No price for relay
pilot, receiver sites or Phase 1 launch, which have no line in the Phase 1 BOM (all options equally low). No loss of a
team or suppliers during a wait (flatters late starts). 0B product does not lower Phase 1 cost; rq-0-61 has it at
several times Earth supply.

*Added after the first run:* options at year 8 (M1, M2) and at the target gate (D1, D2), because the curve bends there. The
hand figure for KDP-0B missed that the pathfinder cannot leave before the scouts have found its target.

## 2. Short answer

Screening model, 20,000 draws, P10–P90 in brackets. Money is constant dollars. Years are programme years; year 0 has no date.

1. **Year 4 is earlier than useful, as long as the node waits for KDP-0B.** That gate falls in year 13.7 (11.3–15.0). Starting
   the design and pilot in year 4 or in year 8 ends Phase 1 at the same time: year 35 (32–38). Year 4 only spends sooner.
2. **The published gain does not hold.** Year 29 as the end of Phase 1 ignored the plan's own rule that the node waits.
   With the rule, year 4 saves 3.0 years (2.0–4.2) against a start at KDP-0B and 3.3 (2.0–8.2) against the sequential plan, not 9.
3. **Price of year 4:** in years 4 to 10 the programme costs $3.5B a year (2.3–5.5) instead of $1.3B (0.8–2.1), and $16B
   (8–30) of Phase 1 money is spent before KDP-0B. At year 8 it is $2.0B a year (1.4–3.0) and $11B (5–22).
4. **What holds the date is a gate Phase 1 hardly needs.** If the node waited only for tug propulsion and robotic mating at
   TRL 6, year 4 would end Phase 1 in year 30 (28–33). Then the early start does pay. The two choices belong together.
5. **A smaller 0A saves $7.8B on average** and brings the end of Phase 1 forward by a mean of about two years at a year-4 start.
   It cuts the chance that 0B goes ahead from 16% to 10%, nearly all through the month-180 sunset.

## 3. Results

Medians, P10–P90 in brackets. "At risk" is Phase 1 money spent when KDP-0B is decided.

| Option (full 0A) | Phase 1 starts | Phase 1 ends | $B/yr, years 4–10 | $B/yr, years 10–15 | Highest year before the gate, $B | At risk, $B | Mean total, $B |
|---|---|---|---|---|---|---|---|
| A sequential | 14.7 (11–18) | 38.7 (35–43) | 1.3 (0.8–2.1) | 1.3 (0.6–4.4) | 2.0 (1.2–4.1) | 0 | 310.9 |
| C at KDP-0B | 13.7 (11–15) | 37.9 (35–41) | 1.3 (0.8–2.1) | 1.4 (0.6–5.2) | 2.1 (1.2–4.7) | 0 | 310.8 |
| D1 target gate, design and pilot | 9.0 (7–11) | 35.3 (32–38) | 1.7 (1.0–2.8) | 3.7 (1.8–8.5) | 3.9 (2.1–8.8) | 9 (1–19) | 311.1 |
| M1 year 8, design and pilot | 8 | 35.0 (32–38) | 2.0 (1.4–3.0) | 4.1 (2.1–9.3) | 4.3 (2.5–9.4) | 11 (5–22) | 311.3 |
| B1 year 4, design and pilot | 4 | 35.0 (32–38) | 3.5 (2.3–5.5) | 2.7 (1.2–7.6) | 4.8 (3.0–9.0) | 16 (8–30) | 312.9 |
| M2 year 8, all development | 8 | 33.1 (31–36) | 2.5 (1.7–4.0) | 6.1 (3.2–12.8) | 6.2 (3.4–12.9) | 21 (9–45) | 311.1 |
| B2 year 4, all development | 4 | 32.3 (29–35) | 5.4 (3.3–9.5) | 4.0 (1.7–11.3) | 6.8 (4.0–13.6) | 30 (16–59) | 312.6 |

| Same, smaller 0A | Phase 1 starts | Phase 1 ends | $B/yr, years 4–10 | At risk, $B | Mean total, $B |
|---|---|---|---|---|---|
| A sequential | 11.5 (8–17) | 36.7 (32–42) | 1.1 (0.5–2.1) | 0 | 303.5 |
| C at KDP-0B | 10.7 (8–15) | 35.8 (31–41) | 1.3 (0.7–2.4) | 0 | 303.3 |
| M1 year 8 | 8 | 33.9 (31–37) | 1.8 (1.1–2.9) | 5 (0–19) | 303.7 |
| B1 year 4 | 4 | 32.8 (28–37) | 3.6 (2.2–6.2) | 12 (6–26) | 304.7 |
| B2 year 4, all development | 4 | 31.0 (28–35) | 5.3 (3.1–9.8) | 23 (10–51) | 304.5 |

- **The highest year of all is not in the overlap.** It is collector production, around year 26 to 31: about $17B in most
  options, $19B in B1 and M1. The start date hardly moves it. For scale: NASA's 2026 appropriation is $24.4B, science $7.25B.
- **Totals differ by $2B on average**, from teams that wait and work done twice. An early start changes when money is spent.

### The curve (design and pilot early; mean years saved against C; `trade.png`)

| Start year | 0 | 4 | 6 | 8 | 10 | 12 | 14 |
|---|---|---|---|---|---|---|---|
| Years saved, full 0A | 3.0 | 3.0 | 3.0 | 2.9 | 2.5 | 1.3 | −0.6 |
| At risk, median $B | 18 | 16 | 14 | 11 | 7 | 3 | 0 |
| Mean waste: held teams and rework, $B | 4.8 | 2.4 | 1.5 | 0.9 | 0.4 | 0.2 | 0 |
| Years saved, smaller 0A | 3.0 | 3.0 | 2.6 | 1.8 | 0.6 | −0.8 | −2.7 |
| Years saved, node waits for tug and mating evidence | 7.8 | 7.7 | 7.0 | 5.4 | 3.4 | 1.4 | −0.6 |

Rule that follows: start about 5 to 6 years before the date expected for the gate that releases the node. With the smaller 0A
a rule does better than a date: year 4 if the desk studies stop 0B, else year 8. It ends when a year-4 start does (year 32.9)
for $2.6B instead of $3.6B a year in years 4 to 10.

### Money lost if a gate fails

A failed KDP-0B does not end Phase 1: the plan falls back to Earth supply. The loss is rework, $0.7B on average for B1.
The money at risk is lost only if the whole programme stops there. Mean loss at a 10 / 25 / 50% chance of that:

| | 10% | 25% | 50% |
|---|---|---|---|
| M1 year 8 | $1.3B | $3.2B | $6.3B |
| B1 year 4 | $1.8B | $4.4B | $8.9B |
| B2 year 4, all development | $3.5B | $8.7B | $17.4B |

The larger sunk sum is in 0A itself. 0B goes ahead in 16% of draws; in the rest 0A has cost $14B (9–23). With the smaller
0A that is $7B (3–18). In the 51% of draws where the desk studies stop it, the saving is $9.3B (5–16).

### What a year must be worth

A start against C pays if finishing one year sooner is worth at least this much per year:

| Real discount rate | 0% | 2% | 7% |
|---|---|---|---|
| M1 year 8 | $0.2B | $6.4B | $37B |
| B1 year 4 | $0.7B | $8.0B | $49B |
| B2 year 4, all development | $0.3B | $8.1B | $51B |

Discounting decides this. Without it a saved year is nearly free. At 2%, bringing $200B of production forward costs far more
than the overlap. The power of 1,000 collectors, if all of it could reach the grid, would be 2.9–4.9 GW, or $1.3–4.3B a year at
an assumed $50–100 per MWh. So at 2% or more the power of Phase 1 alone does not pay for haste. An earlier Phase 2
might; its value is not established (rq-2-37). Between year 4 and year 8 the
rate does not matter: year 4 costs $1.6B more and saves 0.1 year on average, so a year would have to be worth about $20B.

### If money is limited

Median end of Phase 1 when no year may cost more than the cap (lower bound, work assumed divisible):

| Cap per year | $2B | $5B | $10B | $15B | $20B |
|---|---|---|---|---|---|
| C at KDP-0B | 141 | 65 | 44 | 40 | 39 |
| M1 year 8 | 138 | 62 | 42 | 37 | 36 |
| B1 year 4 | 138 | 62 | 42 | 37 | 36 |

Below about $10B a year, money sets the end date and the start date moves it by about three years.

## 4. What drives the date

Mean shift of the end of Phase 1 when one activity takes a year longer:

| Activity | A | C | B1 | B2 |
|---|---|---|---|---|
| Collectors 101–1,000 | 1.0 | 1.0 | 1.0 | 1.0 |
| First 100 collectors | 1.0 | 1.0 | 0.8 | 1.0 |
| Collector design; control system | 0.8 | 0.8 | 0; 0.4 | 0.0 |
| Pathfinder window, cruise, surface work (each) | 0.3 | 0.5 | 0.5 | 0.5 |
| Scout design, build, flight (each) | 0.3 | 0.5 | 0.5 | 0.4 |
| Tugs; lunar drivers | 0.2; 0 | 0.2; 0 | 0.5; 0.4 | 0.1; 0 |
| Node build | 0.2 | 0.2 | 0.0 | 0.9 |
| Thruster wear test | 0 | 0 | 0 | 0.0 |

- Critical path to KDP-0B: scouts, target gate, pathfinder flight, review; in the other draws ground R&D and pathfinder build.
- In B1 the design and the pilot are never critical. That is why starting them earlier buys nothing.
- **KDP-0B is late.** The D-02 window is months 72–180. In 32% of draws the gate reaches the automatic stop at month 180;
  without schedule slips, 21%. A pathfinder that waits for its target leaves little margin.
- **The sequential plan contradicts the demand gate.** That gate needs signed, financially backed Phase 1 demand at KDP-0B
  (rulings G-1.1, G-1.2). If Phase 1 starts after Phase 0, nobody can sign. The model does not count this, so A looks better than it is.

## 5. Attempts to break it

| Change | KDP-0B | B1 years saved against C | M1 years saved against C |
|---|---|---|---|
| Base | 13.7 | 3.0 | 3.0 |
| No schedule slips | 12.2 | 2.7 | 2.5 |
| No slips, every first try succeeds, short pathfinder path | 9.6 | **2.7** | **1.6** |
| Whole node redesign at 60%, always | 13.7 | 2.9 | 2.8 |
| 0B always passes demand and economics | 13.7 | 3.0 | 3.0 |
| Development shares low / high | 13.7 | 3.0, at risk $10B / $23B | 3.0, at risk $7B / $16B |

- **It breaks if KDP-0B comes by about year 10.** Then year 8 is late and year 6 is right (it saves as much as year 4 for less).
- **It breaks if the node no longer waits for KDP-0B.** Then year 4 saves 2.3 years more than year 8. The price: $38B (19–79) of
  Phase 1 money, node included, is spent before KDP-0B, where D-04 may still move the node.
- **Smaller 0A:** it saves $4.8B if the desk studies catch only 30% of the "no" cases, and $8.0B if 0B is always worth it, but
  then the chance of 0B falls from 53% to 33% and Phase 1 ends 0.4 years later.
- Another seed and twice the draws move no median by more than 0.1 year, or by more than about $0.3B.

## 6. Limits

- **The shares of Phase 1 cost that are development are assumed**, and no source was found. They set the yearly figure and the money at
  risk (medians $10–23B for B1). They do not touch the dates.
- Gate failure chances, desk-study accuracy, route change and rework are assumed. The Phase 1 plan is a list of nominal
  months in `content.ts`; several links between activities are ours. The model follows that list, not an engineering schedule.
- Slips are taken from NASA missions measured from their first budget submission. First-of-kind work may slip more.
- Phase 1 has no cost for launch, relay pilot or receiver sites, so its yearly spend is low. Collector cost is $100M a unit
  in the BOM against $0.15–4.9M in the consensus text (CI-10). At the text's prices, with the same development money, the mean
  total falls to $171–173B, the median peak to $9–12B, and the value a year must have at 2% to $3.1B (M1) and $4.7B (B1). Dates do not move.
- Money spreads evenly over an activity. Real spending peaks in the middle, so true yearly peaks are higher.
- Nothing here is validated. It is one model, checked against hand sums and conservation of money.

## 7. What would overturn it

KDP-0B by year 10; a rule that releases the node on tug and mating evidence; development shares outside the ranges; a stated
value for an earlier Phase 2; or a funding limit below about $4B a year before the gate, which neither year 4 nor year 8 fits.

## 8. Sources

- Schedule growth, 40 NASA missions, median 16.1%, mean 21.5%, largest 84.2%; cost growth mean 26.9%:
  [Bitten, Emmons, Freaner](https://newfrontiers.larc.nasa.gov/NF3/PDF_FILES/SSCAG_Conference.pdf) (read).
- Cumulative overruns of NASA's major projects, $4.7B and 14 years: [GAO-26-108556](https://files.gao.gov/reports/GAO-26-108556/index.html) (read; context only).
- Small satellites 2000–2016, 24.2% total mission failures: [NASA/TM-2018-220034](https://ntrs.nasa.gov/citations/20190002705) (read).
- Mars, 44 attempts, 26 with setbacks: [arXiv 1903.02461](https://arxiv.org/abs/1903.02461) (abstract read).
- Real discount rates: 2.0% for 30 years, [OMB A-94 Appendix C, 2026](https://www.whitehouse.gov/wp-content/uploads/2026/03/CircularA-94Appendix-C.pdf);
  7% base case, [OMB A-94](https://www.whitehouse.gov/wp-content/uploads/2025/12/a094.pdf) (both read).
- NASA 2026 appropriation: [space.com](https://www.space.com/space-exploration/in-rejection-of-trumps-deep-cuts-congress-passes-usd24-4-billion-budget-for-nasa),
  [The Planetary Society](https://www.planetary.org/articles/advocacy-success-fy2026-nasa-budget) (search summary only).
- Overlap as such: search summaries say a [CNA study](https://www.cna.org/CNA_files/PDF/D0020008.A4.pdf) finds that it does not predict cost
  growth by itself, and a 1988 CBO study a weak link. Neither was read. No general overlap penalty is applied.
- Project files: `decision-gates.ts` and its data, `content.ts`, `provisional-bom.ts`, consensus texts of bom-0-10, 0-11, 0-12, 1-1 and 1-4,
  `phase-0/decisions.md`, `gate-rulings.yaml`, rq-0-61, rq-0-84. Each input's source is in `results.json`.

## 9. Reproduce

`python publications/scripts/run_phase1_start.py` (70 to 90 s) writes `results.json` and `trade.png`.
`pytest publications/scripts/tests/test_phase1_start.py`: 9 tests.

## 10. Proposed text for the question pages

**rq-1-52, "Result (2026-12-24)".**
> We put the gates, 0B and Phase 1 in one schedule with costs. KDP-0B falls in year 13.7 (11.3–15.0). Because the node waits for
> that gate, design and pilot work that starts in year 4 is finished long before it can be used. Starting in year 8 ends Phase 1
> just as early, in year 35 (32–38), and costs $2.0B instead of $3.5B a year in years 4 to 10. The earlier figure, an end in
> year 29, left out the wait for the node.
>
> Proposed bet: start design and pilot about five to six years before the expected gate, year 8 today. Go back to year 4 if the
> node is allowed to fly on tug and mating evidence alone, or if the desk studies stop 0B. Revisit when the forecast for
> KDP-0B moves by more than a year. The shares of cost that go to development are assumed. This is a screening model.

**rq-0-63, "Result (2026-12-24)".**
> KDP-0B falls in year 13.7 (11.3–15.0), later than the middle of the D-02 window. In about a third of the runs it reaches the
> automatic stop at month 180. The path is scouts, target gate, pathfinder flight. Tug propulsion and robotic mating are ready
> around year 8 (7–10). A year of delay in the scouts or the pathfinder flight moves the end of Phase 1 by about half a year on average.
>
> A smaller 0A, in which the pathfinder and the 0B-only research wait for the desk studies, saves $7.8B on average. It makes
> 0B less likely, 10% instead of 16% of runs, because less time is left before month 180.

## Review (2026-12-24, by the session that ordered the study, not by its author)

- Rerun gives an identical `results.json`; 9 tests pass.
- **The model is stricter than the plan.** It holds the node's *build* until KDP-0B; rq-1-52 holds only the *launch*. Retested with
  8,000 draws, median end of Phase 1 when only the launch waits:

| | Year 4, design and pilot | Year 8, design and pilot | Year 4, all development | Year 8, all development |
|---|---|---|---|---|
| Build waits (model) | 35.0 | 35.0 | 32.3 | 33.0 |
| Launch waits (plan) | 35.0 | 35.0 | 30.8 | 32.5 |

- So "year 8 is as good as year 4" holds for the proposed option, design and pilot. It does not hold if all development starts
  early and the node is built before the gate: year 4 then ends 1.7 years sooner, with the node's build money at risk as well.
  Those extra costs are not computed.
- Not checked: the source documents and the ranges marked assumed.
