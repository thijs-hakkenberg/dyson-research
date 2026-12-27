# Does a factory at an asteroid survive on parts that come every four to six years? (A-068; rq-2-34, rq-0-89)

> **27 December 2026 (A-072, A-073):** the 10 t per tug was our own choice, not a limit: 100 t costs no time for three of four asteroids. And imports can be about 3%. With 25 tugs of 225 t at one asteroid the factory there is then faster than at the pole. The first factory still goes to the pole: no asteroid with much metal is known, and there are 14 tugs.

**Answer.** **Not with the tugs we planned.** A factory imports about 6% of itself. At an asteroid that must come in one large delivery every four to six years: over 100 tug loads of 225 t in the biggest window. Our tugs carry 10 t out, about 250 t per window for the whole fleet.
With 25 full loads per window, a fleet we do not have, the asteroid only draws level with the pole. **So the first factory belongs at a lunar pole.** An asteroid comes later, once there are freighters for it.

Screening study, one author, no outside reader.

| Years from 2,400 t to 64 times that | P10-P50-P90 | Faster than the pole |
|---|---|---|
| **Lunar pole, supplied every month** | 8.3 - **10.7** - 14.4 | |
| Metal-rich asteroid (H), parts always there | 5.4 - 6.9 - 8.8 | 99% |
| H, delivery up to the mass of the factory, forecast 30% too low | 7.1 - **8.1** - 10.6 | 93% |
| same, at most 50 loads of 225 t a window | 7.1 - 8.2 - 11.1 | 89% |
| same, **at most 25 loads** | 8.4 - **11.1** - 15.6 | 44% |
| same, at most 10 loads | 14.8 - 23.2 - 34.1 | 1% |
| same, **250 t: 25 tugs as planned** | not in 60 years | 0% |

**Against the rule set beforehand** (no faster than the pole, with deliveries up to the mass of the factory and a forecast 30% off): not met, the asteroid is 2.3 years ahead. **But that delivery does not exist.** The design also asked for tug loads, and there the lead ends at 25 loads.

**What follows**
- **The trip eats most of the lead that is left.** Tugs need 1.6 to 1.9 years to get there (middle of the solved schedules of A-064). After that the asteroid is still ahead in 61% of draws, and nothing is counted yet for waiting for the first window.
- **A delivery must weigh at least a third of the factory** to keep up with the pole. With a quarter the asteroid takes 12.3 years.
- **The share of imports decides.** At 2% instead of 6% deliveries of half the factory's mass are enough (95% of draws faster); at 10% they are not (29%).
- **A middling asteroid (L, 9% metal)** has less to lose: 9.6 years with large deliveries, 11.7 with 25 loads.
- **The pole is no free ride either.** At the end it needs about 300 t of parts a month (170-470), 9,000 t in all. The plan has no lander for that.

| What could make this wrong | |
|---|---|
| Tugs with 225 t on the way out | not computed; legs were solved for tugs that go out nearly empty |
| All imported parts are alike | in truth one missing kind can stop a line. This makes long waits worse |
| Several asteroids in turn, or a store near Earth | not worked out |
| Products | the way of finished collectors to the swarm is left out for both |
| A forecast that is right, or 30% too high | 7.7 years instead of 8.1 |

By hand: deliveries of 40% of the mass draw level with the pole, first store 1.4 times the factory. Run: about a third, and 2.2 times (spares and the parts for machines on the way were forgotten).

## Design (27 December 2026, before the first run)

**Decision it informs.** A factory on a metal-rich stony asteroid copies 1.6 times as fast as one at a lunar pole (A-061). It imports about 6% of itself (2-10%). Tugs reach the best asteroids every four to six years (A-064, A-065); the Moon can be supplied every month.

**Method.** The growth model of A-066 with a store of imported parts. Every machine made, and every spare, takes its share from the store. When the store is empty nothing new is finished until the next delivery. Deliveries come every T years; each is ordered one trip ahead (2 years) from a forecast, with a margin.
Two ways to pay for it: (1) as much as the forecast asks for; (2) a limit on what one delivery may weigh, as a share of the mass of the factory, or in tug loads of 225 t.

**Equal terms.** Same list of machines, same lead time, start 2,400 t, end 64 times as much. Pole: a delivery every month, no limit. Both start on the day the first factory works. The longer way there and the number of tugs for the first factory are reported apart.

**Quantities.** Years to 64 times the mass; weight of the store against the factory; tug loads per window; share of draws in which the asteroid still leads.

**Criterion, set in the roadmap.** The lead over the pole is gone once supply is counted: the first factory goes to the Moon. Read as: in the middle draw the asteroid is no faster, with a delivery of at most the mass of the factory and a forecast that is 30% off.

**By hand.** Asteroid 1.06 a year: growth 0.64 a year with half a year of lead time, pole 0.41. In five years the asteroid factory grows 24-fold and needs 0.06 x 23 = 1.4 times its own mass in imported parts. A delivery of 0.4 times its mass gives 7.7-fold in five years: 0.41 a year, equal to the pole. So the lead stays if each delivery weighs more than about 40% of the factory. For 2,400 t that is 1,000 t, five tug loads.

## Files

`publications/scripts/supply_model.py`, `run_tenth_batch.py`, `tests/test_tenth_batch.py`; `results.json`.
