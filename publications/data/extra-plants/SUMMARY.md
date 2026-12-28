# What do the extra plants for linings, bearings and solar cells weigh? (A-076; rq-0-45, rq-2-34)

**Answer.** **For one factory they are too heavy together: 9.6% of its mass. But the plant for furnace linings alone is worth it:** 1.3% of the mass, and imports fall from 3.1% to 1.8%.
Bearings pay when about five factories share a plant. Solar cells are best brought from Earth for a long time.

Screening study, one author, no outside reader. **Nearly all plant weights are assumed.**

| Plant | Needed per factory, t a year | One factory: plant, t | per cent of the mass | Imports saved per t of plant a year | Five factories share: per cent |
|---|---|---|---|---|---|
| **Furnace linings** | 17 | **30** (19-50) | **1.3** | **0.55** | 0.4 |
| Bearings, precision gears | 6 | 92 (62-134) | 3.8 | 0.07 | 0.9 |
| Solar cells | 4 | 101 (57-184) | 4.2 | 0.04 | 1.8 |
| **Together** | 27 | | **9.6** (7.1-13.3) | | 3.2 (2.1-5.8) |

| Built on site | Imports | Growth slower by, one factory | five factories |
|---|---|---|---|
| Nothing extra | 3.1% | | |
| **Linings** | **1.8%** | 2.7% | 1.7% |
| Linings and bearings | 1.3% | 6.9% | 3.1% |
| All three | 1.0% | 11.3% | 5.4% |

**Against the rule set beforehand** (together over 5% of one factory: imports stay at 3%): **met in every draw.** The rule looked at the three as one; taken apart, the linings pass easily.

**Added 28 December 2026 (A-092).** The solar cell plant is probably heavier and needs more energy than assumed here: purifying the silicon alone takes 270 GJ per tonne (170 to 430), and 550 from rock to pure silicon, of the 600 assumed for all steps. This strengthens the order below. See `../silicon-purity/SUMMARY.md`.

**Order:** linings with the first factory, bearings at about five factories, solar cells last or not at all.

| What could make this wrong | |
|---|---|
| Weights | brick presses and grinders seen in maker's lists (2.5 t; 2.5 to 17 t), the number of machines and all else assumed |
| Linings from lunar rock | that they last as long as on Earth is assumed |
| Bearing steel | needs 1% carbon and 1.5% chromium, both from Earth: some 2% of the bearings' weight, not counted |
| Solar cells | plants for silicon from rock exist only as trials |

By hand: 135 t, 5.6%. Run: 9.6%. Hall and control had been left out.

**Sources.** Search results only: [ring grinders of 2.5 to 11 t](https://www.machine.jtekt.co.jp/english/product/search1_list), [cells made from imitation moon dust](https://www.blueorigin.com/news/blue-alchemist-powers-our-lunar-future/), no output or weight given.

## Design (27 December 2026, before the first run)

**Decision it informs.** These three are 2.1% of what a growing factory makes (A-072). Made on site, imports fall from 3% to 1%.

**Method.** For each: tonnes needed a year, the machines of the smallest sensible plant with weights from data sheets where found, else assumed, and power. Plant weight is the larger of the smallest plant and what the output asks for. For one factory of 2,400 t and for a site of five. Then growth with the plants (heavier factory, fewer imports) against growth without.

**Quantity.** Per cent of a factory's mass per plant; tonnes of imports saved per tonne of plant a year; the order in which to build them.

**Criterion, set in the roadmap.** Together over 5% of a factory: imports stay at 3%. Judged for one factory of 2,400 t, middle draw.

**By hand.** One factory makes 1,500 t a year: 18 t of linings, 7 t of bearings, 4 t of cells. Smallest plants of perhaps 25, 50 and 60 t: 135 t, 5.6%. Just over for one factory, about 1 to 2% for five that share.

## Files

`publications/scripts/moon_growth_model.py`, `run_twelfth_batch.py plants`, `tests/test_twelfth_batch.py`; `results.json`.
