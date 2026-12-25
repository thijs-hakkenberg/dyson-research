# Paper 04: do the sources exist, and do the numbers follow? (A-032)

## Short answer

**No. Paper 04 (version B) should carry a warning on the site until it is revised.**

- Of 20 outside references, **11 are correct, 5 have wrong details and 4 could not be found**. The audit had counted four wrong and two missing.
- **Eight statements are not backed by the source they cite.** The clearest: "metal parts" printed in parabolic flight were polystyrene; "over 300 samples"
  in the levitator on the ISS is at most 54; silicon of "4N-5N" purity is 6N in the source.
- **The gravity threshold does not follow from the paper's own equation.** For the 1 mm droplet it names, 0.5 mm/s needs about 0.002 g, not 0.05-0.15 g.
  The printed range fits droplets of 0.1-0.2 mm, a size the paper never states.
- **The mass table adds up to 291-408 t, not 340-430 t.** "Lowest mass" also contradicts the paper's own net penalty of 10-15 t.
- No code belongs to the paper. Nothing can be rerun; the few calculated numbers were recalculated by hand here.
- What survives: containing tonnes of melt without gravity is unproven, some gravity helps slag to separate, and there are almost no data between 0.01 and 0.2 g.

## Design, hand calculation, and what would change the plan

Each reference was looked up in Crossref, arXiv or NASA's report server, then on the web. A claim counts as supported only if the abstract or text that could be opened says it.
Plan-changing result, from the task: a printed result falls. It did.

Hand calculation with the paper's Eq. 1 (v = 2 r² Δρ g / 9 μ): r = 0.5 mm, Δρ = 3,000 kg/m³, μ = 0.006 Pa s (assumed), g = 0.0981 m/s². That gives 2.7 mm/s at 0.01 g. The paper
prints 0.1-1 mm/s. The script confirms this and adds the drag of faster droplets.

## References

"Seen" is what was opened: record (bibliographic entry only), abstract, or text.

| Key | Verdict | Right details, or what was searched | Proof | Seen |
|---|---|---|---|---|
| ratke1995 | correct | | doi.org/10.1016/0927-796X(95)00180-8 | record |
| dangelo2021 | correct | later in Additive Manufacturing 47, 102349 (2021) | arxiv.org/abs/2102.09815 | text |
| todaro2020 | correct | later in Additive Manufacturing 37, 101632 (2021) | arxiv.org/abs/2008.04485 | text |
| akay2025 | correct | | doi.org/10.1038/s41557-025-01890-0; PMC12580345 | text |
| romerocalo2022 | **wrong details** | vol. 8, **article 32**, not pp. 1-10; the key misspells the name | doi.org/10.1038/s41526-022-00212-9; PMC9359988 | abstract |
| fornies2021 | correct | later in Solar Energy 220, 354-362 (2021) | arxiv.org/abs/2101.08019 | text |
| freitas1982 | correct | | ntrs.nasa.gov/citations/19830007077 | record |
| metzger2013 | correct | | doi.org/10.1061/(ASCE)AS.1943-5525.0000236; arXiv 1612.03238 | text |
| dold1997 | **wrong details** | Dold, **Cröll**, Benz, J. Crystal Growth **183(4), 545-553, 1998** | doi.org/10.1016/S0022-0248(97)00485-5 | record |
| luo2023 | **not found** | the printed volume and article number belong to Gwon et al. on stainless steel (doi.org/10.1016/j.actamat.2022.118612). Title and authors searched in Crossref and on the web | | |
| nasa2020eml | **not found** | title searched in NASA's report server and on the web | | |
| hall2006 | **not found** | the book of that title is by Messerschmid and Bertrand (1999), not edited by Genta. Searched in Crossref and on the web | | |
| schwandt2012 | correct | | doi.org/10.1016/j.pss.2012.06.011 | record |
| plachta2016 | **wrong details** | Plachta, Johnson, Feller, "Zero boil-off system testing", **Cryogenics 74, 88-94, 2016**. No J.E. Robinson; TM-2016-219052 not in NASA's server | doi.org/10.1016/j.cryogenics.2015.10.009; ntrs.nasa.gov/citations/20150023072 | abstract |
| sanders2013 | correct | | doi.org/10.1061/(ASCE)AS.1943-5525.0000208 | record |
| sowers2016 | correct | | doi.org/10.1016/j.spacepol.2016.07.004 | record |
| lauretta2024 | **wrong details** | vol. 59, **no. 9, pp. 2453-2486** | doi.org/10.1111/maps.14227 | abstract |
| mikellides2014 | **wrong details** | real title: "Magnetic shielding of a laboratory Hall thruster. I. Theory and validation". The printed words on "containment scaling" are not in it | doi.org/10.1063/1.4862313 | abstract |
| benaroya2002 | correct | | doi.org/10.1061/(ASCE)0893-1321(2002)15:2(33) | abstract |
| ellery2022 | **not found** | Crossref (hardly covers this journal for 2022), NASA's server, the author's university pages, two web searches. It may exist: the journal's own index could not be opened | | |
| hakkenberg2026consensus | own paper | in preparation; the title differs from that of Paper 03 | | |

