# Do whole plants on Earth weigh what our list says? (A-080; rq-2-34, rq-2-38)

> **27 December 2026 (A-084):** the rule for size now rests on five kinds of real machines, middle 0.75 as assumed here. With their spread, and machines side by side, the ratios are 0.57 and 0.88 instead of 0.75 and 1.15.

**Answer.** **Within a factor of two. The growth times stand.** Built up from real steel works or from aluminium works, a factory weighs 0.75 or 1.15 times what our list says.
This is the first check that does not use the list for its heaviest parts. It leans on a rule for size, and that rule could move it from 0.4 to 2.4 times.

Screening study, one author, no outside reader. Machining, motors, robots and power (a sixth of the weight) found no plant and stay as listed.

| Real plant | Stands, t | Makes, t a year | t per t a year | At our size (1,500 t a year) | Our list |
|---|---|---|---|---|---|
| **Steel works, Dortmund to China**: ore to hot sheet | 250,000 | 2.9-4.3 million | 0.07 | 0.49 (0.25-0.93) | 0.69 for refining, casting, rolling |
| **Aluminium pot, Bahrain line 6** | some 300 | 1,274 | **0.24** (0.21-0.27) | the same: **no rule needed** | |
| Alumina refinery, Gove, steel only | 142,000 | 1.1-3.8 million | 0.06 | 0.73 (0.38-1.4) per t of aluminium | |
| Car works, Texas, steel of the building | 40,000 | some 500,000 | 0.08 | 0.33 (0.20-0.54) | 0.56 for halls |

| Whole factory | t per t a year | Over the list | Outside a factor of two |
|---|---|---|---|
| Our list | 1.57 (1.16-2.07) | | |
| **Steel route** | 1.16 (0.85-1.63) | **0.75** (0.50-1.13) | 10%, all lighter |
| **Aluminium route** | 1.79 (1.37-2.44) | **1.15** (0.79-1.73) | 4%, all heavier |

**Against the rule set beforehand** (more than a factor of two for the whole: everything is redone): **not met.** Doubling without start-up time: list 1.4 years, steel route 1.0, aluminium route 1.6.

**What follows**
- **Our refinery may be too light.** Alumina works and pot together weigh 1.9 times our refinery line (1.0-3.5), over twice in 44% of draws. One more reason to test the refinery first.
- **Our halls may be too heavy**, 0.6 times in the real case. The two errors work against each other.

| What could make this wrong | |
|---|---|
| **Rule for size.** At the power 0.6 the routes give 1.7 and 2.4 times the list, at 0.9 0.4 and 0.7 | our size is some 2,000 times smaller; the rule is not made for that |
| Earth against Moon | ore of 60% iron against rock with 6%; gravity, air and water at hand |
| Concrete | left out: 300,000 t at Gove, 85,000 m3 at Bahrain |
| Lining of the pot | from waste per tonne and life, not weighed |
| Capacity of Gove | 1.1 million t in 1981 from a search result, 3.8 at the end from memory |

By hand: steel 0.4, car works 0.35. Run: 0.49 and 0.33.

**Sources.** Opened: [Trends 2005 on the move from Dortmund](https://www.fondspascaldecroos.org/sites/default/files/2021-04/china1_0.pdf) (250,000 t; sinter plant 4.3, blast furnaces 2.9, steel works 4.3, hot mill 3.6 million t a year); [Alba on its pot shells, 44 t each](https://www.zawya.com/en/press-release/alba-line-6-pot-shell-fabrication-in-full-swing-dwkgd9kv), 540,000 t a year; [Recycling Today on Gove](https://www.recyclingtoday.com/news/rio-tinto-australia-alumina-refinery-demolition-steel-scrap-shipments-recycling).
Search results only: 424 pots, busbars of 47 t, 22-25 kg of worn lining per tonne, lining life of 4-7 years, 40,000 tons of steel and 250,000 cars a year in Texas.
Not used, because it has no output: [machine shop of Sheffield Forgemasters](https://steelconstruction.info/images/f/f1/NSC_May_2026_Sheffield_Forgemasters_New_Machine_Shop_Building_1.pdf), 12,500 t of steel for 30,000 m2.

## Design (27 December 2026, before the comparison)

Seen before writing this: the plants already in `plant-counts` (steel works in Dortmund, mills), and search results on Gigafactory Texas (40,000 t of steel).

**Decision it informs.** Every growth time since A-056 rests on one list of machines: 1.57 t of factory per t of machinery made a year (1.17-2.08), of which refinery 0.54, halls 0.57 and the rest 0.46.

**Method.** Whole plants with a published weight and a published yearly output, line by line. No rule of size where the plant is of like size; else a rule of size with exponent 0.6-0.9 to bring it to the 1,500 t a year of our factory, shown apart. Each plant is compared with its own line in the list. Plants that supply parts we leave out are named. Nothing from the list itself is used.

**Quantity.** Weight per tonne a year, plant over list, per line; then the sum with the lines replaced where a plant was found.

**Criterion, set in the roadmap.** More than a factor of two between plants and list for the whole: every growth time is redone. Lines without any plant are named and stay unproven.

**By hand.** Steel works 250,000 t for some 4 million t a year: 0.06. At our size, a factor of 2,500 smaller and exponent 0.75: 0.06 x 7 = 0.4, against 0.14 for casting and rolling with 0.54 for refining. Car works: building 40,000 t for 500,000 t of cars, 0.08; at our size 0.35 against 0.57 for halls. So within a factor of two, with the steps for size doing much of the work.

## Files

`publications/scripts/second_look_model.py`, `run_fourteenth_batch.py plants`, `tests/test_fourteenth_batch.py`; `results.json`.
