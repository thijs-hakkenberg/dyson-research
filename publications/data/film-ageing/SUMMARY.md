# A-017: does film wear depend enough on distance to carry the bet on 0.81 AU?

Questions rq-1-1, rq-2-2, rq-1-9; issues CI-39 and CI-71; finding P2-F03. Screening model with a literature search.

## Short answer

**The bet on 0.81 AU stands and is better supported than before, but existing data do not settle it.** Light, heat under ultraviolet and
solar protons all wear film faster near the Sun, and each does so more steeply than 0.81 AU needs. No one has measured by how much for a
film we would fly.

| At 0.81 against 0.70 AU | P10 | Median | P90 | Runs in which 0.81 wins |
|---|---|---|---|---|
| Life of the film | 1.19 | **1.48** | 2.08 | 98% above the tie of 1.11 |
| Cost per MWh | 0.86 | **0.94** | 0.99 | 93%; by more than 5% in 59% |
| Collectors built each year | 0.56 | 0.79 | 0.99 | – |

- As a power of distance, life goes with 2.7 (1.2–5.0). The tie is 0.70.
- The gain falls from 9% in the last study (A-037) to 6%: the sourced effect of heat is smaller, and we now let more wear ignore distance.
- Those percentages rest on assumed shares. Our own confidence: about 90% that sunlight and heat wear film more steeply than the tie; low in the size.
- **A life of 10 to 25 years has no test behind it.** The longest lamp test of a thin film cell we found equals 41 days at 0.70 AU.
- A test can tell the orbits apart in about a year of exposure, if it goes to 5 Suns of ultraviolet: `publications/handover/film-ageing-test-protocol.md`.

## The environment

Sheet facing the Sun. Protons: ESP model for 1 AU, median (90% level), scaled with distance to the power –2 and 7 active years in 11.

| 10 years | 0.65 AU | 0.70 | 0.81 | 1.0 |
|---|---|---|---|---|
| Sunlight, Suns | 2.37 | 2.04 | 1.52 | 1 |
| Film temperature, K | 392 (377–408) | 375 (361–391) | 345 (332–360) | 306 (293–319) |
| Hours of full sunlight, thousands | 207 | 179 | 134 | 88 |
| Ultraviolet 200–400 nm, GJ/m² | 90 | 77 | 58 | 38 |
| Vacuum ultraviolet 40–200 nm, MJ/m² | 80 | 69 | 52 | 34 |
| Solar wind, 10¹⁷ protons/cm² | 2.7 | 2.3 | 1.7 | 1.1 |
| Protons above 1 MeV, 10¹¹/cm² | 12.5 (20) | 10.8 (17) | 8.0 (13) | 5.3 (8.5) |
| Protons above 10 MeV, 10¹⁰/cm² | 8.2 (30) | 7.1 (26) | 5.3 (19) | 3.5 (13) |
| Dose 1 µm deep, Mrad | 25 (40) | 22 (35) | 16 (26) | 11 (17) |
| Dose under a 5 µm cover (cell), Mrad | 5.2 (7.9) | 4.5 (6.8) | 3.4 (5.1) | 2.2 (3.3) |
| Dose 15 µm deep (substrate), Mrad | 2.5 (3.7) | 2.2 (3.2) | 1.6 (2.4) | 1.1 (1.6) |

| 25 years | 0.65 AU | 0.70 | 0.81 | 1.0 |
|---|---|---|---|---|
| Hours of full sunlight, thousands | 519 | 447 | 334 | 219 |
| Ultraviolet, GJ/m² | 224 | 193 | 144 | 95 |
| Vacuum ultraviolet, MJ/m² | 201 | 173 | 129 | 85 |
| Protons above 10 MeV, 10¹⁰/cm² | 26 (67) | 23 (58) | 17 (43) | 11 (28) |
| Dose under a 5 µm cover, Mrad | 13.5 (18) | 11.6 (15) | 8.7 (11) | 5.7 (7.4) |