## Does the source say it?

Lines are in `publications/drafts/04-microgravity-metallurgy/04-microgravity-metallurgy-b.tex`.

| Claim (line) | Verdict | What the source says |
|---|---|---|
| Magnet improves electrolysis up to 240%, drop tower (94) | holds with limits | yes, for **current density** at one electrode and voltage (160.7 to 385.3 mA/cm²), not "efficiency"; that it "eliminates the primary barrier" is the paper's own step |
| Metal parts printed in parabolic flight, as good as at 1 g (86) | **wrong** | polystyrene powder; metal "would require significant modifications". That samples are alike with and without gravity holds |
| Ultrasound gives grains like those from gravity-driven convection, so works in microgravity (90) | **wrong** | shows finer grains in steel; nothing on gravity |
| Over 300 samples processed as of 2025 (75) | **wrong** | ESA: batches of 18, "currently working with its third batch" ten years after launch: at most 54 (esa.int, "Electromagnetic Levitator turns ten"). A 1995 review cannot support a count for 2025 |
| Levitator samples of about 1 cm³ (55) | **wrong** | the paper's own 6-8 mm is 0.11-0.27 cm³ |
| 4N-5N silicon is enough, 15-20% (163) | **wrong** | source: 99.9999% (6N), cells of 18.4-20.8% |
| The only silicon float-zone experiment in space, about 6 minutes (161) | **wrong** | the source's title is on magnetic fields and names no flight. Others flew: Cröll et al. 1986 (10.1016/0022-0248(86)90416-1), TEXUS 36 (ntrs.nasa.gov/citations/19990079793) |
| Containment power grows unfavourably with mass (55) | **no evidence** | the source is on wall erosion in thrusters |
| Slag and metal mixtures behave in a complex way (135) | **no evidence** | cites float-zone silicon and a paper that was not found |
| Module masses of 15-23 t (236) | **no evidence** | the source is on lunar bases |
| Bennu as feedstock (296), bootstrapping (53), boil-off (342), lunar resources (323) | holds as background | abstracts or records fit; no numbers taken from them |

## Do the numbers follow?

| Claim (line) | Verdict | Recalculated |
|---|---|---|
| 1 mm droplet at 0.01 g: 0.1-1 mm/s (139) | **wrong** | 2.3-4.6 mm/s; 1.9-3.2 with drag |
| mm droplets at 1 g: 1-10 cm/s (137) | holds | 6-9 cm/s for 1 mm, 12-16 for 2 mm, with drag. Eq. 1 itself gives 23 cm/s or more and is not valid there |
| At 0.05 g separation takes about as long as on Earth (139) | **wrong** | 20 times slower by Eq. 1, 8 times slower for a 1 mm droplet with drag |
| Slag needs 0.05-0.15 g, from v > 0.5 mm/s (178) | **wrong as derived** | needed gravity: 0.002 g at 1 mm, 0.007 at 0.5 mm, 0.046 at 0.2 mm, 0.18 at 0.1 mm, 0.73 at 0.05 mm |
| Grashof number about 10⁶ at 0.01 g (149) | **wrong** | 1-4 x 10⁸; the conclusion (convection works) gets stronger |
| 50 m at 1.4 rpm gives 0.1 g | holds | 0.11 g |
| Mass of C 340-430 t (232, 260) | **wrong** | the rows add up to 291-408 t |
| C has a net penalty of 10-15 t, yet the lowest mass (232, 234) | **wrong** | both cannot be true; the stated error is ±30%, so A and C cannot be told apart |
| Containment power 1-10 MW, growing with m^(2/3) (153) | **no evidence** | no calculation or source |
| Programme of $550-810M is 1-1.6% of $50B (323) | arithmetic holds | the station was estimated at $10-15B elsewhere in the project; then it is 4-8% |
| "Parameters fully specified in the text" (66) | **wrong** | droplet size as radius or diameter, viscosity and expansion are missing |
| Results reproduce from archived code | **no evidence** | `INPUTS.md` says no code was planned. `smelting_sim.py` is from November 2026, answers another question (rq-0-56), and gives none of these numbers |

