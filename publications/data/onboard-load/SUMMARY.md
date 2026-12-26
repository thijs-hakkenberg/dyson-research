# A-048: are arrays with computers on board, near the Earth, worth a phase?

Questions rq-1-11 (end use) and rq-2-37 (routes), issues CI-83 and CI-84, item bom-2-1. Screening model.

## Design (2026-12-26, after the literature search and before the code)

**Decision it informs.** Phase 2 has a number of collectors and no user (CI-83). The only terawatt candidate is an array with computers on board. Is that a purpose
for Phase 2, and does it lead to the swarm?

**Quantity.** Cost per W of computing load kept working for a year ($ per W-year), with and without the computers. The version with computers decides, because in
orbit a broken computer stays broken: leaving the computers out hides that loss. Per W-year of the *same* computers is also per unit of computing.

**What counts as what, fixed before any run.** Hardware at mature prices, ground at 2035 costs, year of comparison 2040, both sides 5% real, same computers, same computer life.
Ground reference: a new data centre with its own firm solar, wind and storage in a sunny country, so no wait for a grid.

- **"No":** space is cheaper in fewer than half of the draws even at **$20 per kg** to low orbit, the lowest price for 2040 that any source we opened expects as its middle case. Then Phase 2 has no goal near the Earth.
- **"Yes":** space is cheaper in at least half of the draws at **$150 per kg**, a middle forecast for 2040. Then Phase 2 gets a purpose.
- **In between:** open; give the break-even and what would settle it.
- A result that turns only with a seller's own figures is "no, unless", with the figure named.
- The verdict must hold for the reference. Other ground cases (grid, gas on site, dear building) are reported beside it and do not replace it.

**Launch price to low orbit that sources expect, $ per kg** (low / middle / high): 2026 1,400 / 1,600 / 3,250; 2030 400 / 750 / 1,600; 2035 100 / 200 / 700; 2040 24 / 150 / 300. The slowest published path is ~970 in 2040.

**Equal terms.** Same draws, computers, computer life, interest and year. Both sides pay interest while building. Ground replaces broken computers and pays for them; space loses them
together with their share of array and radiator. The array is made no larger than the surviving computers need.

**Left out, and the direction.** For space: insurance beyond early losses, development, disposal, soot, slower computers because of cooler or hotter chips, limits of the links (all against space).
For the ground: politics and local resistance, water limits (against ground). Training of large models, which needs fast links between satellites, is taken to work as well as on the ground (favours space).

**Hand calculation, $ per W-year, launch at $150.**
- Ground: building 11.4 x 0.096 = 1.1; power 1.14 x 8.77 x $66/MWh = 0.66; upkeep, tax, land and water 0.32; together **2.1**. Computers 26 x 0.231 = 6.0, replacements 0.9. Total **9.0**.
- Space, kg per kW: array 5, radiator 6.5 (330 K, two sides, about 890 W/m2, 5 kg/m2), shield 2, bus and structure 4, computer boards 5: about **22**. Bought hardware 17.6 x $700 = $12/W, launch 3.4.
  With 5% lost early 16.5 x 0.231 = 3.8, operations 0.2, computers 6.3: 10.3. Divided by what still works (0.83): **12.4**.
- So space should cost about 1.4 times as much at $150 and 1.3 times at $20. With a seller's figures (13 kg/kW, $300/kg) it is about a tie. The hardware, not the launch, should decide. The answer can go either way.