- **Heat cycles:** the ring has no eclipses. The film cools only when a unit turns away: we assume at most 4 times a year, so 40 to 100 in all. Folding and first unfolding matter more.
- **Distance law:** with a power of –0.7 or –2.7 instead of –2, the 10-year dose under the cover at 0.70 AU is 2.8 or 5.8 Mrad instead of 4.5.
- **Weak part:** below 1 MeV we carry the fluence on by an assumed slope. It sets the dose in the first 10–20 µm. The dose itself uses a rounded range law; treat it as good to a factor of about 2.
- **Electrons:** no model inside 1 AU could be opened. A published test took 8×10¹⁵ per cm² at 40 keV for five years at 1 AU; the inverse square makes that 3.3×10¹⁶ for ten years at 0.70 AU and 2.4×10¹⁶ at 0.81. This is a scaling and no forecast.

## How each way of wearing out depends on distance

| Alone | Life at 0.81 against 0.70 | Cost | Basis |
|---|---|---|---|
| Light, no help from heat | 1.34 (1.20–1.34) | 0.96 | 223 published cases, not space film |
| Light, helped by heat | 2.8 (1.8–4.6) | 0.87 | perovskite cells; direction seen in covers and glues |
| Heat alone | 5.7 (3.1–11.6) | 0.85 | assumed |
| Protons | 1.31 (1.19–1.40) | 0.97 | solar events seen by spacecraft |
| Nothing depends on distance | 1 | 1.03 | – |

What the sources show, with conditions, is in `research/rq-1-1-film-ageing/`.

## What decides it

1. **The share of wear that ignores distance**: failures, folding, dust, electronics. **Assumed** (0–90%, most likely 30%); no data. 0.81 AU wins up to 82%, and by more than 5% up to 49%.
2. **How long film lasts at all.** With 2.4 times the consensus life (about 45 years at 0.70 AU) the orbits tie; with 4 times, 0.81 is 2% dearer. A tenth of it makes 0.81 a quarter cheaper.
3. **How the rest is split** over light, heat and protons: **assumed** evenly spread.
4. Costs of propellant and emitter, from A-037.

## Attacks

| Attack | Life ratio | Cost at 0.81 (P10–P90) | 0.81 wins |
|---|---|---|---|
| Other method: output fades, unit replaced when cheapest | 1.48 | 0.97 (0.91–1.01) | 86% |
| Emitter and bus outlive the film | 1.48 | 0.99 (0.94–1.02) | 65% |
| Nothing lasts beyond 25 years | 1.48 | 0.97 (0.89–1.01) | 81% |
| Heat plays no part | 1.16 | 0.99 (0.94–1.02) | 66% |
| **Every sourced value at its weakest, 30% ignores distance** | 1.09 | **1.00 (0.96–1.03)** | **43%** |
| 80% ignores distance | 1.13 | 1.00 (0.95–1.02) | 56% |
| Covered CIGS: light blocked, protons heal, heat alone | 1.97 | 0.90 (0.82–0.97) | 98% |
| Film lasts 4 times the consensus | 1.48 | 1.02 (0.98–1.04) | 22% |

No attack makes 0.81 AU more than about 3% dearer, and several plausible cases make it 10–20% cheaper. That lopsided risk, plus Venus
scattering the ring at 0.68–0.79 AU, carries the bet. Against 0.65 AU, the other quiet orbit, 0.81 costs 0.85 (0.70–0.96) and wins 97%;
with equal film life 0.65 would be 4% cheaper. Within the wider range 0.85 and 0.90 AU cost the same as 0.81 (0.94).

**Where 0.70 or 0.65 AU wins:** a III-V film without silicone or yellowing polyimide. Bare, it lost 1.5% in 2,000 sun hours. If its wear is
even, that is 20% in only 1.5 years at 0.70 AU; if the loss slows down with the square root of the dose, 20 years. Which one is unknown.

## The film life itself

Years to a 20% loss, carried on from lamp tests at one temperature (even loss to loss with the square root of the dose). A warning, no forecast:

| Film | 0.70 AU | 0.81 AU |
|---|---|---|
| CIGS, bare | 0.1 | 0.1 |
| CIGS under clear polyimide with cerium oxide | 0.2–0.5 | 0.3–0.7 |
| III-V film, bare | 1.5–20 | 2–27 |

Against this, CIGS on a satellite lost about 1% of voltage in 600 days. Lamps are harsher than sunlight in part of the spectrum, and a loss
can level off. We keep both. The plan needs a cover that stops ultraviolet, whatever the orbit.

