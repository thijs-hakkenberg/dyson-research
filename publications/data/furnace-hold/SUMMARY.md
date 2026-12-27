# How much power does a closed furnace need? (A-079; rq-2-34)

**Answer.** **About 40% of the working power, four times what we assumed.** Three separate estimates agree: iron furnaces 43% (18-97), the losses in our own refinery 38% (25-50), aluminium cells 30-50%.
A factory on the lunar plains still works. Its output falls from 86% to about 76% of the pole's with heat stored in molten rock. With a small reactor of 1.2 to 1.4 MW it stays at 87%.

Screening study, one author, no outside reader.

| Power to hold, against working power | Heat from molten rock: against the pole | Vessel added | Small reactor: against the pole | Added |
|---|---|---|---|---|
| 10% (3-25), assumed in A-074 | 86% | 117 t | 90% | 27 t |
| **38%, losses of our refinery** | **77%** (67-89) | 350 t | **87%** | 88 t |
| 43%, iron furnaces | 75% (63-88) | 400 t | 86% | 103 t |
| 50% | 73% | 460 t | 86% | 121 t |

**Against the rule set beforehand** (over half the working power: growth past 30 factories needs a line or reactors): **not met in the middle**, but in 10% of draws by the refinery's own losses and 41% by iron furnaces. Even at half the working power no draw falls under half of the pole's output, so the rule was stricter than it had to be.

**What follows**
- **Large cells hold heat better.** In cells of 0.5 t the holding power is over three times that of 20 t.
- **The reactor is now the better way.** The rock store would need some 3,500 to 4,000 t of molten rock per factory.

| What could make this wrong | |
|---|---|
| Size of a cell (0.5-20 t) and time the melt stays in it (6-72 hours) | assumed; they give the wide range |
| Better insulation at night, vacuum around the cell | not counted; would lower it |
| Wear of the lining | not counted |

By hand: a third in small cells, a tenth in one large cell. Run: 38-43%.

**Sources.** [Foundry-Planet](https://foundry-planet.com/d/saving-energy-when-melting-metals-in-induction-furnaces-through-practical-measures-and-by-analyzing-digital-melting-process-data), opened: 60 t channel furnace for iron, 2 million kWh a year (3.8 kW per t); 15 t furnace, 275 kW with the lid closed, 600 kW open. Search results only: aluminium cells lose about half of their energy as heat ([Springer](https://link.springer.com/10.1007/s40553-014-0029-2)); 1.22 V of about 4 V in a cell of 200 kA.

## Design (27 December 2026, before the first run)

Seen before writing this: search results on induction furnaces (a holding furnace for 60 t of iron uses about 2 million kWh a year; melting takes 700 to 1,000 kW per tonne).

**Decision it informs.** A-074 lets a factory on the lunar plains hold its furnaces hot at 3 to 25% of their working power. That was assumed.

**Method.** Three estimates that do not lean on each other. (1) Holding power of real iron furnaces per tonne of melt, scaled to the size of a refinery cell by surface over volume and to its temperature. (2) The heat losses already in our refinery: energy drawn less the energy the chemistry and the melting need. A cell cannot lose more than that at the same temperature. (3) What aluminium cells lose. Then A-074 again with the result.

**Quantity.** Holding power over working power; output on the plains.

**Criterion, set in the roadmap.** More than half the working power: growth past 30 factories needs a line or reactors.

**By hand.** 230 kW for 60 t is 3.8 kW per t. The refinery on the plains melts some 40 t of rock a day. In cells of 1 t: four times the surface per tonne, half as much again for the heat: 23 kW per t, some 900 kW, a third of the working power. In one cell of 40 t: 250 kW, a tenth.

## Files

`publications/scripts/first_step_model.py`, `run_thirteenth_batch.py hold`, `tests/test_thirteenth_batch.py`; `results.json`.
