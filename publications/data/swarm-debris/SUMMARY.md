# A-038: what one hit does to the swarm, and which limit follows

## Design (2026-12-24, written before the code)

**Decision.** The allowed rate of first hits, now one in a million per unit per year without a basis, and with it the
25 km spacing. The plan changes if (a) one hit causes one or more further hits at some swarm size, (b) the limit that
follows from losses gives another spacing, or (c) faults that strike a whole cluster ask for more than 25 km.

**Unit.** 50,000 m2 at 0.7 AU, 23 / 31 / 44 t (P10 / P50 / P90), same input table as A-024. The consensus specification of
bom-2-1 says 1,000-5,000 m2 and 225-2,500 kg; the 31 t is ours, from film, an emitter sheet and a bus with assumed masses.

**Quantities**
1. Contact speed between neighbours; how much film that energy can tear; how many pieces that can free. The same for a
   servicer, a meteoroid and a burst tank.
2. Further hits per object, near (inside the cluster, first weeks) and far (round the ring, years), for whole derelict
   units and for pieces of 10 m, 1 m, 0.1 m and thin loose layers. Together a table "objects made per object"; its
   largest eigenvalue is the multiplication factor. Below 1 a chain dies out.
3. A balance over 300 years of working units, derelicts and pieces, with and without removal of derelicts.
4. The limit from losses: hits may add at most 1% to normal replacement (failures plus wear). 0.1% and 10% are also shown.
5. A cluster of 100 without control: hits against coasting time and spacing, for four safe states.

**Equal terms.** Same draws for every spacing, swarm size and measure.

**Left out, and the direction.** Bending and tangling of sheets (unknown). Pieces charged by the solar wind (small pieces
only). Resonances with Venus (dilutes pieces, so we look worse than it is). Mining debris (rq-2-29; looks safer than it is).

**Hand calculation**
- A unit adrift at 15 um/s2 reaches a neighbour at 2 km with sqrt(2 a D) = 0.24 m/s, at 25 km with 0.9 m/s. That is
  0.01-0.1 J per kg of collector. The fragment model for low orbit starts complete breakup at 40,000 J/kg: a factor of
  about a million away. It does not apply.
- Film still tears: 25 um polyimide needs 0.07 N, 125 um 0.58 N, so ~1 J per metre. A contact of 1-10 kJ can pay for
  0.1-1 km of tear if a tenth goes into tearing: about ten pieces of 10 m or a hundred of 1 m.
- Bare film weighs 0.2 kg/m2, a whole unit 0.6. Light pushes a loose piece about three times as hard. Its size does not
  matter, only its thickness. It leaves the flat sheet backwards at ~3e-5 m/s2 and is 20 m behind it after 20 minutes.
  To reach a neighbour in that time it needs 2 m/s at 2 km and 20 m/s at 25 km. Contacts are slower than that.
- After one orbit (214 days) a piece is back at the ring, about a million km further along. Chance to hit per object
  and year for 100,000 units: units x area x speed / volume = 1e5 x 5e4 m2 x 60 m/s / (6.6e11 x 1e8 x 2e6 m3) ~ 1e-7.
  For 10 million units ~1e-5. A hundred pieces for a century: 1e-3 and 0.1. So below 1, but not by much for ten million units.
- Two failures per 100 units a year, never removed, are 2 derelicts per working unit after a century. At 1e-5 a year each,
  with ten million units, that is ~2e-5 hits per unit a year: more than the limit of 1e-6, at any spacing.
- Whole cluster adrift: tumbling units cross 25 km in 16 hours, units that all face the Sun and differ by 1% in 5 days.
