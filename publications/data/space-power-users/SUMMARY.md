# A-040: who would use power from the swarm in space?

Questions rq-1-11 (end use) and rq-2-37 (routes), issue CI-44, finding P2-F11. Screening model.

## Design (2026-12-25, written after the literature search and before the code)

**Decision it informs.** Whether the swarm as designed (collect at about 0.81 AU, send by laser) has a purpose before Phase 3, now that
ground plants are the better source for the Earth.

**What counts as "no", fixed before any run.** The swarm as designed has no purpose before Phase 3 if both hold:

1. *No large winner.* No user in the list, at the size a source gives for the time before Phase 3, both needs at least 37 GW delivered (a tenth
   of what 100,000 collectors can deliver, see below) and gets it cheapest from the swarm in at least half of the draws.
2. *No sum of small winners.* All users for whom the swarm is cheapest in at least half of the draws together need less than 37 GW.

The project's own demand is counted apart and does not count for a "yes". If a user passes only with an input that nobody has shown, the answer is
"no, unless", with that input named. A user who needs a collector but no beam is a "yes" for another machine, and is reported as such.

**Options compared, per kW of electricity at the user, all year.**

| | Option | Parts |
|---|---|---|
| S | swarm with beam | collector film, emitter sheet and bus at 0.81 AU, laser, receiver at the user |
| A | arrays beside the user | the same film with structure, at the user's distance |
| M | mirrors beside the user | thin mirrors on a small array; matters where sunlight is weak |
| N | reactor beside the user | mass per kW falls with size |
| B | arrays near the user with a short beam | only for users in the dark (night side, crater, thick air): the same laser chain over a short distance |
| C | the user on the collector | no beam; the user's equipment travels to 0.81 AU |

**Equal terms.** Same 20,000 draws, film, cells, wear law, laser chain, price per kg in orbit, discount rate, building time and year. The
receiver is the same panel as the array beside the user. The ranking then does not depend on the price per kg, which nobody can source.
A second price, for a kilogram delivered *at the user* against one in the swarm's orbit, is a free axis (1 to 30): it stands for remoteness and for mobility.

**Where a beam could win.** Axes: distance of the user from the Sun (0.4 to 40 AU), power (1 MW to 1 TW), the axis above.

**Left out, and the direction.** Relays and tracking of moving users, interruptions, beam safety (against S). Dust and radiation near Jupiter (against A). Refuelling and
licensing of reactors (against N). Batteries for A in shadow are counted only for users in the dark.

**Hand calculation.**
- 100,000 collectors at 0.81 AU make 618 W/m2 x 50,000 m2 x 100,000 = 3.1 TW. The laser step keeps about 12%, so they deliver about 0.37 TW.
- Collector with sheet: (0.22 + 3 x 11,310 / 50,000 + 0.03) = 0.93 kg/m2, so 1.5 kg per kW made and about 12 kg per kW delivered, before the receiver.
- Array at 1 AU: 0.33 kg/m2 at ~440 W/m2 = 0.75 kg/kW, and it grows with distance squared. It meets 12 kg/kW at about **4 AU**.
- Mirrors of ~0.1 kg/m2 move that to about 8 AU. A reactor weighs ~13-20 kg/kW at 2 MW, so beyond that the beam only ties with it.
- The spot of a 120 m emitter at 5 AU is about 16 km wide. A receiver that size weighs 66,000 t, so the beam needs a user of many GW.
- So the beam should lose everywhere inside Jupiter's orbit, by a factor of about 15 at the Earth and 7 at Mars.
- For a user on the collector: the film shrinks from 0.75 to about 0.55 kg/kW (with structure), out of 14-40 kg/kW for a data centre. A gain of about 1%.
