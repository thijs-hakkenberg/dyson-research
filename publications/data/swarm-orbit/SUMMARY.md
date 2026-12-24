# A-037: how far from the Sun should the swarm fly?

Questions rq-1-19 (orbit) and rq-1-13 (heat), issue CI-61. Screening model.

## Design (2026-12-24, written before the code)

**Decision.** Does the reference orbit of the collectors move from 0.70 AU?

**What would change it.** Either of these moves the bet to another distance:
- 0.70 AU needs something we cannot do: a steering effort beyond the thruster, or units that meet Venus;
- another distance is better by 5% or more in cost per MWh in at least two thirds of the draws, and not worse in collectors
  built per year. Collectors per year count because wear sets the number of factories (plan, finding 3).

If neither holds, all distances in the flat part are equal in cost and the calmer orbit is the better bet.

**Compared:** 0.55, 0.60, 0.65, 0.675, 0.70, 0.75 and 0.80 AU. 0.75 and 0.80 lie outside Venus. A fine sweep from 0.55 to 0.80
finds resonances. Beside it: a ring tilted by 5 and 10 degrees and a slightly eccentric ring.

**Quantities**
1. Orbit, 100 years, with Venus, Earth, Jupiter, light pressure and laser recoil: wander in and out, along the ring, closest
   approach to Venus; m/s a year to stay with neighbours and, separately, to keep a fixed place.
2. Film: temperature, efficiency, life relative to 0.70 AU.
3. Output per m2 and per kg, receiver size, share of the time the Sun or Venus blocks the view.
4. Speed change from Earth and between ring and depot; units that fit in one flat sheet at 25 km.
5. Collectors, mass and cost per delivered W, cost per MWh and collectors built per year, against 0.70 AU.

**Equal terms.** The same 20,000 draws, prices, transmitter and ground station at each distance. Life is set at 0.70 AU (consensus
10-25 years) and scaled from there, so the consensus life is not favoured or punished at the reference.

**Left out, and the direction.** Gain of cells in stronger light (~1% for 0.60, favours closer). Dust hits rising towards the Sun
(favours farther). Time value of a longer trip (favours farther). Film that fails suddenly above a temperature (tested apart).

**Hand calculation**
- Film: 2,778 W/m2, absorbs 0.90, makes 0.30, sheds from two faces with a mean of 0.79: 369 K at 0.70; 383 K at 0.65; 399 K at 0.60.
- Across 25 um of polyimide 1 kW/m2 gives ~0.2 K, so both faces are equally warm.
- Output per m2 at 0.65: 1.16 more light, ~4.5% less from heat, so ~1.11. About 10% fewer collectors.
- Wear by heat and light, 0.6 eV and light to the power 0.72: 2.3 times faster at 0.65, ~5 times at 0.60. If that is 40% of
  the wear, life falls by a third at 0.65. So more collectors per year, not fewer.
- Film is only ~2.5 of ~15 $ per W, so cost per W should move by a few per cent only.
- Laser recoil is 2.2 um/s2, or ~70 m/s a year if it had to be cancelled. It turns once per pass of the Earth (1.4 years), so a
  free ring is pushed to and fro by millions of km along its track, all units nearly alike.
- Low thrust from Earth's distance: difference of circular speeds, 5.8 km/s to 0.70, 7.2 to 0.65, 8.7 to 0.60.
- One row at 25 km round 0.70 AU holds 26 million units. Room cannot decide.
