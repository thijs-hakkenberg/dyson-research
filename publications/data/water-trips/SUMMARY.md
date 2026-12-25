# Water from an asteroid, the Moon or Earth (A-042)

Questions: rq-2-32, rq-0-52. Issue CI-74. Item bom-0-4. Screening model. Follows `../paper05-recheck/SUMMARY.md`.

## Design (written 2026-12-25, before the model code)

**Decision it informs.** Which source of water the plan prepares for, and whether Phase 0 needs one at all.

**What would change the plan.** One source cheapest in at least 80% of draws under every defensible reading; or Earth supply winning
at the plan's own demand, so that neither source is needed in Phase 0.

**Quantities.** (1) Time per delivery round of a cargo tug at water-bearing targets, with windows, loading and turnaround, as a distribution.
(2) $ per kg of water at the SEL1 node for asteroid, Moon and Earth, at 10 to 10,000 t a year. (3) How often each is cheapest, and the
round-trip time at which asteroid and Moon tie.

**Equal terms.** Purified water, at SEL1, the same tonnes each year in the same years, the same discount rate, launch price, hardware price, plant
mass per tonne of rock and learning in one draw. Each dollar is discounted from the day it is spent and each kilogram from the day it arrives:
delay costs the same in every route. Fleets are bought once, sized to the yearly delivery, with spares, losses and replacement at end of life.

**Left out.** Failure of a whole route, politics, resale of by-products (favours Earth); use of the water at the asteroid itself (favours
the asteroid, treated as a separate case); reuse of Phase 0 tugs and plant (favours the asteroid).

**Hand calculation.**

- *Trip.* A 1.5 MW tug at 2,500 s and 60% gives 73 N. At 330 t that is 0.22 mm/s², so 4.5 km/s takes 234 days of thrust, 275 at 85% duty, inside an
  800-day return. So thrust does not set the time; the orbits do: 400 days out + 800 back + 2 x 105 between node and escape + 100 loading = 4.1 years,
  plus waiting. Expect 4.5 to 6.
- *Asteroid, 500 t a year, launch at $2,900/kg to SEL1.* 11 tugs plus spares at $550M, bought 1.3 times in 20 years: $940/kg, about 1,700 with interest. Iodine 0.4 kg per kg of
  water: 1,200. Rock 10,200 t a year at 7% and 70% recovery, plant 100 t at $44,000/kg, two lives: 1,500. Development $5B: 1,200. Operations 200. Sum about **$5,800/kg**.
- *Moon.* A lander with 12% dry mass burns 1.6 kg of propellant per kg delivered, which takes 2.05 kg of water, so 3 kg is mined per kg delivered. At 3% ice that is 73,000 t of
  rock a year and a plant of about 600 t: above **$8,000/kg**. At 6% about half the plant.
- *Earth.* $2,900 x 1.1 for tanks: about **$3,300/kg**.
- *At 20 t a year* development alone is above $20,000/kg for both. So Earth should win at small demand, and the asteroid can win only at large demand or dear launch.