**Factories (CI-39).** With the present link of about 3%, replacing worn collectors at 1 TW takes 2,180 factories (1,340–3,580) at 0.70 AU and
1,680 (950–2,910) at 0.81, for a life of 10–25 years at 0.70. The site says 700, from the older 8–13% link. Half the life doubles the number.

## Can a test tell the orbits apart?

Yes, but not by copying the two orbits. Two groups of 36 samples at 2.04 Suns and 375 K and at 1.52 Suns and 345 K would lose only about 1%
in a year and show a ratio of 1.6 with a chance of 41%. A grid of three temperatures and three light levels up to 5 Suns, fitted together,
does it in a year:

| Design, sample spread 0.4 (assumed) | Error of ln(ratio) | Chance to show more than 1.11 if the ratio is 1.34 / 1.6 / 2.5 |
|---|---|---|
| Two runs, 8 samples a cell (**proposed**) | 0.095 | 63% / 99% / 100% |
| Two runs, 16 a cell | 0.067 | 88% / 100% / 100% |
| Only up to 2.4 Suns, two runs, 8 a cell | 0.165 | 31% / 72% / 100% |
| Half a year | 0.142 | 38% / 83% / 100% |
| Spread 0.87, as in one published test | 0.152 | 34% / 78% / 100% |

Drawing 400 whole tests and fitting each gives a spread of 0.086 against 0.095 from the formula. A year at 5 Suns is 12% of the light of 20 years at
0.70 AU, so the test measures the rate of wear and not its end. **It cannot measure the share of wear that ignores distance**, which decides most.

## What it changes in the plan

- **Orbit row (rq-1-19): keep about 0.81 AU.** No need to wait for the test.
- **Correct the trigger.** The power of –0.4 belongs to 0.65 against 0.70 AU. For 0.81 against 0.70 it is **–0.7** (life ratio 1.11; A-037 gives –0.28 to 1.65 as its range), and against 0.65 it is –0.6. Proposed text: "film at 0.81 AU lasts less than 1.1 times as long as at 0.70, or more than about 80% of units are lost to causes that ignore distance, or film lasts beyond about 45 years at 0.70".
- **The film test moves from choosing the orbit to proving the life.** Buy it for covers and life, which set the number of factories.
- **New bet: every film carries a cover that stops ultraviolet, and cells without silicone.** Reconsider if a bare film loses less than 0.7% in 10,000 sun hours at 345 K (20% in 20 years at 0.81 AU, if even).
- **New work:** an estimate of the share of units lost to causes that ignore distance (failures, electronics, dust).

**Proposed issues**
1. The plan's trigger for the orbit uses the tie of another pair of orbits (above).
2. No source supports a collector life of 10–25 years (`bom-2-1`); the lamp tests of thin film cells we found are more than 100 times too short.
3. rq-1-9 gives 10¹⁰–10¹¹ protons per cm² a year above 10 MeV at 1 AU. The ESP model gives a median of 2.6×10⁹ and 2×10¹⁰ at the 90% level for one active year.
4. The number of factories on the site rests on a link efficiency that has since been cut to about 3%.

## Site updates needed

Rows S-12 and S-14 of `SITE-UPDATES.md` are confirmed: film life belongs in the orbit trade simulator, and 250–340 K does not fit (345 K at 0.81 AU). S-01, S-02 and S-04 keep 0.81 AU. New rows:

