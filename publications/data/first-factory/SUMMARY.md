# How small can the first factory be? (A-069; rq-2-34, rq-0-45)

> **28 December 2026 (A-086):** computed line by line instead of by a rough factor: 500 t needs 6.5 years and fails in 0.5% of draws, 700 t needs 4.9 years. This replaces the figures of the note below.

> **27 December 2026 (A-083, A-084):** small machines weigh more for what they make. Counted, 500 t needs 5.9 years instead of 4.4 and fails to grow in 9% of draws; 700 t needs 4.3 years.

> **27 December 2026 (A-077):** with prices the 500 t start costs $25 billion against $58 billion. It is now proposed as the reference, if a small factory is also cheaper to develop.

**Answer.** **A first factory of about 500 t can grow to a full one of 2,400 t by itself in four to five years.** With the parts it imports on the way that takes about 770 t from Earth, a third of what we planned to launch.
Below about 300 t it often does not grow at all: the smallest useful machines already weigh 170 to 310 t together.

Screening study, one author, no outside reader. The weights of the smallest machines are mostly assumed.

| First factory | Grows at all | Years to a full factory | t from Earth in all |
|---|---|---|---|
| 200 t | 20% of draws | mostly never | 540 |
| 300 t | 82% | 7.1 | 610 |
| 400 t | 97% | 5.3 (3.8-7.8) | 690 |
| **500 t** | 100% | **4.4** (3.2-6.1) | **770** (730-810) |
| 700 t | 100% | 3.5 (2.6-4.7) | 930 |
| 1,000 t | 100% | 2.6 (1.9-3.4) | 1,190 |
| 2,400 t, as planned | | 0 | 2,400 |

**Against the rule set beforehand** (under 500 t from Earth for less than five extra years): **not met by any size.** The plan of full factories stays the reference.
**The trade is still worth knowing:** five sites that start with 700 t need about 4,700 t from Earth instead of 12,000, for three and a half years.

**What follows**
- **The rolling mill and the machine shop set the smallest size**, not the refinery, which comes in small units.
- **The first years are the worst:** a 500 t factory imports about one part in eight and has machines standing idle.
- To choose between years and tonnes the plan needs a price for a year. It has none.

| What could make this wrong | |
|---|---|
| Smallest useful machine per line | assumed, except refinery unit (7 t, from its source) and mill |
| Share made by itself at 100 t | assumed, 70-90% |
| Shipping the machines that are missing later, one by one | not tried; probably the best way to start |
| Lunar pole with supply every month | at an asteroid the larger imports of a small factory would hurt more (A-068) |

By hand: 500 t in 4.4 years with 200-300 t of imports. Run: 4.4 years, 270 t.

## Design (27 December 2026, before the first run)

**Decision it informs.** The plan launches five factories of 2,400 t each. If a smaller one grows to that by itself, less has to be launched.

**Method.** The growth model of A-066 from a start of 50 to 2,400 t. Two things make a small factory worse: every line has a smallest useful machine, so some stand idle; and it makes fewer of its own parts, so it imports more. Weights of the smallest machines come from data sheets where we have them (furnace 15 t, mill 3.4 t, refinery unit 7 t), else assumed.

**Assumed.** Smallest line: casting 10-20-40 t, rolling and forging 20-50-150 t, machining 20-40-80 t (a set of six to ten machine tools), motors and electronics 5-15-40 t, robots 2-4-10 t. Share made by itself: 94% at 2,400 t, falling with the logarithm of size to 70-80-90% at 100 t.

**Equal terms.** Same place (lunar pole), lead time and wear. A supply every month.

**Quantities.** Extra years until 2,400 t; tonnes from Earth until then, first factory and imported parts together; the smallest size that grows at all.

**Criterion, set in the roadmap.** Under 500 t from Earth for less than five extra years: five full factories need not be launched.

**By hand.** From 500 t to 2,400 t is a factor 4.8, at 0.41 a year 3.8 years. Idle machines at 500 t cost about a sixth: 4.4 years. Imports 10-15% of the 1,900 t added: 200-300 t on top. So 500 t in all means a first factory of about 300 t, 6 to 7 years: the rule is missed on time. The smallest lines add up to about 120 t before halls and refinery; below 150-200 t nothing grows.

## Files

`publications/scripts/supply_model.py`, `run_tenth_batch.py`, `tests/test_tenth_batch.py`; `results.json`.
