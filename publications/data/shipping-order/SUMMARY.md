# In what order should a small first factory be shipped? (A-082; rq-2-34, rq-0-45)

**Answer.** **Leaving the rolling mill for later makes a small start possible, but does not clearly make it cheaper.** Without the mill 200 t can grow in 94% of draws; with it on board, a start of 300 t still fails in 18%.
The saving on a whole 500 t is 15 to 24% in the best cases, and all of it but 7 to 9% rests on one guess: that a smaller start is also cheaper to develop. **So 500 t stays the proposal.**

Screening study, one author, no outside reader.

| Start | Grows | $ billion | Against 500 t whole | Same development cost for both | Years | t from Earth |
|---|---|---|---|---|---|---|
| **500 t whole** (A-077) | 100% | 25.5 | 1 | 1 | 4.4 | 770 |
| 300 t whole | 82% | 20.7 | 0.82 | 0.91 | 6.4 | 610 |
| 200 t, rolling sent when a quarter busy | 92% | 19.5 | **0.76** | 0.91 | 6.4 | 620 |
| 150 t, rolling and machining sent when a quarter busy | 89% | 19.4 | **0.76** | 0.93 | 5.5 | 680 |
| 150 t, the same, sent when half busy | 99% | 21.6 | 0.85 | **1.02** | **4.4** | 870 |
| 100 t, rolling, machining and motors, half busy | 99% | 20.7 | 0.82 | not run | 4.4 | 880 |
| 200 t, all four later | 97% | 23.8 | 0.92 | not run | 3.9 | 920 |

**Against the rule set beforehand** (saves over a fifth: no factory is sent whole): **met on paper by the two best of some 45 combinations, and by none when development costs the same.** We picked the best afterwards, which flatters them. We do not count the rule as met.

**What follows**
- **Send a machine early rather than late.** Waiting until a line is fully busy costs more in finished parts from Earth than the idle machine.
- **It lowers the risk of the first step.** A first shipment of 150 to 200 t is 5 to 7 landings instead of 17. If it fails, less is lost. That worth is not counted.
- **The next number to find is the cost of development.** It decides this study and A-077.

| What could make this wrong | |
|---|---|
| Parts that must come from Earth while a line is missing (rolling 15-40%, machining 30-60%) | assumed |
| Weights of the smallest machines | assumed (A-069) |

By hand: a few per cent. Run: 7 to 9% with equal development, up to 24% without.

## Design (27 December 2026, before the first run)

**Decision it informs.** A first factory of 500 t costs $25 billion until a full one works (A-077). A-069 sent it whole, and named sending machines later as "probably the best way to start". Not tried.

**Method.** The growth model of A-069 at the pole, but each line may be absent. What an absent line would make comes from Earth as finished parts, at the price of machines and landing. Lines in the order refinery and power, halls, casting, machining, rolling, motors, robots, and in other orders. A line arrives when the site is large enough to keep it busy. Prices of A-077, same draws.

**Equal terms.** Ends when all lines together make what a balanced factory of 2,400 t makes. 5% discount. Development of a line is paid when it is sent.

**Quantities.** Billion dollars, tonnes from Earth and years against 500 t at once.

**Criterion, set in the roadmap.** Sending machines one after the other saves over a fifth: no factory is sent whole.

**By hand.** Rolling (smallest 50 t) and machining (40 t) stand mostly idle in a small factory. Left out, a start of 250 t works. But their parts come from Earth, 10 to 15% of what is made: some 200 t more. Savings in the first machines of $4 billion, extra imports $3 billion. So a few per cent, not a fifth.

## Files

`publications/scripts/second_look_model.py`, `run_fourteenth_batch.py ship`, `tests/test_fourteenth_batch.py`; `results.json`.