Assumed here: melt viscosity 0.005-0.007 Pa s, density 7,000 kg/m³, expansion 0.8-1.6 x 10⁻⁴ per K, density difference 3,000-4,200 kg/m³.

## Problems by weight

1. **The 0.05-0.15 g threshold rests on an unstated droplet size.** Smallest change: state the size. At 0.1-0.2 mm the range is roughly right, and then droplet size is what an experiment must measure.
2. **The architecture is not the lightest.** Change: correct the sum, drop "lowest mass", and argue from feasibility.
3. **Four references may not exist.** Change: remove them with the claims that lean on them.
4. **Eight claims say more than their source.** Changes below.
5. **The "consensus" behind it is thinner than stated.** The conclusion of rq-0-11 was written from Claude's proposals only (see `../paper03-recount/SUMMARY.md`).
6. **The project's own later study points another way.** In `../smelting-routes/results.json` melting with flux meets the sulfur and purity limit in 1-4% of cases, and hydrogen treatment before melting in 92-100%. This is a model, not a test.

## Corrections, ready to apply to a next version

| Line | Old text | New text | Why |
|---|---|---|---|
| 37, 178 | "0.05-0.15g" (threshold) | "0.05-0.15g if slag droplets are 0.1-0.2 mm across; about 0.002g would do for 1 mm" | Eq. 1 |
| 37, 232 | "adding only 10,000-15,000 kg net penalty" | keep, but drop "lowest mass" (next row) | contradiction |
| 234 | "Best performance at lowest mass and risk." | "Its mass cannot be told apart from Architecture A within the ±30% uncertainty; it is preferred because smelting in A has no demonstrated route." | table |
| 260, 232, 275 | "340-430" | "291-408" | sum of the rows |
| 53 | `\cite{freitas1982,metzger2013,ellery2022}` | `\cite{freitas1982,metzger2013}` | not found |
| 55 | "of order 1 cm³" | "of 0.1-0.3 cm³" | 6-8 mm |
| 55 | "scale unfavorably with sample mass \cite{mikellides2014}" | "are expected to scale unfavorably with sample mass (our assumption)" | source is on thrusters |
| 66 | "are fully specified in the text" | "are estimates made by hand; they are recalculated in publications/scripts/paper04_recheck.py" | |
| 75 | "over 300 samples ... \cite{ratke1995,nasa2020eml,luo2023}" | "about three batches of 18 samples" with the ESA page as source | |
| 86 | "they produced metal parts in parabolic flight campaigns with quality comparable to 1g reference samples" | "they produced polystyrene parts in parabolic flight that were similar to parts made at 1g; metal would need a changed process" | source |
| 90 | "comparable to those achieved through gravity-driven convection. This finding is significant because it demonstrates ..." | "on Earth. Whether this works without gravity has not been tested." | source |
| 94 | "enhance water electrolysis efficiency in microgravity by up to 240%"; "eliminates the primary barrier" | "raise the current density of water electrolysis in microgravity by up to 240%"; "may remove a main barrier" | source |
| 94 | "validated in drop-tower experiments \cite{romerocalo2022}" | "after earlier drop-tower experiments on bubbles \cite{romerocalvo2022}" | source |
| 135 | `\cite{dold1997,luo2023}` | remove; mark as unsupported | |
| 139 | "approximately 0.1-1 mm/s"; "At 0.05g, separation timescales approach terrestrial values" | "approximately 2-3 mm/s"; "At 0.05g separation is about 8 times slower than on Earth for 1 mm droplets and 20 times slower for small ones" | Eq. 1 with drag |
| 149 | "approximately 10^6" | "of order 10^8" | Eq. 2 |
| 153 | "(estimated 1-10 MW continuous)"; "scales as m^{2/3}" | "(1-10 MW is an assumption, not calculated)" | no basis |
| 161 | "The only space-based float zone silicon experiment \cite{dold1997} (sounding rocket, ~6 minutes) was" | "Float-zone silicon has been grown on sounding rockets, for example on TEXUS 36; these flights were" and cite NTRS 19990079793 | source |
| 163 | "4N-5N purity may be sufficient for viable solar cells (15-20% efficiency)" | "upgraded metallurgical silicon of 6N purity gives cells of 18-21%" | source |
| 208 | `\cite{hall2006}` | remove | not found |
| 236 | "15-23 tonnes per pressurized module \cite{benaroya2002}" | remove the reference; mark the figure as unsupported | source |
| 323 | "1-1.6% of the ... \$50B" | "4-8% of the \$10-15B estimate for the station" | the same project estimate as in rq-0-11 |
| bibliography | romerocalo2022, dold1997, plachta2016, lauretta2024, mikellides2014 | details from the table above | |
| bibliography | luo2023, nasa2020eml, hall2006, ellery2022 | remove. For ellery2022, restore if the author can show it | not found |

