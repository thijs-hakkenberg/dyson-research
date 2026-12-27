# How does the weight of a real plant go with its size? (A-084; rq-2-34, rq-2-38)

**Answer.** **An exponent of about 0.75, as we assumed.** Five kinds of machine, 64 sizes, give 0.67 to 0.87 for four kinds and 1.34 for forging presses. Middle 0.75. **The growth times stand.**
If anything our list is too heavy: with these exponents real plants give 0.57 (steel route) and 0.88 (aluminium route) times its weight.

Screening study, one author, no outside reader. Weights are makers' statements.

| Kind | Sizes | Range of output | Exponent | Small half, large half |
|---|---|---|---|---|
| Jaw crusher | 12 | **3,300 x** | 0.87 +- 0.03 | 0.87, 0.68 |
| Ball mill | 13 | 13 x | 0.73 +- 0.04 | 0.49, 0.79 |
| Rotary kiln, small | 10 | 12 x | 0.67 +- 0.05 | 0.88, 0.57 |
| Cement kiln | 13 | 14 x | 0.75 +- 0.03 | 0.62, 0.84 |
| Forging press (by motor power) | 16 | 18 x | **1.34** +- 0.08 | 0.92, 1.72 |
| **Middle; mean without presses** | | | **0.75; 0.75 +- 0.08** | |

| Factory over our list | Steel route | Aluminium route | Over 2 |
|---|---|---|---|
| **Exponent drawn from the machines** | **0.57** (0.21-1.07) | **0.88** (0.46-1.45) | 1-2% |
| 0.7 | 0.83 | 1.15 | 0 |
| 0.75 | 0.65 | 0.97 | 0 |
| 0.9 | 0.37 | 0.66 | 0 |

These include one to three machines side by side in the large steel and car plants, two to six in the alumina refinery (assumed), which A-080 left out.

**Against the rule set beforehand** (exponent of 0.6 or less, or a whole over a factor of two from the list): **not met.** The steel route falls below half of the list in 42% of draws. That would make copying faster, so our times lean to the careful side.

**What follows**
- **Small factories pay for being small.** Machines five times smaller weigh about 1.5 times as much for what they make. Our small start did not count that (see `development-cost`).
- **Large factories may copy faster.** Ten times larger would be some 40% lighter for the same output. Our model gives no gain from size, because the one refinery design we use shows almost none.

| What could make this wrong | |
|---|---|
| Machines are not plants | no pair of whole plants of one kind and two sizes was found |
| The kinds are not our lines | no furnace, caster, rolling mill or machine tool with both figures |
| Motor power is not output | large presses strike more slowly, so their exponent is hard to read |
| Several makers' tables | sellers disagree by up to a third on the weight of one model |

By hand: 0.75-0.85, and 0.6 to 1.1 times the list. Run: 0.75; 0.57 and 0.88.

**Sources**, all opened: [crushers](https://www.goldsupplier.com/provide/p110922389.html), [ball mills](https://crushersale.github.io/products/ball-mill.html), [small kilns](https://hkrotarykiln.en.made-in-china.com/product/GQOUAtzyOeVg/China-Energy-Saving-High-Capacity-Cement-Lime-Rotary-Kiln.html), [cement kilns](https://www.goldsupplier.com/provide/p104901529.html), [forging presses, Farina](https://www.schulergroup.com/major/download_center/broschueren_forging/download_forging/forging_broschuere_farina_e.pdf).

## Design (27 December 2026, before the data were gathered)

Seen before writing this: one search on the rule of six tenths, which gives prices and not weights, and one on rolling mills with one weight and no output.

**Decision it informs.** A-080 brought plants of millions of tonnes a year down to 1,500 with an exponent of 0.60-0.90, assumed. At 0.6 our factory weighs 1.7 to 2.4 times our list, at 0.9 0.4 to 0.7 times.

**Method.** Weight and output of machines of one kind and different sizes, from makers' tables and published plants: crushers, mills, furnaces, rolling, casting, machine tools, and any whole plant. One exponent per kind, by a straight line through the logarithms. Kinds count equally; spread between kinds is the range. Then A-080 again with it.

**Quantity.** Exponent per kind, the range over kinds, and the weight of our factory over our list.

**Criterion, set in the roadmap.** A middle exponent of 0.6 or less, or a whole more than a factor of two from the list: every growth time is redone.

**Known weakness.** Makers' tables cover a factor of 10 to 100 in size, the step in A-080 is 2,000. Machines are not plants: a large plant also has several machines side by side, which pulls the exponent towards 1.

**By hand.** A vessel's volume goes as length cubed and its wall as length squared to cubed: 0.67 to 1. I expect 0.75-0.85 and a factory of 0.6 to 1.1 times the list.

## Files

`publications/scripts/size_rule_model.py`, `run_fifteenth_batch.py`, `tests/test_fifteenth_batch.py`; `results.json`.
