# A-048: are arrays with computers on board, near the Earth, worth a phase?

Questions rq-1-11 (end use) and rq-2-37 (routes), issues CI-83 and CI-84, item bom-2-1. Screening model.

## Short answer (2026-12-26)

**No, by the criterion fixed before the runs.** Computing in orbit costs 1.4 times as much as the same computers in a ground data centre with its own firm solar, wind and storage
(1.2-1.7, P10-P90) even at **$20 per kg** to low orbit, the lowest middle forecast we found for 2040. At the more usual forecast of $150 it is 1.5 times (1.3-1.8). Space is cheaper in 0.01% and 0% of draws.

- **There is no break-even launch price** at our hardware prices. In 99.97% of draws even free launch is not enough.
- **Launch is not what decides.** The price per kilogram of the satellite does, then computers that break and stay broken.
- **Without the computers** in the count, space is 2.0 times as dear at $20 (1.3-3.3) and 2.6 times at $150 (1.8-3.9).
- **No, unless the seller is right.** Space ties at about $125 per kg to orbit (40-217) if a satellite weighs 13.3 kg/kW, as SpaceX claims, *and* costs $300 per kg, *and* loses few computers. None of the three has been shown.
- **It is a side road.** It shares cheap launch and part of the film work with the swarm, but not the orbit, the size, the laser or the robots.

So Phase 2 gets no goal near the Earth from this machine. This does not show that nobody will build it: companies may, for speed or strategy.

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

---

*Written after the runs. The design above is unchanged.*

## Results

P10 / **P50** / P90, 20,000 draws, the same for both sides. $ per W of computing kept working for a year. Ground: 2035 costs.

| | Ground | Orbit at $20/kg | Orbit at $150/kg |
|---|---|---|---|
| Building, or satellite | 1.0 / **1.2** / 1.4 | 2.4 / **4.0** / 6.6 | the same |
| Launch | - | 0.1 / **0.2** / 0.2 | 1.1 / **1.4** / 1.7 |
| Firm power | 0.5 / **0.7** / 0.9 | in the satellite | in the satellite |
| Upkeep, tax, land, water; or control and links | 0.3 / **0.3** / 0.4 | 0.1 / **0.3** / 0.5 | the same |
| **Without computers** | 2.0 / **2.2** / 2.5 | 2.8 / **4.5** / 7.1 | 3.9 / **5.7** / 8.4 |
| Computers, with losses or replacements | 6.1 / **7.2** / 8.4 | 7.2 / **8.5** / 9.9 | the same |
| **Total** | 8.3 / **9.4** / 10.6 | 10.8 / **13.1** / 16.1 | 11.9 / **14.3** / 17.4 |

Per unit of computing the ratios are the same, since both sides run the same computers.

**The satellite** weighs 23 kg per kW of computing (19-28): array 5.6, radiator 5.9, computers 4.8, bus 4.2, shield 1.8. JPL finds 34-59, SpaceX claims 13.3. It needs 4.7 m2 of array and 1.3 m2 of radiator per kW.
At 330 K a panel sheds 910 W/m2 (714-1,140). Over five years an orbit set delivers 77% (72-81) of what the same computers would deliver without loss.

### Main axis: launch price

| $ per kg to low orbit | 0 | 20 | 50 | 100 | 150 | 200 | 400 | 1,600 |
|---|---|---|---|---|---|---|---|---|
| Orbit / ground | 1.36 | 1.38 | 1.41 | 1.46 | 1.51 | 1.56 | 1.75 | 2.9 |
| the same without computers | 2.0 | 2.0 | 2.2 | 2.4 | 2.6 | 2.8 | 3.6 | 8.6 |
| Orbit cheaper | 0.03% | 0.01% | 0.01% | 0% | 0% | 0% | 0% | 0% |

| Year | Launch, $ per kg | Hardware price | Orbit / ground |
|---|---|---|---|
| 2026 | 1,880 (1,560-2,540) | today | 3.8 (3.0-5.0) |
| 2030 | 770 (540-1,160) | today | 2.8 (2.2-3.9) |
| 2035 | 230 (145-430) | mature | 1.6 (1.4-2.0) |
| 2040 | 110 (48-200) | mature | 1.5 (1.3-1.8) |

