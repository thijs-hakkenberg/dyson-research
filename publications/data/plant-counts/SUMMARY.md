# Real plants: what stands there against what it makes (A-059; rq-2-38)

**Answer.** One more plant has a weight: the **caster and rolling mill of Geneva Steel in Utah, 36,000 tons for about 2.2 million tons of steel a year**. That is 0.016 t per t, five times lighter than the list assumes for rolling alone.
Brought down to the size of our factory it is about 0.11 t per t (0.07-0.17), and the list has 0.14 for casting and rolling. **The list stands. A second machine tool plant was not found.**

Screening study, one author, no outside reader.

| Plant | What stands | What it makes in a year | Seen |
|---|---|---|---|
| Geneva Steel, Utah, sold to China in 2005 | 36,000 tons: caster and rolling mill | about 2.2 million tons (2000) | [newspaper](https://www.heraldextra.com/news/2005/jun/13/dismantling-geneva/) opened; output from a search result |
| Phoenix steelworks, Dortmund, moved to China 2002-04 | 250,000 t: blast furnace, converters, caster | not found | [WirtschaftsWoche](https://www.wiwo.de/unternehmen/wiwo-history-tatort-dortmunder-phoenix-hochoefen-wie-ein-stahlwerk-nach-china-umzog-/29532516.html) opened |
| Fanuc, Mt. Fuji, 1981 | $38 million | robots and electronics for $70 million, **planned**; later called a failure | [Freitas and Merkle](http://www.molecularassembler.com/KSRM/3.7.htm) opened |
| Fanuc motor factory, 1982 | 60 people; machines not given | 120,000 motors | [Daifuku](https://www.daifuku.com/daifuku-square/article/000943/) opened |
| Mazak Minokamo, 1986 | 60 machine tools, 30 robots | 3,000 machine tools | see A-056 |

**What it says**
- **Size is a strong lever.** By the usual rule for process plants a mill weighs 0.11 t per t at 2,000 t a year, 0.06 at ten times that, 0.03 at a hundred times. Many small factories each carry a heavy steel works. One large site with shared works would copy itself faster.
- **Steel plants that were moved have been weighed.** That is the first good source of weights we found. More such sales exist.
- The Fanuc dollars are a plan by the owner, with bought parts in them. They do not count as evidence.

**Against the rule set beforehand:** no plant was found that needs ten times what Minokamo needed, but no plant of the same kind was found at all. So the count of 50 machine tools a year still rests on one visitor's report.

## Design (written before the first run)

**Question.** Does any other plant support or contradict the list of A-056 and the Minokamo count?

**Method.** Search for plants with the weight or number of their machines and their yearly output. Steel plants that were taken apart and shipped have been weighed. Each figure is marked opened or seen in a search result.
Large plants are brought to the size of our factory with mass going as output to the power 0.65-0.8 (the usual range for process plants, assumed).

**Criterion, set in the roadmap.** Plants that need ten times what Minokamo needed: the list falls. Added: if casting and rolling at our size comes out above three times the assumed line, the list is run again with it.

**By hand.** Geneva Steel: 36,000 tons of caster and rolling mill for 2.2 million tons a year: 0.016. At 2,000 t a year, a thousand times smaller: 1000^0.27 = 6.5 times as heavy per tonne, 0.1. The list has 0.08.

With the Geneva figure in place of our two lines the list gives 0.76 (0.51-1.06) instead of 0.74. The thousandfold step down in size is far outside the range the rule is used for.

Not opened: Field 2023 and Gordon 1969 (plants paid by the state in the war). Letters to plants were not written; that needs a person.

## Files

`publications/scripts/refinery_model.py` (`at_our_size`), `run_seventh_batch.py`, `tests/test_seventh_batch.py`; `results.json`.
