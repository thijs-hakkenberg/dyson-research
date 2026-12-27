# How much robot replaces the people in a factory? (A-055; rq-2-38, rq-2-34)

**Answer.** For jobs that robots do today, about **0.85 dollars of robot per dollar of yearly pay (0.57-1.28)**. We had assumed 0.5-3. With this the Earth yardstick is a doubling in **1.8 years (1.6-2.2)** instead of 2.0 (1.7-2.5).
It says nothing about the jobs no robot does yet, and those are most jobs.

Screening study, one author, no outside reader.

| Input | Low / middle / high | Source |
|---|---|---|
| Price of a robot | $44,000 / 66,000 / 88,000 | Acemoglu and Restrepo 2020, text opened |
| Installed system over bare robot | 2.5 / 3.5 / 5 | 3 to 4 in a 2016 study for NIST; 2.5 to 6 in trade sources; seen in a search result |
| Jobs lost per robot | 2 / 3.3 / 6 | 3.3 for the US as a whole and about 6 near the plant (same paper); 2 in a review, seen in a search result |
| Pay with extras, a year | $60,000 / 80,000 / 95,000 | assumed |

- **Against the rule set beforehand:** never above 5, below 0.5 in 5% of draws. Robots stay one of the things that decide, and do not break the plan's pace.
- **The earlier work assumes 0.15** (a $30,000 humanoid that does the work of four people, plus its computer). Real installed systems cost about six times that per job. With 0.15 our yardstick is 1.4 years.
- **Jobs lost is not work done.** The 3.3 is a net figure for a whole economy, with new jobs elsewhere counted against it. The ratio for the plant itself may be more favourable.
- **Not found:** the share of factory work no robot does.

## Design (26 December 2026, before the sum)

**Quantity.** Dollars of installed robot system standing, per dollar of yearly pay of the people it replaces. We assumed 0.5 / 1 / 3. The earlier work assumes 0.10 for the body and 0.05 for the computer, from a humanoid of $30,000 that does the work of four people.

**Sources.** Price of an installed cell (not the bare arm); jobs lost per robot in US local labour markets; pay in manufacturing. No forecast prices.

**What counts as what.** Above 5: a doubling takes more than 4 years and the plan's pace falls. Below 0.5: robots stop being what decides. These figures hold only for jobs robots do today; the share of jobs with no robot at all stays unknown and is said so.

**Hand calculation.** $150,000 a system, 3 jobs, $85,000 a year with extras: 0.6.

| Dollars of robot per dollar of pay | 0 | 0.15 | 0.5 | 0.75 | 1 | 1.5 | 3 | 5 |
|---|---|---|---|---|---|---|---|---|
| Doubling, years | 1.3 | 1.4 | 1.6 | 1.7 | 1.8 | 2.1 | 3.0 | 4.3 |

## Files

`publications/scripts/machine_list_model.py` (`robot_dollars`), `run_sixth_batch.py`, `tests/test_sixth_batch.py`; `results.json`.