| `file:line` | Says now | Should say | Kind |
|---|---|---|---|
| `src/content/research-questions/phase-1/rq-1-19-orbital-location-trade-analysis.md:62` | film lasts 1.8 times as long, power 9% cheaper (4–16%) | 1.5 times (1.2–2.1), 6% cheaper (1–14%) | dated correction |
| same file `:64` | a film test "would settle it" | existing data support the direction; a test gives the size, and cannot see failures that ignore distance | dated correction |
| `src/content/research-questions/phase-1/rq-1-13-thermal-management-inner-solar-system.md`, table "Film life against 0.70 AU" | 0.28 at 0.60 AU, 0.59 at 0.65, 1.76 at 0.81 | 0.45, 0.72 and 1.48 | edit |
| `src/content/research-questions/phase-1/rq-1-1-thin-film-pv-radiation-degradation.md:50` | healing "may partially compensate" | CIGS heals at 1.1 eV, within days at 345 K (time at 400 K assumed), so protons may not set its life at either orbit | edit |
| same file `:60` | mine Parker and Solar Orbiter data | nothing published was found | edit |
| `src/content/research-questions/phase-1/rq-1-9-perovskite-space-qualification.md:55` | 10¹⁰–10¹¹ protons/cm² a year above 10 MeV | 2.6×10⁹ median, 2×10¹⁰ at 90%, in an active year | edit |
| same file `:69` | 10,000+ heat cycles | at most about 100 in the swarm orbit (assumed); 10,000 fits low Earth orbit | edit |
| `src/content/research-questions/phase-2/rq-2-2-membrane-long-term-degradation.md:55` | "the longest film test we read ran 1,000" | about 17,600 sun hours for aluminised Kapton (1977), 2,000 for thin film cells | edit |
| `src/content/research-questions/phase-2/rq-2-34-factory-fleet-size.md:47`, `src/lib/explore/CONSENSUS-ISSUES.md:433` | 200,000 collectors, 700 factories for wear | about 2,200 (1,300–3,600) at 0.70 AU, 1,700 (950–2,900) at 0.81 with the 3% link; the bet of 2,600 needs a new look | dated correction |
| `film/PHASING.md:16` | 530 factories for replacements | the same | dated correction |

Search terms: `film test`, `film life`, `wear`, `10–25 years`, `700 factories`, `annealing`, `protons/cm²`.

## Limits

- Wear is a sum of separate parts. Light, heat and particles together may do more; that would favour 0.81 AU.
- Heat values come from perovskite cells on the ground. Kapton and CIGS under ultraviolet against temperature: not found.
- The costs are those of A-037 and carry its limits. Nothing here is a flight result.
- Publishers refused several papers, so some sources are abstracts only (marked in `papers.yaml`). Two literature servers of the project did not start.
- The 0.61 eV of A-037 was seen in a search summary only and still sets the upper end of one range.

## Rerun

`cd publications/scripts && python run_film_ageing.py` (28 s, one core, writes `results.json`); tests: `pytest tests/test_film_ageing.py`.
Seeds 1 and 17; 40,000 draws or another seed change no median by more than 0.001.

## Design (2026-12-25, written after the search and before the code)

**Decision.** Does the swarm stay at the proposed 0.81 AU, and does it need a film test first?

**What would change it**
- wear that hardly depends on distance: at 0.81 AU film lasts less than 1.11 times as long as at 0.70 AU (tie in A-037, `life_to_tie`);
- film that lasts so long at 0.70 AU that wear no longer matters (A-037: about 50 years);
- a test that cannot tell the two orbits apart in a feasible time.

**Quantities.** (1) Sun hours, ultraviolet, vacuum ultraviolet, protons, temperature and heat cycles at 0.65, 0.70, 0.81 and 1.0 AU over
10 and 25 years. (2) Life at 0.81 against 0.70 AU, for each way of wearing out apart and for mixes. (3) Cost per MWh and collectors built
a year from `swarm_orbit_model.compare`, same draws at both distances. (4) Standard error of the test, from its own design matrix.

**Equal terms.** Same film, prices, draws and definition of life at both distances. Wear that ignores distance counts at both.

**Left out, and the direction.** Dust and arcing rise towards the Sun (favours 0.81). Better covers can remove ultraviolet wear at both
distances (favours 0.70). Ageing of the emitter lasers is counted with the film (unknown).

**Hand calculation**
- Light is 1.339 times stronger at 0.70 than at 0.81 AU. With 375 against 345 K, an activation energy of 0.25 eV adds a factor 1.96 and 0.6 eV a factor 5.
- Light with p = 0.9 and 0.25 eV: life at 0.81 is 1.30 x 1.96 = 2.5 times that at 0.70. Light alone, no heat: 1.16 (p = 0.5) to 1.34. Protons, r^-2: 1.34.
- 30% of the wear independent of distance, the rest split evenly over light, heat and protons: about 1.6.
- With that mix the tie (1.11) needs about 80% of the wear to ignore distance.
- Damage that heals with 1.1 eV (CIGS): if 400 K heals it in half an hour, 345 K takes about 4 days. Both are short against years, so it drops out at both.
