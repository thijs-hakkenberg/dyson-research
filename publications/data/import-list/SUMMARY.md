# What are the 6% that a factory imports? (A-072; rq-0-45, rq-2-34)

**Answer.** **What can never be made on site in the first decades is about 1% of a factory (0.8 to 1.2): electronics, plastics, lubricants, special tools.** The 6% of the consensus is about the whole list, with copper, alloying metals, bearings, furnace linings and solar cells.
So 2% is possible, but only with small extra plants for bearings, linings and solar cells. Without those it is about 3%.

Screening study, one author, no outside reader. **Only the machine tools have a real parts list; the other seven lines are our judgement.**

| Class | Per cent of all machinery made while growing, wear included |
|---|---|
| **A: from Earth in any case** | **1.0** (0.8-1.2) |
| A + B: no extra plants on site | 3.1 (2.3-4.3) |
| A + B + C: nothing replaced | 5.4 (4.4-6.8) |

| Item | Class | Per cent |
|---|---|---|
| Controls, chips, capacitors | A | 0.5 |
| Plastics, rubber, insulation | A | 0.25 |
| Lubricants | A | 0.12 |
| Special electrodes; cutting tools and dies | A | 0.05; 0.04 |
| Furnace linings | B: extra plant | 1.2 (0.6-2.4) |
| Bearings, precision gears | B | 0.4 |
| Solar cells | B | 0.3 |
| Copper | C: aluminium does it, heavier | 1.2 |
| Carbon, chromium, nickel | C: plainer iron and steel, heavier | 1.1 |

**Against the rule set beforehand** (class A under 2% in the middle draw): **met**, also if every item of class A is twice as much (2.0%).

**What follows**
- **The first thing to make on site is the furnace lining**, not the chip: 1.2% against 0.5%.
- **Cast iron has 3% carbon, and the Moon has almost none.** More than half of a machine tool is cast iron. Machines for the Moon need another design.
- **At the pole the supply is halved**, from some 9,000 t to about 4,600 t on the way from 2,400 t to 64 times that.

| What could make this wrong | |
|---|---|
| Our judgement for seven lines | drawn apart, so the ranges are too narrow |
| Weight of the extra plants and of the heavier replacements | not counted |
| One missing part stops a machine | weight says nothing about the number of kinds, which is large |

By hand: 3.5 to 5% in all, class A about 1%. Run: 5.4 and 1.0.

**Source.** [EuP Lot 5, task 4, 2012](https://www.energimyndigheten.se/globalassets/energieffektivisering_/jag-ar-saljare-eller-tillverkare/dokument/produkter-med-krav/verktygsmaskiner/eup_lot5_task4_august2012_final.pdf), opened: average of nine machine tools, 24.9 t. Search results only: earlier studies of lunar factories assumed 90-96% made on site (Freitas 1982). No parts list of a robot was found.

## Design (27 December 2026, before the first search on this)

**Decision it informs.** At 2% instead of 6% a factory at an asteroid needs a third of the deliveries (A-068), and one at the pole a third of the landers. The 6% is a round figure from the consensus (94% closure); it was never written out.

**Method.** The machine list of A-056 line by line: what is in one tonne of each machine that rock and simple metal work cannot give. Chips and controls, sensors, bearings, seals, lubricants, windings (copper), magnets, cutting tools, furnace linings and electrodes, solar cells, carbon, reagents. Shares from data sheets and life-cycle studies of real machines, else assumed.
Each item gets a class: (A) never on site in the first decades, (B) on site with a small extra plant, (C) replaced by another material at the cost of weight. What wears out counts again each year.

**Quantity.** Per cent of a factory's mass imported at the start, and per year for wear; with A only, with A and B.

**Criterion, set in the roadmap.** 2% is within reach if the items of class A stay under 2% in the middle draw, wear included. Then an asteroid becomes possible with fewer tugs.

**By hand.** Machine tools hold about 4% copper and electronics (EuP Lot 5), of which chips and controls perhaps 1%. Machines are about half of a factory, halls the rest. Electronics 0.5%, copper 1 to 1.5%, bearings and tools 0.5%, solar cells 0.2%, linings and reagents 1 to 2%: 3.5 to 5% in all, class A about 1%.

## Files

`publications/scripts/pole_import_model.py` (table `ITEMS`), `run_eleventh_batch.py imports`, `tests/test_eleventh_batch.py`; `results.json`.