**The plan names no launch price for any date.** Its studies use $400 to low orbit (100-1,000). At $400 orbit costs 1.75 times the ground. Phase 1 ends in programme year 30.5. If the programme starts about now (assumed), Phase 2 comes after 2050 and the 2040 row is the nearest forecast.
Both stages of Starship were recovered for the first time on 21 December 2026; the ship has not flown twice, and no price is published.

### Second axis: price of flight hardware

Rank correlation with the ratio: hardware price 0.76, launch 0.29, array mass 0.22, bus 0.21, radiator 0.19, lost satellites 0.18. Share of draws in which orbit is cheaper, at our mass:

| Hardware, $ per kg | launch $0 | $20 | $50 | $100 | $150 |
|---|---|---|---|---|---|
| 50 | 75% | 61% | 38% | 11% | 2% |
| 100 | 52% | 36% | 18% | 4% | 0.5% |
| 200 | 12% | 6% | 2% | 0.3% | 0% |
| 300 | 1% | 0.5% | 0.2% | 0% | 0% |
| 700 (our mode) | 0% | 0% | 0% | 0% | 0% |

- **To tie, everything in orbit may cost $81 per kg (2-161), launch included.** If nothing were ever lost it would be $440 (330-580). Starlink, the only satellite built in thousands, is put at about $800-1,100 by analysts.
- **Why others find parity.** Forethought puts it near $100 per kg to orbit. It prices arrays at $68-89 per kg. With $90 for all hardware and launch at $100 our formula gives $8.7 per W over five years, near its 9.4, against 11.0 for the ground.
- SemiAnalysis finds 4.4 times the ground for 2026; on its terms we get 4.0 (3.2-5.2). It expects parity about 2040, in a paid model we could not read.

## Which orbit, and how much fits

At $150 per kg:

| Orbit | Sunlight | Delay, there and back | kg/kW | Cost against 600 km | Room |
|---|---|---|---|---|---|
| Dawn-dusk, 600 km | 95.5%, shadow up to 21 min | 4 ms | 23 | 1 | **5-40 GW** at 600-850 km |
| Dawn-dusk, 1,400 km and up | 100% | 9 ms | 29 | 1.06 (1.03-1.11) | 20-110 GW to 2,000 km; debris there not studied here |
| Geostationary | 99.1%, up to 69 min | 0.24 s | 31 | 1.16 (1.11-1.22) | 4 GW at today's 0.1 degree with 1 MW each; 265 GW with 10 MW every 10 km |
| Sun-Earth L1 | 100% | 10 s | 27 | 1.08 (1.04-1.12) | no practical limit; delay rules out live use |

- **The good low orbit fills at roughly 5-40 GW**: rings 5 km apart with a satellite of 120 kW every 50 km, or 2 km and 25 km with 175 kW (45,000 to 225,000 satellites). One analyst says 1-10 GW. The spacing is **assumed**; nobody has flown such a fleet.
- **Debris says about the same.** A preprint finds chains of fragments possible from 5-51 GW at 850 km and from 1.5-16 GW at 1,000 km if both twilight planes are used, and 11-26 broken satellites in 15 years for a 20 GW fleet.
- Radiation at 550-600 km is mild (0.75 krad in five years behind 10 mm). Extra glass, shield and price for the other orbits are partly assumed, so their order after the first is weak.

## Other loads on board

| Load | Source | Size | Worth an array of its own? |
|---|---|---|---|
| Splitting water into propellant | NASA 2001; lunar study 2018 | 0.7 MW for 500 t a year; 2 MW on the Moon | no: 1 GW would make 700,000 t a year. The water must be launched too |
| Crystals and chips | press only | no power given; kilograms come back | not found |
| Processing of ore or metal near the Earth, other bulk loads | none found | - | not found |

**None of the size of a phase was found.**

## Does it lead toward the swarm?

