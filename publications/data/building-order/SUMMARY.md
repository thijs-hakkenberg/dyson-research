# Can a factory work while it grows? (A-066; rq-2-34, rq-2-38)

**Answer.** **Yes, on paper a factory can work while it grows, and it stays far better than building whole copies.** The size of the machines hardly matters. **The time between making a machine's parts and having it at work does:** with 3 to 12 months of it, 64-fold growth takes 10.6 years instead of 7.9.
Whole copies suffer more from the same delay: 18.9 years.

Screening study, one author, no outside reader. The delay is assumed; no source with figures for large machines was found.

| Years to 64 times the mass, one site at the pole | P10-P50-P90 |
|---|---|
| Every kilogram works at once (the assumption of A-062) | 5.6 - 7.9 - 11.0 |
| **Whole machines, 0.25 to 1 year of delay** | 8.1 - **10.6** - 13.6 |
| Whole copies, same delay | 13.9 - **18.9** - 26.2 |
| Whole copies without delay, as in A-062 | 8.6 - 12.5 - 18.2 |

| Delay | Growing in parts | Whole copies |
|---|---|---|
| none | 8.0 | 12.5 |
| 3 months | 9.2 | 15.3 |
| 6 months | 10.3 | 18.5 |
| 1 year | 12.3 | 26.0 |
| 2 years | 15.9 | 49 |

**Against the rule set beforehand** (at least half of the gain of A-062 left):
- **Same delay for both: passes.** Growing in parts wins 1.8 times what A-062 said.
- **Against whole copies without any delay, the harder test: just fails** (47%, under half in 56% of draws). That comparison gives only one side the delay, so we do not follow it.

**What follows**
- **The bet stays: about five sites that grow in parts.** Every new machine goes to the line that is shortest at that moment.
- **All growth times in the plan are too short** if they leave this delay out. A-062 did, for parts and for copies. A year of delay costs as much time as a factory about 30% less productive.
- **Quick building and testing is worth as much as light machines.** The plan has no figure for it.
- **Machine size matters only at ten times what we assumed:** 9.9 years instead of 8.0 without delay.

| What could make this wrong | |
|---|---|
| The first factory is taken as whole and in balance | how it is landed and started is not worked out |
| One line that stands still stops everything | not counted; stores between the lines would help |
| Every line can make the parts of every other | assumed |
| Imported parts (6%) arrive on time | assumed; at an asteroid they come every few years |

**The last one may be serious.** Tugs reach the best asteroids every four to six years (A-064). A factory there needs years of imported parts in store.

By hand: 10.9 to 11.3 years with half a year of delay, 20 for whole copies. Run: 10.3 and 18.5.

**Checks.** Tiny machines without delay follow the formula within 1%; with delay the run agrees with the equation r = g exp(-r t). The model was rewritten for speed after the first run: same figures.
A-062's 8.5 and 13.8 years are 7.9 and 12.5 here, from another sample of the same list.

## Design (27 December 2026, before the first run)

**Decision it informs.** The bet of about five sites that grow in parts (A-062). It assumed that every kilogram works from the moment it is made. A-062 found 8.5 years in parts against 13.8 for whole copies (small factories, same start of 12,000 t).

**Method.** A site is the list of machines of A-056 with the refinery of A-061 at the pole: seven lines, plus halls. Each line consists of whole machines with a smallest size. Output is that of the line that is shortest. All output goes into the next machine for the line that is shortest; a machine works only when it is whole and a lead time (casting, assembly, test, installing) has passed. Machines wear out as in A-062.
Step by step in time, one site from 2,400 t to 153,600 t (a fifth of 320 factories).

**Assumed.** Smallest machine as a share of a factory of 2,400 t: refinery 1-5% of its line per unit, rolling and casting a third to a whole line, halls in steps of 5-25% of a factory, the rest 1-5%. Lead time 0.25-0.5-1.0 year.

**Equal terms.** Whole copies pay the same lead time once per copy. Same output per kilogram, same life, same share of time.

**Quantity.** Years to the end mass; gain against whole copies as a share of the 5.3 years of A-062.

**Criterion, set in the roadmap.** Less than half of the gain left (2.65 years) with whole machines: back to whole copies. Reported both ways: against whole copies with the lead time, and against the 13.8 years as they stood, which is the harder test.

**By hand.** Growth 0.594 a year before wear of 0.11. In parts at once: ln 64 / 0.48 = 8.6 years. Lead time of half a year: r + 0.11 = 0.594 exp(-0.5 r), r = 0.38, 10.9 years; whole machines cost a few percent more, about 11.3. Whole copies with the lead time: doubling in 1.68 + 0.5 years, r = 0.21, 20 years. So the gain grows on equal terms, and half of it is just lost against the 13.8. The lead time decides, not the size of the machines.

## Files

`publications/scripts/building_order_model.py`, `run_ninth_batch.py`, `tests/test_ninth_batch.py`; `results.json`.
