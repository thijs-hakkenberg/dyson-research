# Test protocol: does thin solar film wear out faster at 0.70 AU than at 0.81 AU?

Written 2026-12-25 for a laboratory that knows nothing about this project. Status: proposal, nobody has been asked. Values marked
"assumed" are our judgement. Calculation: `publications/scripts/film_ageing_model.py`.

## 1. Question

A large number of thin film solar collectors would circle the Sun at 0.70 or 0.81 AU for 10 to 25 years. Nearer the Sun there is more light, and
the film is hotter: about 2.04 Suns and 375 K against 1.52 Suns and 345 K.

> **How many times longer does the film last at 0.81 AU than at 0.70 AU?** We call this number R.

At R = 1.11 both orbits cost the same. We expect 1.8 to 4.6 for wear by light and heat, from perovskite cells and from covers. No measurement on
the films below was found. The test also gives the rate of wear itself, which sets how often collectors must be replaced.

The test sees wear by light, heat and protons. It does not see failures, dust or folding damage.

## 2. Samples

| Set | Material | Exposed (two runs) | Controls |
|---|---|---|---|
| A | CIGS cell on polyimide, under a cover that stops ultraviolet | 144 | 48 |
| B | Perovskite cell without methylammonium, same cover | 144 | 48 |
| C | Thin III-V cell, no silicone | 144 | 48 |
| D | Bare substrate and cover films: Kapton, clear polyimide (CP1 or like it), coated clear polyimide, 30–50 µm glass | 36 strips of each | 12 of each |

- Cells of about 2 × 2 cm, connected, from one batch per run. Two batches, so that the result does not hang on one.
- If money is short, run A and D first.
- Controls: a third in the dark at each temperature in the same vacuum (heat alone), and some in dry nitrogen at room temperature (drift of the instrument).
- Measure every sample before the test, discard the worst 10%, and place the rest by lot.

## 3. Exposure

**Main grid.** Each run holds nine combinations with 8 cells of each set:

| | 345 K | 375 K | 395 K |
|---|---|---|---|
| 1.5 Suns of ultraviolet | 8 | 8 | 8 |
| 2.4 Suns | 8 | 8 | 8 |
| 5 Suns | 8 | 8 | 8 |

- **Light:** 200–400 nm, 1 Sun = 120 W/m², spectrum compared with ASTM E490 and reported in bands. All levels come from one beam; metal meshes make the lower two. A drift of the lamp then hits all levels alike.
- **Visible light:** cells kept near their working point under the same visible light in all nine places (about 1 Sun, assumed). A side group of 8 at 2 Suns shows whether visible light adds wear, which matters for perovskite.
- **Vacuum:** below 10⁻⁴ Pa, oil-free pumps, cold trap, a witness plate for contamination and a gas analyser. Ultraviolet bakes contamination on to surfaces.
- **Temperature:** measured on the cell, held within 2 K.
- **Length:** one year per run, 8,766 h. That is 43,800 sun hours at 5 Suns, or 12% of the light of 20 years at 0.70 AU.

**Side tests**
1. **Vacuum ultraviolet** (115–200 nm, 2–4 Suns) together with ultraviolet on sets A and D, 1,000 h at 345 and 375 K. Ten years at 0.70 AU bring about 69 MJ/m² between 40 and 200 nm.
2. **Protons.** 50 keV, 500 keV and 5 MeV on sets A to C, at 10¹², 10¹³ and 10¹⁴ per cm², half before and half after 1,000 h of light. Then hold at 345 and 375 K and follow the recovery for 30 days. For ten years at 0.70 AU we estimate 10¹² per cm² above 1 MeV, and about 1.6 × 10¹³ above 50 keV (extrapolated, assumed). Keep the flux low enough to heat a cell by less than 5 K.
3. **Folding and heat cycles.** Fold set D once over a 1 mm radius before and after exposure. Then 100 cycles between 200 K and the test temperature. The orbit has no eclipses; 100 is a high guess for 25 years.

## 4. How far may the test be speeded up?

- At most 5 Suns of ultraviolet and 395 K in the main grid. Above that, other chemistry may start; glues in space cells are known to do this.
- **Check that dose counts and not strength.** Compare samples at equal dose: 1.5 Suns after 12 months, 2.4 after 7.5 and 5 after 3.6. Fit loss ∝ light to a power p. In 62% of 223 published cases p was 1; most others lay between 0.5 and 1. The grid gives p within ±0.11 (one standard error).
- **Check that heat only speeds things up.** The three temperatures must lie on one straight line (log of the rate against 1/T), and the curves of loss against dose must have the same shape. The energy comes out within ±0.03 eV.
- **Check a higher level.** Eight cells of set A at 10 Suns and 375 K for three months. If they fit the line, later tests may use it.
- If a check fails, use only the levels that agree and say so. Do not extrapolate through a change of mechanism.

## 5. Measurements

