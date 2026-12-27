# Growth when small machines weigh more and large ones less (A-086; rq-2-34, rq-2-38)

**Answer.** **Small starts are half as slow again as we said, but they do grow.** 500 t needs 6.5 years to become a full factory instead of 4.4, 700 t needs 4.9 instead of 3.5. Only 0.5% of the 500 t starts fail, not 9%.
**Large sites gain almost nothing:** a site of 64 factories is reached 7% sooner. The number of factories stays.

Screening study, one author, no outside reader. The weights of the smallest machines and the limits on size are assumed.

| Start | Grows | Years, without the rule for size | **Years, with it** | t from Earth |
|---|---|---|---|---|
| 300 t | 74% | 7.1 | 11.1 | 680 |
| 400 t | 95% | 5.3 | 7.8 (5.4-15) | 750 |
| **500 t** | 99.5% | 4.4 | **6.5** (4.6-10.3) | 830 |
| 600 t | 100% | 3.9 | 5.6 (4.1-8.2) | 900 |
| **700 t** | 100% | 3.5 | **4.9** (3.6-6.9) | 980 |
| 1,000 t | 100% | 2.6 | 3.5 | 1,230 |

A small start ends up heavier: some 3,000 t for the output of a factory of 2,400 t, because its first machines are small.

| Site from 2,400 t to | Without the rule | With it | Gains up to 64 times the size |
|---|---|---|---|
| 8 factories | 5.5 years | 5.4 | 5.4 |
| 64 factories | 10.5 | **9.8** | 9.3 |

**Against the rules set beforehand.** 500 t fails in over a tenth: **not met** (0.5%). Large sites over a third faster: **not met** (7%, at most 12%).

**Why so little at the top:** the refinery, robots and power hardly gain from size, and start-up time does not shrink.

| What could make this wrong | |
|---|---|
| Gain of the refinery from size (0.75-1.0) | one design study shows almost none; aluminium pots on Earth suggest more |
| A new machine makes 25-100% of a line's output | assumed |
| Start-up time by line (A-070) | not in; larger plants may need longer |

By hand: 5.5 years and a few per cent failing for 500 t; 10-20% lighter for large sites. Run: 6.5, 0.5%, 12%.
**Second method:** with the rule switched off the model gives A-069 within 2%, and the steady growth rate within 3%.

## Design (28 December 2026, before the first run)

Seen before writing this: A-069 (small start), A-083 (a crude correction: 500 t needs 5.9 years, 9% never grow), A-084 (exponents 0.67-1.34).

**Decision it informs.** Size of the first factory (500 to 700 t proposed) and the number of factories: at most 320 of 2,400 t at some five sites.

**Method.** The small-start model with weight per line going as output to a power. Refining 0.75-1.0 (our source shows almost no gain from size), casting, rolling, machining and motors 0.65-0.90, robots and power 1 (many small units). Halls follow the weight of the machines. The list holds at the output of one factory of 2,400 t.
A new machine is a quarter to all of the line's output at that moment, and gains from size stop at 1 to 10 times the machine of the list (assumed). Then the same for a site that grows from 2,400 t to 8 and to 64 factories.

**Quantity.** Share of draws that grow, years to a full factory, years to 8 and 64 factories a site; each beside the model without the rule.

**Criteria, set in the roadmap.** 500 t fails to grow in over a tenth of draws: the start becomes 700 t. Large sites copy over a third faster: fewer and larger sites.

**By hand.** 500 t of machines 4 times smaller at 0.8 weigh 1.3 times as much: like 380 t, some 5.5 years, a few per cent fail. Large: a gain of at most 3-10 times in size at 0.8 on half the weight: 10-20% lighter. So I expect the first to be close and the second not met.

## Files

`publications/scripts/size_growth_model.py`, `run_sixteenth_batch.py`, `tests/test_sixteenth_batch.py`; `results.json`.
