# A few large sites or many small factories? (A-062; rq-2-34, rq-2-38)

> **27 December 2026 (A-066):** the years below leave out the time between making a machine and having it at work. With 3 to 12 months of it growing in parts takes 10.6 years instead of 7.9, whole copies 18.9 instead of 12.5. The ranking stays.

**Answer.** **Large sites help a little, not enough to change the plan.** A site of 20,000 t copies 13% faster than one of 2,400 t (8-18%) at a lunar pole, and about 20% faster on ore with much metal. The rule asked for more than a fifth.
**Growing in parts matters far more than size:** if every new machine works at once, instead of waiting for a whole factory to be finished, the way from five factories to the mass of 320 takes 8.5 years instead of 13.8.

Screening study, one author, no outside reader. All powers of size but one are assumed.

| Size of the site | Lunar pole | Metal-rich stony asteroid (H) |
|---|---|---|
| 2,400 t, as planned | 1 | 1 |
| 12,000 t | 1.10 (1.07-1.14) | 1.15 (1.11-1.21) |
| **20,000 t** | **1.13** (1.08-1.18) | **1.20** (1.14-1.27) |
| 100,000 t | 1.22 (1.13-1.31) | 1.34 (1.22-1.47) |
| 768,000 t, all 320 in one | 1.31 (1.19-1.46) | 1.50 (1.32-1.72) |

| From five factories (12,000 t) to the mass of 320, at a pole | Years |
|---|---|
| Factories copied whole, each works when finished | 13.8 |
| Five large sites, whole copies | 11.8 |
| Small factories that grow in parts | 8.5 |
| **Five sites that grow in parts** | **7.5** |
| One site that grows in parts | 6.8 |

**Against the rule set beforehand:** over a fifth faster in 5% of draws at the pole, 49% on H: does not pass. The unit of the plan stays.

**Bet: about five sites, each growing in parts.** One single site is 0.7 years faster, but with a chance of 1% a year to lose a site it is gone within 20 years in 18% of cases. Losing all five by separate accidents: 2 in 10,000. Losing one of five now and then costs a few weeks.
**Revisit when** a real refinery is shown to gain from size.

- **The refinery decides.** It is half of the weight and its source finds almost no gain from size. With the gain we assumed before (power 0.9) a site of 20,000 t would be 26% faster and the rule would be met.
- **The years are not a forecast.** They rest on 0.62 kg per kg a year and 90% of the time for growth. The comparison is what counts.
- Whether a factory can work half finished depends on its order of building: the refinery first gives metal and nothing else. Not worked out.

## Design (27 December 2026, before the first run)

**Decision it informs.** The plan counts factories of 2,400 t, five at first, up to 320. Large process plants on Earth weigh less per tonne they make (A-059).

**Method.** Each line of the list of machines (A-056, with the refinery of A-061) grows with size to its own power: melting, casting and rolling 0.65-0.8 (process plants); refinery 0.95-1.0 (its source finds almost no gain); machining, robots and motors 0.9-1.0 (more machines of the same kind); power 0.95-1.0; digging and hauling 1.0-1.1 (longer ways). Frame and spares as the sum of the rest. All assumed ranges except the refinery.

**Quantities.** (1) Output per kg at sites of 2,400, 12,000, 20,000, 100,000 and 768,000 t (all 320 in one). (2) Years from five factories to the mass of 320: as separate copies that work when finished, as one site that grows in modules, as five sites. (3) What the loss of one site costs, at 0.5-2% chance a year per site.

**Equal terms.** Same mass at the start, 90% of the time spent on growth, same life.

**Criterion, set in the roadmap.** A site of 20,000 t copies more than a fifth faster than one of 2,400 t: the unit of the plan changes.

**By hand.** Eight times the size: refinery (about half of the list) x 0.96, casting and rolling (a sixth) x 0.55, the rest x 0.92. Sum 0.48 + 0.09 + 0.31 = 0.88: 14% faster. Under the mark. Growing in modules instead of whole copies is worth more: 0.69 of the time.

Hand figure 14% faster, run 13%.

## Checks

With one power for all lines the result equals the formula, ten times the mass gives 10^0.25 at a power of 0.8. Growth at a fixed rate equals the formula within 0.1 year.

## Files

`publications/scripts/site_model.py` (`by_size`, `years_to`), `run_eighth_batch.py`, `tests/test_eighth_batch.py`; `results.json`.
