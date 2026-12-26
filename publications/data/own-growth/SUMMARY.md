# How fast could industry copy itself, if it did nothing else? (A-053; rq-2-38, rq-2-34)

**Answer.** US industry, if it made nothing but its own machines, could double in about **2.0 years (1.7-2.5)** with robots in place of people, and in **2.6 (2.3-3.2)** with its buildings as well. So a doubling in about two years
does not contradict real industry, on Earth, with air, roads, ore and power lines at hand. It is not a measurement: no industry has done it, and robots that replace all people are assumed. For space it is a best case, not a forecast.
Our factory model (a copy in 19 months at 90% effort) is a little faster than this Earth figure. That makes the plan optimistic.

Screening study, one author, no outside reader. Ranges are P10-P50-P90 of the assumed inputs, not a probability.

| Case (tables of 2017) | Machines standing per dollar of new machines a year | New machines a year per machine standing | Doubling, years |
|---|---|---|---|
| 1. Machine makers only, all parts bought, people free | 0.39 / 0.46 / 0.54 | 1.9 / 2.2 / 2.6 | 0.7 / 0.9 / 1.0 |
| 2. Whole chain of suppliers, people free | 0.84 / 0.99 / 1.15 | 0.87 / 1.01 / 1.19 | 1.2 / 1.4 / 1.6 |
| **3. Whole chain, robots for people** | 1.35 / 1.63 / 2.05 | 0.49 / 0.61 / 0.74 | **1.7 / 2.0 / 2.5** |
| 4. The same with buildings | 1.94 / 2.22 / 2.64 | 0.38 / 0.45 / 0.52 | 2.3 / 2.6 / 3.2 |

- **Leaving out the suppliers more than halves the time.** Case 1 is the figure one gets by looking at one factory, and it misleads.
- **Robots decide the answer.** At 1 dollar of robots per dollar of wages a year the time is 1.8 years, at 5 dollars 4.3, at 10 dollars 9.0. Nobody knows this number. (The base with middle values gives 1.8; the median of all draws is 2.0.)
- **There is room for a factor 2.8.** If everything in space needs 2.8 times as many machines as on Earth, the doubling takes 5 years. At four times it takes 8.3.
- **Electronics is the largest single part** (18% of the machines in the chain), then vehicles (14%), machinery itself (8%), wholesale trade (8%) and metals (5%). A factory that imports its chips leaves out the largest part, but not most of it.
- The result hardly depends on the year: 1.7 to 2.0 years with the tables of 1997 to 2023.
- In reality US firms bought machines worth 8% of their standing machines in 2017. Most machines make other things.

**Against the criteria set before the run.** Cases 3 and 4 stay below 5 years in every draw: the premise is possible for an Earth industry. Whether case 3 is below 2 years is a coin toss (median 2.00): our 0.66 kg per kg a year stands at the fast edge.
The stop rule of the factory bet is 0.5 kg per kg a year. The nearest figure here is 0.61 without buildings and 0.45 with them, so **the bet runs close to its own stop rule even with Earth's industry behind it**.

**What it does not say.** Dollars are not kilograms: 0.61 dollar per dollar equals 0.61 kg per kg only if new and standing machines cost the same per kg. The doubling time does not have this problem, since a rate has no unit, but it still takes prices for quantities.

**Attacks on case 3** (middle values: 1.83 years)

| Change | Doubling, years |
|---|---|
| Net stock instead of gross | 1.4 |
| Machines make twice as much, round the clock | 1.1 |
| No delay / three years of delay | 1.2 / 2.8 |
| Everything needs twice / four times the machines | 3.5 / 8.3 |
| Only a third of the output goes into growth | 5.5 |
| Buildings, twice the machines, two years of delay | 5.8 |

