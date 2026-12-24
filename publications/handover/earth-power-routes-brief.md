# Brief for a power engineer: is space power cheaper than firm solar on the ground?

24 December 2026. A request for a critical check. No knowledge of space or of our project is needed. Two pages.

## Who asks, and why

Project Dyson is a small, open, non-commercial project that studies how large solar collectors in space could be built. All work is public, and all of
it is screening models. One question decides much of the rest: **if the aim is firm electricity on Earth, which route is cheapest?** Nobody
outside the project has checked our comparison. We would rather hear now that it is wrong.

## The options

1. **Geostationary arrays.** Solar panels 36,000 km up, in sunlight over 99% of the year. They send microwaves (5.8 GHz) to a receiving field on the ground, which feeds the grid.
2. **A swarm nearer the Sun.** Panels with twice the sunlight send laser light to a relay in geostationary orbit, which sends microwaves down as above.
3. **Ground solar with batteries**, in the best desert or in other sunny countries.
4. **Wind and solar in northern Europe**, with enough storage or hydrogen turbines for the winter.

## The method

- Every option delivers power to the high-voltage grid at the plant. Long lines are a separate test ($20 per MWh).
- 5% real interest, interest during construction, upkeep, and replacement at the end of life, for all.
- Ground supply is brought to 99% of the hours; the arrays work about 97%. Ground costs are those expected for 2035.
- Each uncertain input is a range. We draw 20,000 sets; one set serves all options. Results are median (10th-90th percentile).

## What we find

| Option | $ per MWh |
|---|---|
| Ground, best desert | 50 (45-56) |
| Ground, sunny countries | 66 (53-81) |
| Northern Europe, winter covered | 128 (94-178) |
| Arrays, built on Earth and launched, mature prices | 270 (170-428) |
| Arrays, if built in space at a price we only assume | 75 (50-114) |
| Swarm, built on Earth and launched | 969 (580-1,630) |

Launched from Earth, arrays almost never win, except now and then against northern winters (4% of draws). They tie with sunny countries if everything in orbit costs about
$3.4 per delivered watt, and with northern Europe at about $8.5. Our middle estimate is $20.

## The inputs that decide

| Input | Range (low / middle / high) | Basis |
|---|---|---|
| Firm solar, sunny sites, 95% of hours, 2025 | $55 / 75 / 113 per MWh | IRENA, May 2026, brought to 5% interest |
| The same, best desert | $54 / 60 / 70 | IRENA; a 1 GW plant in Abu Dhabi (5.2 GW of panels, 19 GWh) |
| Northern Europe, winter covered, 2025 | $75 / 110 / 220 | IEA PVPS 2026: firm power costs 1.32 to 3.72 times plain power; the $55 of plain power is **assumed** |
| From 95% to 99% of hours | 1.15 / 1.35 / 1.6 times | one figure from China; the ends are **assumed** |
| Fall in cost from 2025 to 2035 | solar 40%, northern mix 28% | IRENA projections |
| Receiving field with grid link | $0.4 / 1.7 / 4.1 per W | UK government 2025; a 1 GW Chinese design; NASA 2024 |
| Orbit to grid, share of the electricity kept | 27 / 33 / 38% | designs, few measurements |
| Mass in orbit | 8 / 12 / 16 kg per kW delivered | our model; published designs claim 1.5-9 |
| Price in orbit, Earth-made | $1,200 / 1,740 / 2,430 per kg | studies and analyst estimates |
| Price in orbit, space-made | about $340 per kg | **assumed: no such price exists** |

(The orbit-to-grid, mass and Earth-made price rows are the 10th, 50th and 90th percentile of what the model draws.)

## What we would like checked

1. **Is the comparison fair?** Same product, same grid point, same availability. Is 99% the right yardstick, or should both be valued hour by hour in a real grid?
2. **The ground figures.** Is about $66 per MWh for firm solar in 2035 sound? Which costs are missing: land, connection, curtailment, lines?
3. **Northern winter.** What does firm supply cost there with today's knowledge? This is the only market in which arrays come close, and our weakest ground input.
4. **The receiving field.** 220 km2 for 10 GW, at most 230 W/m2 in the centre, 60-85% conversion. Is $0.4-4 per W reasonable? What would a utility require of a source that can fail all at once at 1-10 GW?
5. **Interest.** We use 5% for all. What would a lender ask for a first plant of this kind? At 10% for space only, the arrays lose further.
6. **What have we overlooked** that would turn the order around?

One sentence per point is already useful. "This question is wrongly put" is a good answer too.

## How to rerun it

You need the project's public `dyson-research` repository, Python 3 and the packages in `publications/scripts/requirements.txt`.

```
cd publications/scripts
python run_earth_power_prices.py -v          # 7 seconds; writes and prints results.json
python -m pytest tests/test_earth_power_prices.py
```

All price ranges stand at the top of `earth_power_prices.py`, one line each with its source; the physics is in `earth_power_options.py`. To test your own number, change a range and run again.
Results and tests of the result: `publications/data/earth-power-prices/SUMMARY.md`. Links to all sources: `SOURCES.md` beside it.
