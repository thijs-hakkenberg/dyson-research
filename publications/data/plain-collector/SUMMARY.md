# A collector without its laser sheet (A-051; rq-2-38, rq-2-34, CI-83, CI-100)

**Answer.** Without the laser sheet a collector weighs **12 t instead of 31**, takes a third less factory time, needs a quarter of the parts from Earth and costs $17M instead of $46M. No bet in force needs the sheet. It should leave the reference design and stay a research item.
A version of common elements only is about 1.5 times as heavy per square metre as the film we assume, just over the limit set before the run. It does not become the reference; it is the version for growth beyond Phase 2.

Screening study, one author, no outside reader. Same draws for both, P10 / P50 / P90.

| Per collector | With sheet | Plain | Share of the sheet |
|---|---|---|---|
| Mass, t | 23 / 31 / 44 | 7.8 / 12 / 18 | 47 / 62 / 75% |
| Factory time, t of machines x years | 43 / 60 / 83 | 28 / 41 / 56 | 22 / 32 / 44% |
| Collectors a year from one factory | 6.8 / 10 / 16 | 10 / 15 / 24 | - |
| From Earth when made in space, t | 9.9 / 14 / 21 | 2.0 / 3.2 / 5.1 | 64 / 77 / 87% |
| First thousand, built on Earth, $B (parts and launch at the prices of the plan; no development) | 28 / 46 / 74 | 9.6 / 17 / 30 | 47 / 62 / 75% |

**Against the criterion.** The sheet takes more than a quarter of mass, factory time and cost (time in more than 80% of draws), and no bet asks for it: power for Earth comes from the ground (rq-2-37), and Phase 2 has no buyer for sent power (rq-1-11).
**What is lost:** a plain collector sends nothing. Whatever uses its power must sit on it. That user is still not named, and leaving out the sheet does not supply one.

**Common elements only** (silicon cell, glass, steel foil, aluminium wires): 0.26 / 0.31 / 0.39 kg/m2 against 0.13 / 0.20 / 0.33 now assumed. Ratio of the medians 1.55, limit 1.5. The collector weighs 17 t (14-21), still about half of one with a sheet. All four thicknesses are assumed.
At 1% of the Sun mass is limited by rock and heat (A-050), and there the 0.20 needs indium and polymer that do not exist in that amount.

**Bet.** The reference collector has no laser sheet. **Reconsider when** one of the triggers of rq-1-11 for sending power is met.

## Launch price per date (A-052)

$ per kg to low orbit, from the forecasts in `../onboard-load/SOURCES.md`. **2030-2040 are forecasts, some by sellers; 2035 high is our own line between two points.**

| | 2026 | 2030 | 2035 | 2040 and later |
|---|---|---|---|---|
| Low | 1,400 | 400 | 100 | 24 |
| **Middle** | **1,600** | **750** | **200** | **150** |
| High | 3,250 | 1,600 | 700 | 300 (slowest path ~970) |

The trigger for lunar mass drivers at each price, by the rule behind the plan's 50,000 t (A-013): tonnes a year, kept up for 15 years, at which lunar stock breaks even in the middle of the draws.

| Price | Break-even, t a year (P10 / P50 / P90) | Middle with ten years of ramp |
|---|---|---|
| 1,600 | 2,000 / 4,000 / 18,000 | 13,000 |
| 1,000 | 3,200 / 7,100 / 56,000 | 36,000 |
| 750 | 4,500 / 11,000 / 140,000 | 71,000 |
| 400 | 11,000 / 50,000 / 1.1 Mt | 560,000 |
| 200 | 50,000 / 360,000 / 20 Mt | 4.5 Mt |
| **150** | 100,000 / **890,000** / - | 18 Mt |
| 100 | 280,000 / 2.8 Mt / - | - |

**What it means.** The plan's trigger of 50,000 t a year belongs to $400 per kg, the price of the years around 2032 on the middle path. Phase 2 comes later. At the middle price of 2040 lunar material needs about 0.9 million tonnes a year. All 100,000 plain collectors together weigh 1.2 million tonnes,
some 33,000 t a year if they are built over 35 years. So **on the middle path the lunar drivers do not come for cost in Phase 2**; only a stall of launch prices near $400 or more, or growth beyond Phase 2, brings them back. Cost is the only reason weighed here.
The mark for parts made in space ($13M of plant per tonne of yearly output) was worked out in Paper 01's own model at its own launch price and was not run again; cheaper launch can only make it harder to reach.

## Design (26 December 2026, written before the first run)

**Decision it informs.** Whether the reference collector keeps a laser sheet that no user before Phase 3 asks for.

**Quantity.** Per collector of 50,000 m2 at 0.81 AU, with and without the sheet, same draws: mass, factory time, tonnes from Earth, launch and hardware cost of the first thousand built on Earth. Then a version of common elements only: silicon cell, glass cover, metal foil.

**What counts as what.** The sheet leaves the reference design if it takes more than a quarter of mass, factory time or cost, and none of the bets in force needs it. It stays if a bet in force needs it. The common version replaces the reference if it is not heavier than the film now assumed (0.20 kg/m2, 0.085-0.50) by more than half.

**Equal terms.** The plain collector delivers its power on board only. It is not compared per watt on Earth, where it delivers nothing.

**Hand calculation.** Sheet 11,310 m2 x 1.9 kg/m2 = 21 t of 36 t: 60%. Factory time 1 of 1.45: 31%. Common version: silicon 20 um 47 g, glass 50 um 125 g, steel foil 10 um 79 g: 250 g/m2.

## Checks

Masses of both models match draw by draw; another seed changes shares by at most 0.4 points. Hand calculation 60%, 31% and 250 g/m2; run 62%, 32% and 314 g/m2 (thicker steel and more wiring in the middle of the ranges).

The table of triggers was first made with another rule (best tenth of draws, with ramp); it was run again with the plan's rule and gives back its 50,000, 350,000 and 7,000 t.

## Files

`publications/scripts/plain_collector_model.py`, `run_plain_collector.py`, `tests/test_plain_collector.py`; `results.json`. Uses `material_demand_model.py` (A-013) and `factory_fleet_model.py` (A-015).

## Site updates needed

rq-2-34, rq-2-38, rq-1-53 (trigger by date), bom-2-1 note, CONSENSUS-ISSUES CI-83, CI-98, CI-100.
