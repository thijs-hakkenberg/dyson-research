# Can a factory stop for the lunar night? (A-074; rq-2-34)

> **27 December 2026 (A-079):** closed furnaces need about 40% of their working power, not the 10% assumed here. With molten rock the factory reaches 76% of the pole, not 86%, and needs 3,500 to 4,000 t of rock; with a small reactor (1.2-1.4 MW) 87%.

**Answer.** **Yes, if its furnaces stay hot.** Kept hot by heat stored in molten rock, a factory on the plains of the Moon copies at 0.55 kg per kg a year, 86% of one at the pole.
If the furnaces freeze, everything hangs on how fast they can be melted again. Up to about a week still works; from nine or ten days more than half the output is gone. On Earth a frozen line of aluminium cells took 44 days.

Screening study, one author, no outside reader. The power needed to hold a closed furnace is assumed, not measured.

| Way through 14.8 days of dark | kg per kg a year, P10-P50-P90 | Against the pole | Added per factory |
|---|---|---|---|
| Lunar pole, for comparison | 0.48 - 0.64 - 0.86 | | |
| **Furnaces hot, heat from molten rock** | 0.43 - **0.55** - 0.71 | **86%** | 117 t of vessel, 1,200 t of rock |
| Furnaces hot, small reactor (0.4 MW) | 0.45 - 0.57 - 0.74 | 90% | 27 t |
| Furnaces hot, batteries | 0.36 - 0.46 - 0.59 | 72% | 480 t |
| Furnaces freeze, melted again in 1 to 10 days | 0.37 - 0.50 - 0.66 | 78% | 21 t |
| Power line to a lit place | 0.45 - 0.63 - 0.85 | 98% | in the figure |
| Reactor for everything | 0.53 - 0.71 - 0.94 | 110% | some 580 t of reactor |

| Days to melt the furnaces again | 1 | 3 | 5 | 7 | 8 | 10 |
|---|---|---|---|---|---|---|
| Output against the pole | 87% | 80% | 72% | 62% | 56% | **42%** |

**Against the rule set beforehand** (the best way without line or reactor gives less than half the pole's output): **not met**, in none of the draws. Growth past 30 factories can go to the plains.

**What follows**
- **Holding is safer than freezing.** The small reactor adds only 1% of the factory's weight. It would come from Earth.
- **Not sensitive to the holding power:** at a quarter of the working power instead of a tenth the reactor way still gives 0.57 (0.44-0.73).

| What could make this wrong | |
|---|---|
| Power to hold a closed furnace: 3-25% of its working power | assumed; no source found |
| Vessel for the molten rock: a tenth of its content | assumed. Rock freezes from the wall inward, so getting the heat out is a design of its own |
| Wear from 12 cold spells a year | machines are only kept from the worst cold; no loss of life counted |
| Night of 354 hours in full | right at the equator |

By hand: 1,000 t of batteries, a reactor of 50 t, 0.5 with freezing. Run: 480 t, 27 t, 0.50. The night power was guessed at twice what the draws give.

**Sources.** Search results only: [aluminium cells freeze after 4 to 6 hours, one line back in 44 days with 40% of its cells saved](https://icsoba.org/assets/files/publications/2025/Papers/AL10%20-%20Alba%20Reduction%20Line%201%20Outage%20and%20Recovery.pdf); [NASA study of heat stores of sintered lunar soil](https://ntrs.nasa.gov/citations/20110008831). The heat store is ours, not theirs.

## Design (27 December 2026, before the first run)

Seen before writing this: search results on frozen aluminium cells (after 4 to 6 hours without power cells freeze; one line of cells was back after 44 days, with 40% of the cells saved) and on NASA's heat stores of sintered lunar soil.

**Decision it informs.** The pole has room for about 30 factories (A-071). The next could stand on the mare. A-061 let a factory there stop at night at no cost: 0.58 kg per kg a year against 0.64 at the pole.

**Method.** Four ways through 14.8 days of dark, on the machine list and refinery of A-061: (1) everything freezes and the furnaces are melted again, days lost and linings worn; (2) furnaces are kept hot from batteries; (3) from a small reactor; (4) from heat kept in molten rock. In all of them electronics and gears are kept warm. Compared with a power line to a lit place and a reactor for everything.

**Quantity.** kg of machinery per kg of factory a year; tonnes added per factory of 2,400 t.

**Criterion, set in the roadmap.** More than half the output is lost: growth past 30 factories needs a line, reactors or an asteroid. Judged as: the best way that needs neither gives less than half the pole's output in the middle draw.

**By hand.** Furnaces use some 6 of 8 MW; held at a tenth of that for 354 hours is 210 MWh. In batteries of 0.2 kWh/kg that is 1,000 t: no. In a reactor at 80 kg per kW 50 t: yes. Freezing costs perhaps 3 of 14.8 days for the furnaces: about 0.5.

## Files

`publications/scripts/moon_growth_model.py`, `run_twelfth_batch.py night`, `tests/test_twelfth_batch.py`; `results.json`.
