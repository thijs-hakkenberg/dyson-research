# Which test on Earth measures the copy time? (A-078; rq-2-34, rq-0-45)

> **27 December 2026 (A-081):** "53%" is for a perfect refinery test. With the errors of a real one, about 25%, some 30% of the uncertainty goes and the range falls from 1.80 to 1.63. A unit of 1 t for a year would cost some $140 million.

**Answer.** **Not the machine shop.** Our study of the fleet (26 December) said that a small machine shop running for a year without people "measures the number that decides the copy time". It does not: even a perfect test explains 4% of our uncertainty, because machining and robots are only a tenth of a factory.
**The refinery is the test to do.** It explains 53%, and tells a fast factory from a slow one in 92% of cases.

Screening study, one author, no outside reader. It weighs our own uncertainty, so it inherits every gap in our list of machines.

| Tested on Earth for a year | Part of the uncertainty explained by a perfect test | Range of the doubling time left (1.80 before) | Fast (1.5 years or less) and slow (3 or more) told apart |
|---|---|---|---|
| **Machine shop: machining, robots** | **4%** | 1.79 | **64%** (guessing: 50%) |
| Shop with foundry, mill and motors | 10% | 1.76 | 70% |
| **Refinery** | **53%** | 1.62 | **92%** |
| Halls, frames, tanks | 22% | 1.71 | 84% |
| **Refinery and halls** | **76%** | 1.52 | **96%** |
| All lines | 86% | 1.46 | 97% |
| Refinery and halls, start-up time measured too | | 1.46 | 98% |

The range is P90 over P10: before any test 1.3 to 2.4 years.

**Against the rule set beforehand** (under 90% sorted right: another test is needed): **the machine shop fails, the refinery passes.**

**What follows**
- **Halls need no test but a design.** How much building, tank and frame a tonne of machinery needs can be drawn and weighed.
- **The machine shop answers another question:** whether machines keep going for a year without people. If they do not, there is no factory at all. That is worth a test of its own.
- **A year is long enough.** The luck of stops and repairs adds 3% error in a year and 6% in three months. The error of scale, 10-40%, is what counts.

| What could make this wrong | |
|---|---|
| Error of a small line on Earth against a full one on the Moon | assumed. At 40% refinery and halls together drop to 87%; errors in common to all lines give 91% |
| Lines missing from our list | no test of listed lines finds them |
| Slow factories | 1% of our draws, so "slow" rests on some 200 of them |
| Cost of the refinery test | not worked out |

By hand: the shop fails, the refinery does better. Run: the same. The design below dates our claim to A-043; it comes from the fleet study of 26 December.

## Design (27 December 2026, before the first run)

**Decision it informs.** We have said since A-043 that a small machine shop on Earth, a year without people, "measures the number that decides the copy time". Nobody checked that.

**Method.** The copy time follows from the weight of machinery per line and tonne of output (A-066, A-070). A test measures one or more lines with an error; the rest stays as unsure as it is. For each choice of lines: draw a true factory, simulate the test, update the draws by how well they fit, and look at what is left of the doubling time's range. Error of a tested line: chance stops over a year (simulated), and an error of scale and of gravity, assumed 10-20-40%.

**Quantities.** Width of the range of the doubling time before and after; how often the test sorts a factory that doubles in 1.5 years or less from one of 3 years or more correctly; cost, assumed.

**Criterion, set in the roadmap.** A year of testing cannot tell a doubling in 1.5 years from one in 3: another test is needed. Judged as fewer than 90% sorted correctly.

**By hand.** Machining and robots are 8% of a factory's mass. A perfect test of them leaves the range nearly as it was. Refinery (34%) and halls (36%) decide. So I expect the shop to fail, and a refinery test to do better.

## Files

`publications/scripts/first_step_model.py`, `run_thirteenth_batch.py test`, `tests/test_thirteenth_batch.py`; `results.json`.