| What | When |
|---|---|
| Power, voltage and current of each cell, in the vacuum, same lamp and reference cell | weekly for a month, then monthly |
| Lamp spectrum and strength at five places | weekly |
| Full current–voltage curve in simulated sunlight, spectral response | 0, 3, 6 and 12 months; two cells per place are taken out at 6 months and not put back |
| Solar absorption and heat emission, transmission 250–2500 nm (set D) | 0, 3, 6, 12 months, in vacuum if possible: air bleaches some films |
| Strength, stretch, cracks, shrinkage (set D) | 0 and 12 months |
| Pictures by electroluminescence; microscopy of failed cells | 0, 6, 12 months |

A single power reading must repeat within 0.5%. That is as important as the number of samples: at 1.5 Suns and 345 K a film with a life of
20 years loses only 0.4% in the year.

## 6. How many samples

We fit ln(rate) = a + p ln(light) – E/kT and compute ln R = 0.292 p + 2.69 E (E in eV). The standard error follows from the grid with these
values: spread between samples 40% (assumed; six cells in one published test gave 87%, polymer pairs about 15%), dose of a run 10% and
transmission of a mesh 3% (assumed), reading 0.5%, film life 20 years.

| Design | Error of ln R | Chance to show R above 1.11 if R is 1.34 | if 1.6 | if 2.5 |
|---|---|---|---|---|
| One run | 0.134 | 41% | 86% | 100% |
| **Two runs, 8 samples a place** | **0.095** | 63% | 99% | 100% |
| Two runs, 16 a place | 0.067 | 88% | 100% | 100% |
| Two runs, spread 87% | 0.152 | 34% | 78% | 100% |
| Two runs, nothing above 2.4 Suns | 0.165 | 31% | 72% | 100% |
| Only the two orbits side by side, 36 each | 0.256 | 18% | 41% | 94% |

So the grid is needed; copying the two orbits is not enough. Taking two cells out at 6 months lowers the last column of data to 6 a place; use
10 a place at the start if the budget allows. Work out the spread after three months and add a third run if it is above 60%.

## 7. Pass and fail marks

All limits are one-sided at 95%. Fix them before the start.

| Result | Meaning |
|---|---|
| Lower limit of R above **1.25** | 0.81 AU stays, even if half of all losses have nothing to do with distance |
| Lower limit between 1.11 and 1.25 | 0.81 AU stays only if few units fail for other reasons (below 30% at 1.17) |
| Upper limit below **1.11** | the reason for 0.81 AU falls: choose again with the measured value |
| 1.11 inside the limits | undecided: one more run |
| Loss at 5 Suns and 375 K below **1%** after a year, and loss still even | film may last beyond 50 years at 0.70 AU: distance no longer matters much, choose the orbit on other grounds |
| Loss there above **5%** | life below 10 years at 0.70 AU: more replacement than planned, look for a better cover first |

With two runs, a true R of 1.6 passes the first mark in 83% of cases and 2.0 nearly always. A film of 20 years shows 2.4 ± 0.3% where one of 50 years
shows 1.0 ± 0.2%, if the loss grows evenly.

## 8. Time and cost

| Step | Months |
|---|---|
| Samples, chamber trials, dose check | 6 |
| Run 1 (first look at 3 months, first estimate of R at 6) | 12 |
| Run 2, in a second chamber at the same time, or after run 1 | 0 or 12 |
| Analysis and report | 3 |

**21 months with two chambers, 33 with one.**

| Cost | Estimate, thousand $ | Basis |
|---|---|---|
| Lamp and chamber, 730 days | 250–1,200 | $344–1,650 a day for solar simulators on a [university rate sheet](https://engineering.case.edu/sites/default/files/2507-SDLE-IndustrialRateSheet_0.pdf) (2025, in air). Assumed to hold for vacuum; it may be more |
| Staff, running the test and reporting | 100 | $125 an hour from the same sheet, 830 hours assumed |
| 576 cells and films | 60 | $100 each, assumed |
| Proton beam | 50 | assumed |
| Reserve, 30% | 140–420 | assumed |
| **Total** | **about 600–1,800** | rough |

## 9. Where it could be done

Public pages or papers of these places describe the capability. We have not asked whether they are free or willing.

| Type | Example | Published capability |
|---|---|---|
| Ultraviolet, vacuum ultraviolet and particles together | DLR Complex Irradiation Facility, Bremen | [electrons and protons of 1–100 keV with light on 60 × 60 mm, 80 K to about 400 °C](https://arxiv.org/abs/1407.6238); good for the side tests, too small for the grid |
| Long ultraviolet runs on cells | NASA Marshall Space Flight Center | [spots of 10–60 cm, 4–5 Suns, runs beyond 8,000 sun hours, protons and electrons](https://ntrs.nasa.gov/citations/20150022334) |
| Accelerated ultraviolet and heat ageing with gas analysis | ESA materials laboratory, ESTEC | several vacuum chambers, listed on its public page |
| Combined radiation on polymers | Boeing radiation laboratory | [protons, electrons and ultraviolet together](https://ntrs.nasa.gov/citations/20010072172) (2001; present state unknown) |
| Protons of 10 keV to 10 MeV | TIARA, Takasaki | used in published tests of thin film cells |

Follow ECSS-Q-ST-70-06C for ultraviolet and particle tests of space materials.

## 10. What to hand over

Raw current–voltage curves, lamp logs, temperatures and sample histories in open files; failed samples kept; the fit repeated by somebody who
did not run the test. Report a null result in the same way.
