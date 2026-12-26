# A-049: how many collectors are lost to causes that ignore distance from the Sun?

Questions rq-2-2 (film life) and rq-1-19 (orbit), issue CI-91, item bom-2-1. Literature search and screening model.

## Design (2026-12-26, written after the search and before the code)

**Decision.** Does the swarm orbit stay at about 0.81 AU? The bet needs film wear to end most collectors.

**What would change it.** The share of units lost to causes that ignore distance lies above the flip in a sizable part of the draws
(we call 20% of draws sizable), or 0.81 AU is no longer cheaper than 0.70 AU at the median. Then the orbit is chosen on calm rings and cost with equal film life.

**Quantities.** (1) For one collector at 0.70, 0.81 and 1.0 AU: share of units lost to early failure, to random causes that ignore
distance, to random causes that depend on sunlight, heat or dust, and to film wear. (2) Mean life. (3) Cost per MWh and units built a
year at 0.81 against 0.70 AU, same draws. (4) The share at which the orbits tie. (5) Failure rate that lets film end the life.

**Model.** Three competing risks. Early: a chance to fail at the start. Random: a constant rate, measured near the Earth, split over causes with
their own law of distance. Wear: Weibull around the film life of A-017, without its "steady" part, which this study replaces. Cost uses the
expected discounted output of a unit whose life is random (renewal), in place of one fixed life.

**Equal terms.** Same unit, same draws, same early failures at every distance: a unit is deployed and checked before it leaves.

**Two different shares.** A-017 varied the share of the *wear rate at 0.70 AU* that ignores distance and found a tie near 80%. The plan's
trigger speaks of the share of *units lost*. With wear-out these are not the same number; both are computed.

**Left out, and the direction.** Repair (removes random losses, favours 0.81). Partial loss of output (unknown). Longer trip inwards (favours
0.81). Failures that spread through a whole batch (ignore distance, favours 0.70).

**Hand calculation**
- Film alone lasts 2.3 times as long at 0.81 as at 0.70 AU (A-017 without its steady part), and about 5 times at 1.0.
- Random rate 1% a year, film 20 years at 0.70: lost before the film ends 1 - exp(-0.2) = 18%; at 0.81 with 46 years 37%; at 1.0 with 100 years 63%.
  With 3% early losses: about 21%, 39% and 64%. The share rises with distance because film lasts longer there.
- 80% at 0.70 AU needs a rate of 1.6 / 20 = 8% a year.
- Mean life: 18 against 37 years, ratio 2.0. The tie of 1.11 needs (1 - exp(-2.3x)) / (1 - exp(-x)) = 1.11, so x = 2.2 and a share of 89%:
  a rate of 11% a year with a film of 20 years, or 1% a year with a film of 220 years.
- So the bet should stand unless collectors fail ten times as often as satellites, or film lasts ten times the consensus.
