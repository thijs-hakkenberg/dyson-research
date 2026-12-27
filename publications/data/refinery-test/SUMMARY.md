# What would a refinery test on Earth look like, and cost? (A-081; rq-2-34, rq-0-45)

**Answer.** **A unit of about one tonne, run for a year, for some $140 million (88-215).** It digs through 17 t of imitation lunar rock and gives the weight of a refinery to within about 25%.
Larger or longer tests add little: what is left is gravity, and that can only be tested on the Moon.

Screening study, one author, no outside reader. Errors and the price of a test rig are assumed.

| Unit | Length | Error | Cost, $ million | Rock, t | Range of the doubling time left (1.80 before) | Fast and slow told apart |
|---|---|---|---|---|---|---|
| 0.05 t | 12 months | 37% | 77 | 1 | 1.69 | 83% |
| 0.3 t | 12 | 29% | 102 | 5 | 1.66 | 88% |
| 1 t | 3 | 31% | 126 | 4 | 1.66 | 87% |
| **1 t** | **12** | **25%** (21-32) | **139** (88-215) | 17 | **1.63** | 89% |
| 1 t | 36 | 24% | 171 | 51 | 1.62 | 90% |
| 7 t, full unit | 12 | 22% | 294 (184-476) | 119 | 1.62 | 90% |

**Against the rule set beforehand** (over $1 billion, or an error above 40%): **not met by any size in the middle.** The test can be done on Earth.

**What follows**
- **It removes about a third of our uncertainty, not half.** The half in A-078 was for a perfect test.
- **Someone may be ahead of us.** NASA gave Blue Origin $35 million to show such a plant working by itself on Earth in 2026. Its result would be worth more than our own test. We did not find one.

| What could make this wrong | |
|---|---|
| Gravity: 10-35% error | assumed. Bubbles rise more slowly on the Moon and may block the cell |
| Test rig at 5-40% of the price of flight equipment | assumed; it carries most of the cost |
| Crew of $5-40 million a year for four years | assumed |

By hand: $300 million and 27% for 7 t. Run: 294 and 22%.

**Sources.** Price of rock: [Space Resource Technologies](https://spaceresourcetech.com/products/bulk-lhs-1e), opened, $9,500 per tonne; other pages of the same maker up to $29,250 (search results). [Award to Blue Origin](https://www.blueorigin.com/news/blue-origin-awarded-nasa-partnership-to-turn-lunar-regolith-into-solar-power-systems-on-the-moon) (search result). Plant of 6.8 t: Guerrero-Gonzalez and Zabel 2023.

## Design (27 December 2026, before the first run)

Seen before writing this: search results on Blue Origin's award of $35 million from NASA for a demonstration of molten lunar soil electrolysis.

**Decision it informs.** A refinery test removes about half of the uncertainty in the copy time (A-078).

**Method.** Units of 0.05 to 7 t on imitation lunar rock. What counts is the weight a full refinery would have per tonne of metal. Errors: scale (from the test size to 7 t units, exponent not known), gravity (bubbles leave the melt six times as slowly on the Moon), vacuum, wear seen only for the length of the test, and weighing. Costs: building and developing by weight at Earth prices for process plants and at the space price of Metzger; rock; crew and power.

**Quantities.** Error by size and length; cost; range of the copy time left, with the method of A-078; the best size.

**Criterion, set in the roadmap.** Over $1 billion, or an error above 40%: the test goes to the Moon.

**By hand.** Rock: 1.4 t an hour at 7 t units... one unit makes some 13 t of metal a year from 300 t of rock: $1 to 10 million of imitation soil. Unit $20 to 100 million, development $100 to 300 million, three years of crew $60 million: some $300 million. Error: scale 10%, gravity 20%, wear 15%: 27%.

## Files

`publications/scripts/second_look_model.py`, `run_fourteenth_batch.py test`, `tests/test_fourteenth_batch.py`; `results.json`.
