# How pure must lunar silicon be for solar cells, and what does the purifier weigh? (A-092; rq-0-15, rq-1-45, rq-2-14; CI-110)

**Answer.** **99.99% is not enough. It takes about 99.9999%, and titanium decides.** Cells stand 11 parts per million of iron in the melt, but only 0.11 of titanium. Silicon of 99.99% with the metals of lunar soil holds 6 to 39 parts per million of titanium: 55 to 360 times too much.
**The purifier is no obstacle by weight, but it throws away half of the silicon and takes much power.** The silicon has to be melted and frozen three to four times.

Screening study, one author, no outside reader. No solar cell from lunar silicon of known purity has been published that we could find.

| Melt route: draw off the metal, freeze it slowly, cut off the dirty end, repeat | P10 | P50 | P90 |
|---|---|---|---|
| Times frozen | 3 | 4 | 4 |
| Silicon that is left | 31% | 47% | 61% |
| Weight, t per t of silicon a year, with its power | 1.1 | 1.8 | 3.0 |
| Energy to purify, GJ per t | 170 | 270 | 430 |
| Energy from rock to pure silicon, GJ per t | 390 | 550 | 840 |
| *Fluorine route, weight only* | *0.4* | *0.6* | *1.1* |

**Against the rules set beforehand**

| Rule | Limit | Found | |
|---|---|---|---|
| Weight of the purifier | 6 t per t | 1.8; over 6 in 0.2% of draws | stays |
| Energy of the purifier | 600 GJ per t | 270; over 600 in 2% | stays |
| 99.99% refused if titanium is over its limit | 0.11 ppm | 6 to 39 | **refused** |

**What follows**
- **Every parts list that asks for 99.99% silicon should ask for "titanium under 0.1 parts per million".** One figure for the total says little: the same total can be good or useless, depending on the metal.
- **The energy for cells in A-076 is probably too low.** Its 600 GJ per t was meant for the whole cell plant; the silicon alone takes 550. The advice there, cells last or never, gets firmer.
- **Drawing off in the right order is worth a pass.** In NASA's test the iron came off first and the titanium last. Without titanium three passes do, and 56% is left.
- **The fluorine route looks lighter,** but it needs fluorine from Earth and a closed loop. Its weight comes from a flow sheet.

| What could make this wrong | |
|---|---|
| The start: one test of 12 hours with imitation soil | composition of the soil, not of the metal, was measured; titanium in the silicon is worked out from that |
| Limits measured on ordinary cells of 2010, one metal at a time | thin film may stand more or less; not looked at. Better cells stand less: a factor of 1 to 10 is in the draws |
| 93 to 99% removed per freezing | search summaries of three papers, for silicon that was cleaner at the start |
| Boron and phosphorus | not counted. Phosphorus came off with the iron in the test and boils off in vacuum; boron does neither |
| Weight and cycle of the furnace; energy to free the silicon | assumed |

By hand: 4N refused, 3 to 5 passes, 33 to 51% left, about 1 t per t, 400 GJ per t. Run: 4 passes, 47%, 1.8 with power, 270.
**Second method:** the same atom balance with calcium instead of aluminium as the yardstick gives 13% less titanium; the passes counted one by one give three for the middle of the inputs.

## Design (28 December 2026, before the first run)

Seen before writing this: the sources listed under "Inputs". No model was run.

**Decision it informs.** Whether the parts lists may count on silicon of 99.99% (4N), and whether the plant for solar cells in the growth study (A-076: 2 / 6 / 20 t per t of cells a year, 200 / 600 / 2,000 GJ per t) has room for the purifier.

**What would change the plan.** The purifier alone weighs more than 6 t per t of cell silicon a year, or takes more than 600 GJ per t, in the middle of the draws: then the line for cells in A-076 is too low. Or no route reaches the limits in half of the draws: then cells from lunar silicon leave the plan.

**Method.** The limits per metal come from cell tests in which one metal was added to the silicon. The start is the metal that electrolysis of molten soil leaves behind. Two routes from there:
1. *Melt route:* draw off the iron first, then the silicon; freeze it slowly from one end and cut off the dirty end; repeat until every metal is under its limit. Phosphorus boils off in vacuum.
2. *Fluorine route:* turn the soil into gases and distil the silicon gas.

Count the passes, the share of silicon that survives, the energy and the weight of the furnaces.

**Inputs.** Limits in the melt from which the last ingot is grown, for a loss of about 2%: iron 11, chromium 8, titanium **0.11**, nickel 13, copper 8 parts per million by weight (Coletti and others 2011, full text). Removal per slow freezing: 93 to 99% for iron and titanium (three papers, search summaries). In theory it is over 99.99%. Electrolysis test on imitation highland soil (NASA, full text): iron comes off first, then silicon, titanium last. Fluorine plant: 16 kg per kg of soil a day, 0.21 kg silicon per kg of soil (Maharaj and others 2020, search summary). Freezing furnace: 800 kg a load (search summary), its weight and cycle assumed.

**By hand.** From the change of the soil in NASA's 12-hour run some 1.7 atoms of titanium come off per 100 of silicon: 3% by weight, 30,000 parts per million. To reach 0.11 it must go down 270,000 times. At 98.5% per pass that is a factor of 67: three passes. At 93% a factor of 14: five passes. At 80% yield each, 33 to 51% of the silicon is left. A furnace of 15 t with 800 kg in 60 hours makes about 100 t a year: 0.15 t per t and pass, some 1 t per t for all passes with the losses. Fluorine: 16 / (0.21 x 365) = 0.21 t per t. Energy: some 5 passes of 10 kWh/kg over a yield of 40% is about 100 kWh/kg or 0.4 GJ/kg, 400 GJ per t with little to spare under 600. So: 4N is not enough because of titanium, the weight fits, the energy is close.

**Criterion for 4N.** It is refused if silicon with 100 parts per million of metal in the proportions of the soil is over the limit for titanium.

## Sources

Read in full: [Coletti and others 2011](https://dx.doi.org/10.1002/adfm.201000849) (limits, table 3, from the Konstanz archive); [NASA 20250004626](https://ntrs.nasa.gov/citations/20250004626) (electrolysis of imitation soil, table 3); [Forniés and others 2021](https://arxiv.org/abs/2101.08019) (99.9999%, 25 against 85 kWh per kg). Read in part: [Landis 2005](https://ntrs.nasa.gov/citations/20060004126) (fluorine route); [Hopkins, Westinghouse](https://ntrs.nasa.gov/citations/19860010264).
Search summaries only: removal of [98.55 and 98.86%](https://www.sciencedirect.com/science/article/abs/pii/S0042207X24004147) and [92.9%](https://link.springer.com/article/10.1007/s42243-023-00925-5); Maharaj and others 2020 (fluorine plant); furnace of [800 kg](https://ecm-greentech.com/portfolio/pv600-directional-solidification-furnace-g6/) and 8.2 kWh per kg (a maker's page).

## Files

`publications/scripts/silicon_purity_model.py`, `tests/test_silicon_purity.py`; `results.json`.