| Part | Shared? | Why |
|---|---|---|
| Cheap heavy launch | yes | but others drive it |
| Film | in part | flight arrays weigh ~1.2-2.2 kg/m2, live 5 years and fold small; the swarm wants ~0.3 kg/m2 for decades. Film is 11% (7-16) of the cost of this machine |
| Factories | in part | cell and film lines; not laser sheets |
| Robots | no | the case rests on *no* repair |
| Control | little | avoiding traffic in Earth orbit, not holding a flat ring with sunlight |
| Laser | little | data links of watts, not beams of megawatts |
| Unit | no | ~800 m2 against 50,000 m2 |
| 0.81 AU | no | computing gains 0.6% there and loses more on the trip (A-040) |
| Radiators | no | collectors have none |

**A side road.** The entries are our judgement, from the parts lists.

**At what demand is a phase of its own justified?** On cost at expected prices: at none. Every GW loses $4.8B a year at $150 per kg (2.9-7.6). Only if the seller's figures hold:

- **About 5 GW** kept running earns back a programme of $25B (assumed size) in 15 years, at $20 per kg to orbit and $300 per kg of hardware.
- **About 10 GW** (9-12) uses as much film as Phase 1's 1,000 collectors. Below that it teaches the swarm little. Film for 100,000 collectors would mean 1,060 GW, ten times all data centres of 2030 (108 GW).
- **The ceiling comes early.** The best orbit holds 5-40 GW. The 69 Starship flights a year now cleared keep up 1.5 GW (1.2-1.8); 100 GW needs 4,700 a year.

So the mark is **10 GW**, after the cost mark below is passed, and not before.

## Attacks

Orbit / ground, median, and share of draws in which orbit is cheaper.

| Changed | at $20 | at $150 |
|---|---|---|
| nothing | 1.38, 0% | 1.51, 0% |
| ground on the grid / burning gas on site | 1.34, 0% / 1.28, 1% | 1.46 / 1.39, 0% |
| ground building twice as dear | 1.23, 3% | 1.34, 0% |
| building twice as dear and gas | 1.15, 12% | 1.25, 2% |
| computers live 3 years / 10 years | 1.46 / 1.31, 1% | 1.59 / 1.42 |
| computers at $5 per W | 1.71, 1% | 2.04 |
| money at 10% / 15% in space and 10% on the ground | 1.34 / 1.53 | 1.46 / 1.67 |
| computers fail on the ground only | 1.22, 4% | 1.34, 0% |
| nothing is ever lost in space | 1.07, 28% | 1.18, 8% |
| hot, light radiator / the project's film | 1.28 / 1.28, 0% | 1.39 / 1.38 |
| hardware at $100 per kg | 1.02, 36% | 1.14, 0.5% |
| **hardware at $50 per kg** | **0.99, 61%** | 1.11, 2% |
| seller's mass, 13.3 kg/kW | 1.19, 1% | 1.26, 0% |
| seller's mass, $300 per kg | 1.05, 13% | 1.13, 0.5% |
| **seller's mass, $100 per kg** | **0.98, 64%** | 1.05, 14% |
| **seller's mass, $300, few losses** | **0.95, 94%** | 1.01, 36% |
| **the same, against gas on site** | **0.87, 100%** | **0.93, 98%** |
| JPL's mass, 40 kg/kW | 1.70, 0% | 1.92, 0% |

- **One change alone** turns the result only if flight hardware costs about $50 per kg. Several together do, and that is what the sellers assume.
- **Waiting for a grid** does not turn it. Four lost years cost $1.2 per W-year over the life of the building (0.7-1.6), against a gap of 4.8. And a ground plant can skip the queue with its own power, for 0.8 (0.5-1.0) more with gas.
- **How dear the ground must get:** without computers $7.0 per W-year (5.1-9.8) instead of 2.2, or firm power at $525 per MWh (340-800), for orbit to tie at $150 per kg.
- **Other method:** a fleet written out in small time steps gives 0.98 of the formula. The difference is the convention of paying at the end of the year, the same for both sides.
- **Published cases:** JPL's radiator and array areas follow from its inputs (test); with panels that shed heat on both sides ours is half of its mass. Shadow-free height, 1,400 km, agrees with the published figure.
- **Stability:** twice the draws or another seed move the ratio by less than 1%.
- **Against the hand calculation:** 1.5 instead of 1.4. By hand we kept 83% of the work; early losses, radiation stops and shadow leave 77%.

## What decides it, and what is assumed

