# How pure must lunar silicon be for solar cells, and what does the purifier weigh? (A-092; rq-0-15, rq-1-45, rq-2-14; CI-110)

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
