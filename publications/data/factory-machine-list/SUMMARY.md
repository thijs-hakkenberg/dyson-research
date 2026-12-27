# A factory as a list of machines with weights (A-056; rq-2-34)

> **27 December 2026 (A-080):** whole plants on Earth give 0.75 (steel) and 1.15 (aluminium) times the weight of this list. The refinery may be too light, the halls too heavy.

**Answer.** The list gives **0.74 kg of machinery per kg of factory a year (0.50-1.02)**. That fits the 0.66 (0.34-1.25) we assumed, and lies above the stop rule of 0.5 in 90% of draws. **It is not yet a measured number:** every line still holds at least one assumption.
And we found a first real count: in a Japanese plant in 1986 **each machine tool made about 50 machine tools a year**.

Screening study, one author, no outside reader.

| Step | t of plant per t of machinery a year | Basis |
|---|---|---|
| **Refining rock to metal and glass** | **0.43** | a design study for the Moon (Schreiner 2015), never built; metal per tonne of oxygen assumed |
| Machining and assembly | 0.09 | Mazak's Minokamo plant; weights assumed |
| Rolling, forging, wire | 0.08 | assumed, no weight of a mill found with its output |
| Motors, cables, controls | 0.06 | assumed |
| Melting and casting | 0.05 | one sand line has a weight; the rest assumed |
| Power and radiators | 0.04 | energy and weight per kW as in A-015 |
| Mining and hauling | 0.03 | assumed |
| Robots in place of people | 0.03 | people from Mazak, robots per job from A-055 |
| Building, tanks, spares on top | x 1.5 (1.2-2.2) | assumed |

**The plant.** Kemelhor (Johns Hopkins APL Technical Digest 8-2, 1987, pages 274-275) visited Yamazaki Mazak's Minokamo plant in February 1986: about 60 computer-controlled machine tools and 30 robots, about 300 people of whom 60 engineers, 250 machine tools a month, a third shift without people.
That is the figure three earlier searches missed. It makes about 12 kg of machine tools per kg of its own machines a year (7-20, weights assumed).
**It is one step, not a copy.** Castings, bearings, motors and electronics came from outside, and it is a visitor's report, not a count of ours.

**What it says**
- **Making machines is quick; making their material is slow.** Machining is a tenth of the total. More than half is refining rock.
- So the number that decides the pace of the whole project is now the **weight of the refinery per tonne of metal**, and it rests on a study on paper.
- Metal from an asteroid needs far less refining than lunar rock. That could change the picture and was not worked out.

**Against the rule set beforehand:** the middle lies between 0.5 and 0.75, so the bet stays: at most 320 factories, stop at 40. Lines with some source carry 72% of the mass standing, but none is free of assumptions.

| Attack | Output, kg per kg a year |
|---|---|
| The refinery at the heavy end, 1.3 t per t | 0.34 / 0.38 / 0.42 |
| All assumed lines three times as heavy | 0.38 / 0.49 / 0.63 |
| Every line twice as heavy | 0.25 / 0.37 / 0.51 |

The first and third push the bet over its stop rule.

## Design (26 December 2026, before the sum)

**Decision it informs.** The factory bet stops below 0.5 kg of machinery per kg of factory a year; we assume 0.66 (0.34-1.25).

**Quantity.** Tonnes of machine standing per tonne of finished machinery a year, summed over the steps from ore to a running machine; its inverse is the output. Each step has one real machine or plant with weight and output from a data sheet or a plant description. Where none is found the line says "assumed".

**Equal terms.** Machines run 85% of the time. Scrap goes back to the furnace. Mass flow per tonne of finished machine is written per line. Earth machines at Earth's weight; the space part (power, radiators, no air) is a separate block.

**What counts as what.** Middle below 0.5: the bet stops at its own rule. Middle above 0.75: it may go beyond 40 on paper. The list counts as a list only if at least half of the mass standing has a source; otherwise it is still an assumption.

**Hand calculation.** Machining decides: a 3.5 t mill removes perhaps 5 kg an hour, 37 t a year. With 0.4 kg of chips per kg and 4 machines around it per spindle: 0.15 t per t. Refining 0.25, casting and rolling 0.1, robots and assembly 0.2, electronics imported, power 0.05, building frame half on top: 1.1 t per t a year, output 0.9.

Hand calculation 0.9, run 0.74: refining came out twice as heavy, machining lighter. Another seed gives 0.74. Refining and power use the same sources as A-015, so the agreement with 0.66 is only partly independent.

Also used: average weight of 60 machine tools on sale 6.6 t (Procedia CIRP 2025, opened); average of the EuP Lot 5 study nearly 25 t, more than half of it cast iron (opened).

## Files

`publications/scripts/machine_list_model.py`, `run_sixth_batch.py`, `tests/test_sixth_batch.py`; `results.json`.
