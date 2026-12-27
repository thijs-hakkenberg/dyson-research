# Is a small factory cheaper to develop than a large one? (A-083; rq-2-34, rq-0-45)

> **28 December 2026 (A-086, A-087):** the years with heavier small machines are 6.5 and 4.9 instead of 5.9 and 4.3, and 0.5% of the 500 t starts fail instead of 9%. With the chance that copying fails, a year must be worth $7-9 billion before a full factory wins.

**Answer.** **Yes, but our earlier comparison was unfair, and the saving is smaller.** On equal terms a start of 500 t costs 0.50 to 0.66 of a full factory, not 0.44.
A year of delay then only has to be worth some **$5 billion**, not 7, before the full factory wins. The small start stays our proposal, for its lower risk, and **about 700 t looks safer than 500 t.**

Screening study, one author, no outside reader.

**What was unfair.** A-077 let the small factory grow by copying its small machines, yet charged the full factory for developing large ones. Both ways are now open to both:

| Start against 2,400 t | Small, $ billion | Full, $ billion | Ratio | Years | A year must be worth, $ billion |
|---|---|---|---|---|---|
| 500 t as in A-077 | 25 | 58 | 0.44 | 4.4 | 7 |
| the same, published exponent | 27 | 63 | 0.43 | 4.4 | 8 |
| **500 t, both end with large machines** | 41 | 63 | **0.66** (0.59-0.72) | 4.4 | 4.8 (3.0-7.4) |
| **500 t, both built of small machines** | 27 | 46 | **0.58** (0.52-0.64) | 4.4 | 4.4 (2.6-7.0) |
| the same, small machines heavier (A-084) | 30 | 58 | **0.50** (0.44-0.57) | **5.9**; 9% never grow | 5.0 (2.8-8.5) |
| **700 t, the same** | 34 | 58 | 0.57 (0.51-0.63) | **4.3**; all grow | 5.7 (3.4-9.2) |
| 1,000 t, the same | 39 | 58 | 0.67 | 3.1 | 6.3 |

**Exponent.** Development cost goes with mass to the power 0.55 for stages, crewed and uncrewed spacecraft and engines, 0.5 for instruments. We had assumed 0.3-0.7 with 0.5 in the middle, so that guess was sound.

**Against the rule set beforehand** (middle ratio above 0.5 in the way cheapest for the full factory: weigh again): **met**, 0.58; with heavier small machines it sits on the line.

**Weighed again**
- **For the small start:** $22 billion (17-27) is spent before anything works, against 46 to 63. That is what is lost if copying fails. An earlier study found that a year of 1,000 collectors earns $1.3-4.3 billion at most (`node-launch-evidence`), still below $5 billion, but no longer far below.
- **For 700 t over 500 t:** small machines weigh more for what they make, so 500 t of them work like 340 t of ordinary ones. 700 t costs $4 billion more, saves 1.6 years and does not fail to grow.

| What could make this wrong | |
|---|---|
| Factory as a spacecraft | the exponent is from space hardware; no factory in space has a cost |
| Heavier small machines | one rule for the whole start; the smallest machines already in A-069 may count part of it twice |
| Value of a year | not studied by itself; it now decides |

By hand: 0.53. Run: 0.58; the exponent of 0.55 and discounting were not in the hand sum.

**Source.** [University of Maryland, ENAE 483, cost estimation](https://spacecraft.ssl.umd.edu/academics/483F24/483F24L07.costing/483F24L07.costing.pdf), opened, page 13.

## Design (27 December 2026, before the first run)

Seen before writing this: A-077 and A-082, and one search on cost models of spacecraft that named no exponent.

**Decision it informs.** We propose a first factory of 500 t. It costs 0.44 of a full one of 2,400 t if development goes with mass to a power of 0.3-0.7, which we assumed, and 0.66 if both cost as much to develop.

**Method.** (1) Exponents of development cost against mass from published cost models of space hardware, opened, not from memory where possible. (2) A factory is many machines. Two ways to make a large one: the same machines larger, or more copies of the small ones. With copies, development does not grow at all. Both ways are run in the model of A-077, and the large factory may take the cheaper way.

**Quantity.** Cost of 500 t over cost of 2,400 t, each until a full factory works; what a year must be worth.

**Criterion.** Middle ratio above 0.5 in the way that is cheapest for the large factory: the proposal of 500 t is weighed again, with the value of a year beside it. The rule of A-077 was the same one half.

**By hand.** Published exponent some 0.55, close to ours: no change if machines are made larger. With copies the large factory saves 21 - 10 = $11 billion of its 58: 25 / 47 = 0.53. So I expect the rule to be met, narrowly.

## Files

`publications/scripts/size_rule_model.py`, `run_fifteenth_batch.py`, `tests/test_fifteenth_batch.py`; `results.json`.
