# What does the first factory cost, small and large? (A-077; rq-2-34, rq-0-45)

> **27 December 2026 (A-083):** the comparison below is unfair to the full factory, which paid for large machines while the small one copied small ones. On equal terms the ratio is 0.50-0.66 instead of 0.44, and a year must be worth some $5 billion instead of 7.

**Answer.** **A first factory of 500 t costs less than half of one of 2,400 t:** $25 billion (20-32) against $58 billion (42-76), until a full factory works. It takes 4.4 years longer.
The large one only wins if a year is worth more than about $7 billion (4.5-12). We know no reason for such a figure, so **we propose the small start as the reference.** That holds only if a small factory is also cheaper to develop.

Screening study, one author, no outside reader. Prices per kg come from studies of much smaller lunar plants.

| $ billion, middle | Development | Machines | Landing | Imports on the way | Operation | **Together** | Years | A year must be worth |
|---|---|---|---|---|---|---|---|---|
| 300 t (18% never grow) | 7 | 6 | 1 | 4 | 2 | 21 | 6.4 | 5.5 |
| **500 t** | 10 | 8 | 2 | 4 | 1 | **25** (20-32) | **4.4** | **7** (4.5-12) |
| 700 t | 11 | 10 | 3 | 3 | 1 | 30 | 3.5 | 8 |
| 1,000 t | 13 | 13 | 4 | 2 | 1 | 35 | 2.6 | 9 |
| 2,400 t | 21 | 25 | 9 | 0 | 0 | 58 (42-76) | 0 | |

**Against the rule set beforehand** (less than half the cost, and the years worth less than the saving): **first half met**, 0.44 (0.40-0.48), in 96% of draws. The second half has no answer from us, only the $7 billion a year. An earlier study found that a year of 1,000 collectors earns $1.3-4.3 billion at most (`node-launch-evidence`).

| What could make this wrong | 500 t against 2,400 t |
|---|---|
| **Development costs the same for both**, since both need every kind of machine | **0.66: the rule fails.** A year must be worth $4.4 billion |
| Operation three times as dear | 0.48 |
| Machines and development at a fifth of the price | 0.44; a year $2.4 billion |
| No learning | 0.34 |
| Start-up time of each line (A-070) | not in the years; would add some |

By hand: $28 against $64 billion, 0.43. Run: 25 against 58, 0.44. The hand calculation took too high a price per kg for the large one.

**Sources.** Price per kg, development and learning: Metzger 2023, as in `material-demand`. Landing: A-075. Growth: A-069.

## Design (27 December 2026, before the first run)

**Decision it informs.** The plan starts with a factory of 2,400 t. One of 500 t grows to that in 4.4 years with 770 t from Earth in all (A-069). It failed a rule on tonnes that had no price behind it.

**Method.** Development, machines, launches with landing, and operation, for starts of 300 to 2,400 t, same draws. Machines: price per kg and learning of Metzger 2023, as in the material-demand model. Development grows with mass to a power, as there. Landing from A-075. Imports on the way at the price of machines. Operation per year: assumed. Money discounted at 5%.

**Quantity.** Billion dollars until a full factory works; ratio small to large; the price of a year at which both are equal.

**Criterion, set in the roadmap.** The small one costs less than half, and its extra years are worth less than what it saves: it becomes the reference. The worth of a year is not known, so the second half is reported as the break-even: what a year must be worth before the large one wins.

**By hand.** Machines at $40,000 per kg for the first 25 t and 20% less per doubling: 2,400 t is 6.6 doublings, average some $14,000, $33B; 500 t some $19,000, $9.5B, imports $4B. Development $90,000 x 25 t x (mass/25)^0.5: $22B against $10B. Landing $9B against $3B. Together $64B against $28B with operation: 0.43. Saving $36B over 4.4 years: $8B a year.

## Files

`publications/scripts/first_step_model.py`, `run_thirteenth_batch.py cost`, `tests/test_thirteenth_batch.py`; `results.json`.
