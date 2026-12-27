# How many factories fit at a lunar pole? (A-071; rq-2-34, rq-1-44)

**Answer.** **Room for about 30 factories (18 to 53) with towers of up to 100 m, not for 40 and certainly not for 320.** Light is what runs out; ore and ground do not.
The first five fit easily, so the pole stays a good start. The growth after that needs another place, and the dark plains of the Moon (the mare) are the nearest: there a factory that simply stops at night copies nearly as fast.

Screening study, one author, no outside reader. The light comes from one published study of the south pole.

| Highest towers | Lit at least | Factories of 2,400 t, P10-P50-P90 | Room for 40 | Room for 320 |
|---|---|---|---|---|
| 20 m | 70% of the time | 2 - **4** - 6 | 0% | 0% |
| **100 m** | **70%** | 18 - **31** - 53 | **27%** | 0% |
| 100 m | 80% | 9 - 16 - 27 | 1% | 0% |
| 100 m | 90% | 4 - 6 - 11 | 0% | 0% |
| 500 m | 70% | 138 - 239 - 409 | 100% | 24% |
| 1,000 m | 70% | 331 - 568 - 963 | 100% | 91% |

A factory needs 8.0 MW on average (5.6-11.4) and digs 39,000 t of rock a year.

**Against the rule set beforehand** (fewer than 40 at 100 m: the bet needs another place): **met in 73% of draws.**

| Where the rest could stand | kg of machinery per kg a year | |
|---|---|---|
| Pole, arrays | 0.64 (0.48-0.86) | full at about 30 |
| Pole, towers three times as heavy as their panels | 0.53 | the price of height |
| Pole, reactors | 0.47 | |
| **Mare, stands still at night** | **0.58** (0.45-0.75) | nothing new to import; 14 days of cold not examined |
| Mare, power line around the Moon | 0.63 | 5,000 km of line there and back, made on site |
| Mare, reactors | 0.71 | some 580 t of reactor per factory; from Earth that is a quarter of the factory |

**What follows**
- **Even five factories need towers above 20 m**: 20 m feeds four.
- **Ore is no limit.** Forty factories dig up about 5 km2 in ten years, 2 m deep.
- **The north pole is not counted.** It would add some, how much we did not look up.

| What could make this wrong | |
|---|---|
| The paper calls its figures rough, upper limits; it has panels along every lit ridge | we take 30-90% of the ridges (assumed) |
| Its cells give 15% | drawn from 10% (made there) to 28% (from Earth) |
| Dark hours of lit places are not taken off in the paper | we take them off |
| A mast of 100 m carries panels at little weight | assumed. Not designed |
| Others want the same ridges | only in the share we take |

By hand: 20 MW per factory and 5 to 25 factories. Run: 8 MW and 31. Power per tonne was guessed three times too high.

**Source.** [Ross, Ruppert, Glaeser and Elvis 2021](https://arxiv.org/abs/2102.11766), full text opened, table 3. Towers of 100 m, light over 70%: 458 MW (352-565). Its upper limit follows from its own ridge length to within 5% (test).

## Design (27 December 2026, before the first run)

Known beforehand, from memory and not opened: a study by Ross and others counts the solar power that towers of different heights can catch near the south pole. I remember megawatts for low towers and gigawatts only for towers of many hundred metres.

**Decision it informs.** The first factory stands at a lunar pole since A-068. The bet goes up to 40 factories, then 320, at about five sites.

**Method.** Power is the scarce thing: a place in near-constant light. (1) Power a factory of 2,400 t needs, from the machine list. (2) Power that can be caught at the poles by height of tower, from published counts on measured terrain. (3) Number of factories, for low, middle and tall towers. (4) Weight of the towers and of cables. (5) Ore: rock dug per factory against the ground around it.
If the light runs out: reactors, or power lines to panels further off, with the weights of A-061.

**Quantity.** Factories per pole, by height of tower; share of draws with room for 40 and for 320; kg per kg a year when the rest runs on reactors.

**Criterion, set in the roadmap.** Fewer than 40 fit: the bet of up to 320 needs another place. Judged at towers of up to 100 m, which is about what a mast without a building can be on the Moon (assumed).

**By hand.** One factory makes about 1,500 t of machinery a year. At 20 to 30 GJ per t of metal and more for rock, 10 to 20 kW per t a year: about 20 MW. Forty need 0.8 GW, 320 need 6 GW. If 100 m towers catch some hundred MW, 5 to 25 factories fit.

## Files

`publications/scripts/pole_import_model.py`, `run_eleventh_batch.py room`, `tests/test_eleventh_batch.py`; `results.json`.