No replacement is proposed for the missing ones. Three real papers on neighbouring subjects turned up, and only their bibliographic records were read: Soellner and Aicher 2022
(10.1007/978-3-030-89784-0_3), Mohr et al. 2023 (10.1038/s41526-023-00281-4), and Williams and Beckermann 2022 (10.1007/s11661-022-06909-6). Read them before citing.

## How it was attacked

- **Radius or diameter?** With 1 mm as the radius the speed is four times higher, so further from the printed value.
- **Is Stokes too generous?** With drag the droplet still moves at 1.9 mm/s or more. The printed range stays out of reach.
- **Could the mass sum hold?** Not with any choice inside the printed rows: 340 t is reachable, 430 t is not, and the low end is 291 t.
- **Were the missing references only badly indexed?** Two to four searches each. Only for Ellery is that plausible.

## Limits and what was not checked

- For six references only the bibliographic record was seen, so whether their text supports the general statements is open (ratke, freitas, dold, schwandt, sanders, sowers).
- The scaling table's demonstrated values (electrolysis at 10 mL/h, 0.5 kg parts, 0.1 m² films) have no source and were not traced. It also compares grams per batch with tonnes per hour.
- The masses and power of the subsystems were only added up, not judged.
- The droplet sizes real asteroid slag would form are unknown. That is the deciding number.

## What it changes in the plan

The range 0.05-0.15 g also stands in the technology readiness data as the condition to test (T07). It is not refuted, but its basis is a droplet size nobody wrote down.
The bet: keep 0.05-0.15 g as the test range and add droplet size as a measured outcome. Trigger: droplets above 0.5 mm in a melt test, then far less gravity is enough; droplets below
0.1 mm, then this range is not enough.

## Site updates needed

| Where (site repository) | Says now | Should say | Kind |
|---|---|---|---|
| `src/content/publications/index.yaml:32-39` (Paper 04) | no note | note: "Checked in December 2026: four sources could not be found, several say something else, and the gravity threshold and station mass do not follow. It needs a revision before anyone cites it." | notice |
| `src/content/blog/research-resolutions/resolution-microgravity-metallurgy-scaling.md:31,43` | needs at least 0.01-0.05g; 340,000-430,000 kg | the needed gravity depends on droplet size (0.002 g at 1 mm, 0.18 g at 0.1 mm); the parts listed in Paper 04 add up to 291-408 t | dated correction |
| same post `:56` | "Version B, under review" | "Version B, needs a revision" with a link to the publications page | edit |
| `src/content/blog/research/feasibility-reassessment-march-2026.md:44` | same threshold and mass | same correction | dated correction |
| `src/content/blog/announcements/pre-outreach-preparation-complete.md:45` | "quantitative Gate 1 criteria", score 3.67 | add that the check of December 2026 found missing sources and wrong numbers | dated correction |
| `src/content/validations/index.yaml:221` (val-010) | outdated since October, for another reason | add the mass sum and threshold as a third entry | edit |

Proposed issue: `src/lib/data/phase-0-readiness.json:1109` requires 0.05-0.15 g without a droplet size.
SITE-UPDATES.md has no row on Paper 04. Searched: `microgravity-metallurgy`, `Paper 04`, `0.05-0.15 g`, `340,000`, `240%`, `300 samples`, `slag flotation` in src, static/content, film and reconciliation.
Pages with "240% current density" (rq-0-33 and three posts) are right and need no change.

## Reproduce

    python publications/scripts/paper04_recheck.py      # about 1 s, writes results.json
    cd publications/scripts && pytest tests/test_paper03_04_rechecks.py

The reference checks were made by hand in December 2026. nature.com could not be fetched; those two papers were read through Europe PMC.
