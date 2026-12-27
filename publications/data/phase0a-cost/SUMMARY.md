# Length and cost of Phase 0A on one basis (A-009; rq-0-84, rq-0-87)

**Answer.** **About $16 billion as the middle, $21 billion for 80% confidence, over some 14 years.** Assumption A4 ("$3.5-16 billion, can be funded") holds in about half of the draws.
That is $1.2 billion a year (0.7-1.9), so the length matters less than it seems for a funder who pays by the year.

Screening study, one author, no outside reader.

| Case | Years | P50, $ billion | P80 | At most 16 | A year |
|---|---|---|---|---|---|
| **Length from the schedule, usual cost growth** | 13.6 (11.3-15) | **15.6** (9.7-25) | **21.4** | **53%** | 1.2 |
| Higher cost growth | 13.6 | 17.8 | 25.4 | 40% | 1.3 |
| No line for management | 13.6 | 14.0 | 19.2 | 64% | 1.1 |
| No cost growth | 13.6 | 12.1 | 14.2 | 93% | 0.9 |
| 5 years, as the yearly lines were priced | 5 | 12.1 | 16.7 | 77% | 2.4 |
| 9 years | 9 | 13.7 | 18.9 | 66% | 1.5 |

**Against the rule set beforehand** (P80 above $16 billion): **met.** Even 0A in five years would be over it, so shortening does not save A4.

**Proposed wording for A4**, for the owner to accept or not: *"0A costs about $16 billion, $21 billion with 80% confidence, over about 14 years, some $1.2 billion a year, and that can be funded."* The falsifier stays: no funding path.

**Calendar.** Nothing in the plan gives a start. The explorer assumes 2030. The gate KDP-0B then falls about 2044 (2041-2045). Milestones in the parts list that lean on a start in 2026-27 are out of date.

| What could make this wrong | |
|---|---|
| Management at 10-15% of development | assumed; no line has it (rq-0-87) |
| 30% of development is staff paid by the year | assumed on 25 October |
| Cost growth of 1.3 (P90 2.0) | from NASA science missions; a first of its kind may grow more |

By hand: 16 and 22. Run: 15.6 and 21.4.

## Design (28 December 2026, before the first run)

Seen before writing this: the runs of 25 October (P80 of 0A $10-20 billion by case) and the date of the gate KDP-0B from A-012, year 13.7 (11.3-15.0).

**Decision it informs.** Assumption A4: Phase 0A costs $3.5-16 billion and can be funded. CI-27: lines paid by the year were priced on 5 years.

**Method.** Same lines and cost growth. Length of 0A from the schedule model instead of an even draw of 6-15 years. Lines paid by the year grow with it (priced on 5 years; staff in development, 30%, on 7). Management, systems engineering and assurance, which no line has, at 10-15% of development, assumed.

**Quantity.** P50 and P80 of 0A, chance of at most $16 billion, money per year, and the longest 0A that keeps P80 at 16.

**Criterion.** P80 above $16 billion: A4 is stated wrongly and we propose a new figure. The decision record itself is the owner's.

**By hand.** $11.5 billion with growth; staff and yearly lines on 13.7 years add some 3; management 12% adds 1.5: 16, and P80 some 22.

## Files

`publications/scripts/lunar_package_model.py`, `run_seventeenth_batch.py cost`, `tests/test_seventeenth_batch.py`; `results.json`.