**Checks.** (1) Value added along the chain comes back to one dollar within 3%. (2) A simulation with delay and wear grows at the solved rate within 1%. (3) Case 4 solved again with machines and buildings as two goods: 2.35 years against 2.42.
(4) Other seed and twice the draws: the same to 0.03 years. (5) Net stock in the extract adds up to the national total, $6.77 trillion. The hand calculation was 1.0, 1.5 and 1.9 years for cases 2 to 4; the run gives 1.4, 2.0 and 2.6. I had put the machine stock per dollar too low.

**Weights of real plants: not found.** The first plan for A-053 was the weight and yearly tonnage of a machine tool builder, a foundry and a steel works. One more search gave unit counts and dollars, no weights. That needs letters to plants or a visit, not more searching.

**Earlier work.** Von Neumann's growth model and Leontief's dynamic model ask the same question. A US report applied it to the tables of 1919-1947 (DTIC AD0631943; found, could not be opened), and Campisi and others to Italy 1985 (seen in a search result only).
**Corrected the same day (A-054): it has been done with robots for labour,** by djbinder in May 2026, in more detail (`research/rq-2-38-prior-work/`). With robot costs from real systems the figure for case 3 becomes 1.8 years (1.6-2.2), see `../robots-per-job/`.

## Design (26 December 2026, written before the first run)

**Decision it informs.** The project assumes that factories double in about two years. A review found no measured mass of equipment per mass of equipment made. Without a number the factory bet and every growth figure hang in the air.

**Idea.** A growth rate has no unit. If one dollar of new machines needs K dollars of machines standing for a year, everywhere in the chain (mines, steel, castings, chips, power, transport), then an industry that makes only machines grows by 1/K a year
less wear. No weights are needed. This is the growth rate of von Neumann (1937) and Leontief, asked of real tables. Official US tables give all of it: who buys what from whom, and which machines stand in each industry.

**Quantity.** K in years, for the mix of equipment that US firms buy, 1997-2023. Then the doubling time T from (g + d) exp(g L) K = 1, with wear d and delay L.

**Cases, each harder than the one before.**
1. Only the machinery makers' own machines: a factory that buys all its parts. The figure that misleads.
2. All machines in the whole chain. Labour free.
3. With robots in place of people: assumed 0.5 / 1 / 3 dollars of robot standing for each dollar of wages a year.
4. With buildings as well.

**Equal terms.** Imports count as if made at home. Machines counted new for old (gross stock), because an old machine works as well as it is paid off; net stock as a check.

**What counts as what.**
- T above 5 years in case 3 or 4 (middle): even an Earth industry that does nothing else is too slow. The two-year premise falls.
- T below 5 years: the premise is possible for an Earth industry in full. It then says nothing yet about space: closure, no people, no air, new processes.
- T in case 3 below 2 years: our 0.66 kg per kg a year is not out of line with real industry.

**Hand calculation.** One dollar of machines takes about 2.2 dollars of output along the chain. Machines stand at about 0.17 dollars net per dollar of output, 0.3 gross. K = 0.65 years. Robots add the wages in the chain, about 0.55: K = 1.2.
Buildings add about 0.4: 1.6. With d = 0.07 and L = 1 year: T about 1.0, 1.5 and 1.9 years.

**Left out, and its direction.** Design, software and training (optimistic). Running plants round the clock (pessimistic, US plants run about three quarters of capacity and often one or two shifts). Space (optimistic).
Prices stand in for quantities: a sector with high margins looks more productive than it is.

## Files

`publications/scripts/own_growth_tables.py` (makes `bea-extract.json.gz` from the BEA workbooks, downloaded 26 December 2026), `own_growth_model.py`, `run_own_growth.py`, `tests/test_own_growth.py`; results in `results.json`.
Sources: US Bureau of Economic Analysis, use and make tables after redefinitions 1997-2023 (71 industries); fixed assets, current-cost net stock and investment by industry and asset. Public domain.
The stock is the sum of purchases over 10 to 20 years at the prices of their time. Machines of the state have no table and get the average.

## Site updates needed

rq-2-38 (the pace now has an Earth yardstick), rq-2-34 (the stop rule and this yardstick are close).
