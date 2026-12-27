# Does a lunar cargo package survive launch, the cold and the catch? (A-014, first half; rq-1-54)

**Answer.** **As drawn it breaks. A dense brick survives the launch, but probably not the first sunrise or shadow on its flight.** Launch at 100 g uses a few per cent of its strength. Heat stress is over what it can bear in 86% of draws.
A bag of loose soil has neither problem. **We propose the bag as the reference.**

Screening study, one author, no outside reader. Strengths come from search results; heat flow, elasticity and brittleness are assumed.

**The drawing is wrong.** 100 kg in a cylinder of 0.66 x 0.62 m is 470 kg per m3: a foam with 84% pores. A sintered brick of 100 kg is 0.38 m across and 0.36 m long.

| Share of draws that break (safety factor 1.5) | As drawn, foam | Dense brick |
|---|---|---|
| 100 g, pushed at the base | 19% | **0** |
| 100 g, held at the sides | 87% | 0 |
| 100 g, held at the ends | 100% | 1% |
| 500 g (test), pushed at the base | 80% | **0** |
| 500 g, held at the sides | 100% | 9% |
| 500 g, held at the ends | 100% | 81% |
| **Skin against core, 24-65 K, on going into sun or shade** | 100% | **86%** |

**Against the rule set beforehand:** **met** for the package as drawn. For the dense brick heat breaks it, not launch.

**The bag, by hand.** 100 kg of loose soil in a bag 0.42 m across presses with 0.7 MPa at 100 g. If nothing else holds it, a cloth 1 mm thick carries 150 MPa; basalt cloth holds several times that. It weighs under 2 kg. Designs of the 1970s used a bag of glass fibre woven on the Moon, for 20 kg.

**The catch.** At 150 to 430 m/s and 100 g the package needs 11 to 94 m to stop. Against a wall the pressure is 60 to 460 MPa: it bursts, whatever it is made of.

| What could make this wrong | |
|---|---|
| Strength of the foam | extrapolated from samples with at most 12% pores |
| Cracks need not mean pieces | a banded brick may crack and hold; not modelled |
| Turning in flight evens out the heat | would help the brick |
| Held at the ends | the brick is too stout for the beam formula, which overstates the stress |

By hand: 0.3 MPa at launch, 7 MPa from heat. Run: the same order; heat decides.

**Sources**, all from search results: compression 219 MPa at 1.4% pores and 85 at 12% (Indyk and Benaroya 2017); 152 MPa in vacuum; Young's modulus 13-31 GPa; [bag of glass fibre](https://ntrs.nasa.gov/api/citations/19910073677/downloads/19910073677.pdf).

## Design (28 December 2026, before the first run)

Seen before writing this: strengths of sintered simulant from search results (compression 85-219 MPa by porosity, 98 in air and 152 in vacuum; bending some tens of MPa; Young's modulus 13-31 GPa); 1970s designs: 20 kg of soil in a bag of glass fibre, 200 m/s at the catcher.

**Decision it informs.** The plan has 100 kg cylinders, 0.66 x 0.62 m, pressed and sintered, at 100 g, tested to 500 g.

**Method.** Stress by hand formulas: own weight at the base; bending if held at the ends; tension over the diameter if held at the sides; heat stress when the outside cools or warms faster than the inside; stopping distance at the catch at 150-430 m/s. Strength for a large brittle body is lower than for a test piece (Weibull, assumed modulus 5-15). Against: a bag of loose soil.

**Criterion.** The package breaks at the planned acceleration in over a tenth of draws with a safety factor of 1.5: another package. If heat breaks it and launch does not: the plan needs a bag or slower cooling.

**By hand.** 100 kg in 0.21 m3 is 470 kg/m3, a foam, not a brick of 2,000 or more: one of the plan's figures must be wrong. Own weight at 100 g: 470 x 981 x 0.62 = 0.3 MPa, at 500 g 1.4. Heat: 7e-6 x 20 GPa x 50 K = 7 MPa. So heat, not launch, should decide.

## Files

`publications/scripts/lunar_package_model.py`, `run_seventeenth_batch.py package`, `tests/test_seventeenth_batch.py`; `results.json`.