- **Sourced:** ground costs, computers, array and radiator figures, launch forecasts. Almost all are estimates; measured are GPU stops on the ground, beam tests of chips and waiting times.
- **Hardware price** (280 / 700 / 1,500 $/kg): sourced from analysts and studies, not from a sale. It decides.
- **Assumed:** mass of computers as flown, shield area, split of the bus, satellites lost each year (2%), early losses (5%), extra cost to reach the dawn-dusk orbit, price of replaced computers.
- Independent draws narrow the ranges. The combined attacks show what correlated good luck does.

## Limits

- Screening model. No design of a satellite; no value for speed, politics, security or military use. Development, disposal and soot are left out, all in favour of space.
- Training large models needs links that satellites do not have. Counting it as possible also favours space.
- Ground costs stop at 2035. Dearer building is tested, a real shortage of power plants is not.

## What it changes in the plan: a bet

**Phase 2 gets no goal near the Earth from arrays with their load on board.** Do not plan a phase for them. Phase 2 stays without a named user, and 100,000 units stay behind that condition. If the market proves us wrong, companies will build this
machine without the project; what the project can take from it is cheap launch, film and price data.

**Reconsider when all of these are shown on flown hardware:** a computing satellite in orbit for about **$5 per W (3.8-6.5), launch included**, besides the computers (for example 13.3 kg/kW, $300 per kg, launch at $125); at most 3% of its computers lost a year over two years.
Against a ground that can only burn gas on site, about $8 per W (6.4-9.4) is enough. **Then** a phase needs a buyer for 10 GW.
**First evidence:** the AI1 prototype planned for early 2027 gives mass and power; losses follow a year or two later.

**Handed over:** A-050 (growth from Phase 2) should not count on income or factories from computing near the Earth.

## Proposed issues

1. **The plan has no launch price by date.** Its studies use $400 per kg (100-1,000), also in the trigger for the lunar drivers; forecasts for 2040 are 24-300. At $200 the drivers need seven times the order (material-demand).
2. **Two masses for computing in orbit.** A-040 used 14 kg/kW, a seller's figure; here 23 (19-28). Its conclusion, that the stronger sun saves about 0.6%, only gets firmer.

## Site updates needed

Lines as of `704c240`. Searched in src, static/content, film and SITE-UPDATES.md: "computers on board", "load on board", "terawatt candidate", "data centre/center", "orbital comput", "computing", "A-040", "no user", "100,000".
Existing row **S-03** no longer waits on A-048: there is still no purpose for a new ending. No other row changes. The computing pages of Phase 3a concern another machine and stay.

| file:line | says now | should say | kind |
|---|---|---|---|
| `src/content/research-questions/phase-1/rq-1-11-swarm-power-architecture-end-use.md:76` | "The one terawatt candidate is another machine: arrays with computers on board" | add: 1.4-1.5 times as dear as the ground even at $20-150 per kg to orbit (A-048) | dated update |
| same `:80` | "the array with its load on board gets a study of its own" | the study is done: no phase; bet and trigger | dated update |
| same `:82` | revisit when "computing in orbit passes 10 GW" | add the cost mark: $5 per W in orbit with launch, at most 3% lost a year | dated update |
| same, end | - | new dated section with the table by launch price | edit |
| `src/content/research-questions/phase-2/rq-2-37-earth-power-route.md:109` | computing gains 0.6% from extra sunlight | add: and costs more in orbit than on the ground | dated update |
| same `:124` | "nor on power for others in space" | add: nor on computing near the Earth | dated update |
| `src/lib/explore/CONSENSUS-ISSUES.md:612` (CI-83) | no user found (A-040) | computing on board checked too: dearer than the ground (A-048). Stays open | dated update |
| `src/lib/explore/CONSENSUS-ISSUES.md:615` (CI-84) | Mercury first does not hold | no change from this study | none |
| `src/lib/services/content.ts:216` | 100,000 collectors "once a user for their power is named" | stays right | none |
| `SITE-UPDATES.md:17` (S-03) | waits on A-048 | done: no new ending from this study; text beside the film can be written now | edit |

## Reproduce

```bash
cd publications/scripts && source .venv/bin/activate
python run_onboard_load.py                         # 2 s, writes results.json
pytest tests/test_onboard_load.py -v               # 10 tests, under 1 s
```
Sources: `SOURCES.md`.
