# What ends the life of a spacecraft, and does it depend on distance from the Sun?

Compiled 2026-12-26 for A-049 (rq-2-2, rq-1-19). Inputs: `parameters.yaml`. Model and result: `publications/data/loss-causes/`.

## Verdict

Satellites in large modern fleets are lost at 0.1-0.3% a year, older ones at 1-2%, after 0.2-4% early losses. A fifth to a third of
anomalies with a known cause come from the environment; the rest are faults of design, parts, workmanship and operation. **None of this
was measured on a large sheet.** The largest sail flown is 200 m2, and all of them together have flown a few years.

## Which causes depend on distance, and why

| Cause | Law | Why |
|---|---|---|
| Tearing or jamming when opened, faults found at first switch-on | none | happens once, before the unit leaves; same place for every orbit |
| Design, workmanship, software, operation | none | the fault is in the unit. Limit: a hotter unit may find it sooner |
| Upsets by cosmic rays | almost none | measured: 2-7% less per AU inward |
| Ageing of electronics | heat of the box | depends on its own radiator; free to design. We let it follow 0-50% of the film (assumed) |
| Bearings and lubricant | heat, use | leading cause for wheels; a collector steered by light and thrusters may have none |
| Solar particles, single events and dose | power -0.7 to -2.7 | from A-017 |
| Charging and arcing | unknown | in Earth orbit tied to storms in the magnetosphere; the solar wind is denser near the Sun (power -2). Counted as sunlight |
| Dust | power -1.8 | density -1.3 measured from Helios, speed -0.5 |
| Hits between units | none | set by spacing and failures (A-038) |
| Replacement by plan, because newer units are better | none | a decision. SpaceX lowers most satellites this way |
| Wear of the film | A-017 | light, heat, protons |

## Against our reading

- Reports count what was noticed near the Earth. Failures by drift, tangling or loss of tension of a sheet have no record at all.
- The five-year-old Starlink fleet shows 10-15% a year lowered. If that were failure and not policy, random loss would be ten times ours.
- Early sails had trouble on almost every flight. A first generation of collectors may do no better than small satellites, of which 24% failed.
- First satellites of a kind fail more often: Starlink's first two years 1.7% a year, later ones 0.1-0.3%.

## Searched without result

A rate for solar arrays (reports give counts, not the number watched). A rate per reaction wheel. Failures of space power converters. The state of
the IKAROS film after years. Hits on sails between 0.7 and 1 AU. Not opened, refused by the server: Koons et al. 1999 on the
space environment, the Southampton study of small satellites, Dubos et al. (moved), and Landis et al. 2006 (abstract only in a search).
