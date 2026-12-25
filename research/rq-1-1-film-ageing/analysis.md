# How film wear depends on distance: what the literature supports

Compiled 2026-12-25 for rq-1-1, rq-2-2 and rq-1-9 (A-017). Sources: `papers.yaml`. Values: `parameters.yaml`.

## Verdict

The direction is supported, the size is not. Light, heat under ultraviolet, and solar protons each wear film faster closer to the Sun,
and each does so more steeply than the swarm needs for 0.81 AU to beat 0.70 AU. Nobody has measured this on a film we would fly, and no
mission inside 1 AU has published array loss against distance. A life of 10 to 25 years has no test behind it.

## Evidence

**Light.** In 62% of 223 published cases wear depends on the dose alone. In nearly all others it goes with light to a power of 0.5 to 1.
At the lowest value, light alone still makes film last 1.16 times as long at 0.81 as at 0.70 AU.

**Heat with ultraviolet.** NASA aged covered cells under the same lamp at three temperatures. After 85–105 °C the covers cracked in 4–6
cycles, after 55–75 °C in 26, and after 30–35 °C hardly in 70. Covered space cells at 230 °C lost 2–19% with ultraviolet and nothing
from heat alone. Perovskite cells give 0.24–0.50 eV. For Kapton and for CIGS under ultraviolet we found no measurement against temperature.

**Protons.** Fluence rises towards the Sun with a power of 0.7 to 2.7. A cover of 5–25 µm stops most of the damaging low-energy ones. CIGS
heals at 1.1 eV, within days even at 345 K, so protons may not matter for it at either orbit.

**Covers matter more than orbit.** Under the lamp bare CIGS lost 30% or more in about 2,000 sun hours. Under clear polyimide with cerium
oxide it lost 8% in 1,578. A bare III-V film lost 1.5%, and 19% under a clear polyimide that turned yellow.

**The lamp and the sky disagree.** CIGS cells on a satellite lost about 1% of voltage in 600 days. Whether they had covers is not in the
abstract. Bare CIGS on the space station lost 22% in a year. We keep both.

## Unknown

- Wear of Kapton, clear polyimide and CIGS under ultraviolet against temperature.
- Anything beyond about 2,000 sun hours for thin film cells, or 17,600 for coated Kapton. Twenty years at 0.70 AU are 358,000.
- How much of the loss of units will have nothing to do with the Sun.
- Protons below 1 MeV and electrons inside 1 AU: we found no model we could open.

## Searches that gave nothing

Array loss against distance for MESSENGER, Solar Orbiter, Parker Solar Probe and Helios; Kapton under ultraviolet at several temperatures;
electron fluence models inside 1 AU. Several publishers refused access. Three search servers of the project did not start.

## Sources to repair

The 0.61 eV and the power 0.72 in `swarm_orbit_model.py` were seen in a search summary only. The abstract of the paper
(10.1039/D4TA07807A) does not give them, and it is about films, not cells.
