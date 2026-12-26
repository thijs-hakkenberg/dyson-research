# Is the growth rate from input-output tables new, and does history agree? (A-054; rq-2-38)

## Design (26 December 2026, written after the literature search and before the first run)

**Found first: the calculation is not new.** djbinder, "The AI Industrial Explosion, Part 1" (LessWrong, 4 May 2026) did it for 398 US sectors with robots, delays and mines. So the paper cannot claim it. What was not found is a test on history. That is this study.

**Decision it informs.** Whether we may lean on the two-year yardstick, and whether there is a paper.

**What is tested.** The method assumes that a bit more output needs as many machines as the average output does. If that is wrong in fast growth, the bound is wrong.
Burden = growth of the machine stock / growth of output (logarithms) over a window. 1: the method holds. Below 1: output grows faster than machines, the bound is too slow for a while. Above 1: too fast.

**Data.** (1) US manufacturing 1939-1944: Federal Reserve output index; BEA real equipment stock; plants paid for by the state added (Field 2023, from Gordon). (2) About 18 manufacturing industries 1972-2023, output index and real equipment stock, windows of 5 and 10 years.
(3) The yardstick itself with the yearly tables 1947-2023.

**What counts as what.** Industries that grow fast (over 5% a year):
- median burden 0.7 to 1.4: the method holds within what we need; the paper goes on as a test on history and the case of space.
- above 1.4: the two years are too fast, divide by the burden.
- below 0.7 over ten years: old machines carry growth and the table gives no bound.
The war is reported apart; one case proves nothing.

**Hand calculation.** War: output times 2.13, machines with the state's times 1.68 (Field): burden 0.52/0.76 = 0.69. Peace: about 0.8, since more shifts are run in a boom.

**Weak points.** Quality of computers in the price index makes real output explode; report without computers. Private stock only after the war. An industry that shrinks tells nothing.
