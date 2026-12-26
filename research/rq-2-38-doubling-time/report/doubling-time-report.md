# Doubling time of self-expanding industry: first evidence pass (rq-2-38)

26 December 2026. Rapid review by one AI reviewer. It is not a completed PRISMA review; see Limits.

## Answer

**No evidence found here supports a self-funded doubling time of 1 to 2 years.** Single sectors have grown that fast, but always on equipment, energy, labour and money from a much larger economy. Where the installed equipment of a whole economy was counted, the fastest doubling time was about 7 years.

- **Fastest sector:** US aircraft factory floor space, about 1.1 years over 3.7 doublings (prewar to 1943).
- **Longest fast run:** world solar capacity, about 1.9 years over at least 17 doublings (1975 to 2014), starting from under 1 MW. The plan needs 38.
- **Whole equipment stock:** 7.3 years for US machine tools (1940 to 1945), 10.1 for German machine tools (1938 to 1945) and 16.6 for world machinery (2000 to 2019). None completed three doublings.
- **Not found:** any measured, mass-based value of Pₑ or of closure for a real plant. This is the main gap.

## What this means for the plan

| Test in the brief | Result |
| --- | --- |
| Lower end of the prediction interval for T is above 5 years | Not met. The P10 is 4.3 years for whole equipment stocks and 0.7 for single sectors. Both rest on very few systems. |
| T of 1 to 2 years for at least three doublings without outside supply | Not met. The pace has occurred; the independence from outside supply has not. |
| No system above about 90% closure by mass | Undecided. No measured closure by mass was found. |
| Quality falls measurably per generation | Undecided. No measured series was found. |

Until better data exist, treat 1 to 2 years as an assumption and run the model over a range. At a constant pace, 38 doublings take:

| Doubling time | Precedent | 38 doublings |
| --- | --- | --- |
| 1.1 years | wartime aircraft floor space | 41 years |
| 2.2 years | solar module output, 1990 to 2010 | 84 years |
| 7.3 years | US machine tool stock, wartime | 276 years |
| 16.6 years | world machinery | 630 years |

## Table for the model

Percentiles are given only where at least three systems exist. They are log-normal prediction intervals and exploratory. Blank means no value was found. The CSV has the same rows with notes.

| Class | Quantity | P10 | P50 | P90 | Range seen | Systems / sources |
| --- | --- | --- | --- | --- | --- | --- |
| M+D | T, whole equipment stock (years) | 4.3 | 10.7 | 26.4 | 7.3 to 16.6 | 3 / 2 |
| M+D | T, fastest run per sector (years) | 0.7 | 4.5 | 27.6 | 1.1 to 36.2 | 7 / 3 |
| M+D | P, one forming machine (kg/kg/yr) |  |  |  | 14 to 183 | 2 / 1 |
| M+D | r × Pₑ achieved, whole stock (per year) |  |  |  | 0.075 to 0.30 | 2 / 5 |
| M+D | Pₑ, C by mass, d |  |  |  |  | 0 / 0 |
| S | P, lunar industry (kg/kg/yr) |  |  |  | 2.6 to 3.2 | 1 / 1 |
| S | Pₑ, lunar seed factory (kg/kg/yr) |  |  |  | 1 | 1 / 1 |
| S | C by mass |  |  |  | 0.90 to 0.96 | 1 / 1 |
| S | T (years) |  |  |  | 1 to 2 | 2 / 2 |
| A | T |  |  |  |  | 0 / 0 |

Do not use the second row as a self-funded T. It takes the best period of each sector on purpose, and every sector was supplied from outside. For d, stock studies assume a machinery life of about 30 years, or 0.033 per year; that is an assumption, not a measurement.

## Productivity

**One machine is fast; the whole chain is slow.** [Shubov 2021](https://arxiv.org/abs/2110.15198) uses maker data to show that a pipe or plate machine handles its own weight in about 2 days, and a nut-making machine in 10 to 26 days, at 20 hours a day. That gives P of about 183 and 14 to 37. Each figure covers one forming step on finished metal. It leaves out mining, smelting, power, casting, assembly and electronics.

**Across all machinery, the share turned back into machinery is small.** The International Energy Agency puts machinery at about 20% of steel demand and 15% of steel in use ([IEA roadmap](https://iea.blob.core.windows.net/assets/eb0c8ec1-3665-4959-97d0-187ceca189a8/Iron_and_Steel_Technology_Roadmap.pdf), search extract only). With 25 Gt of steel in use in 2008 ([Pauliuk 2013](https://doi.org/10.1021/es303149z), not read in full) and 1,410 Mt of crude steel in 2010:

0.20 × 1,410 / (0.15 × 25,000) = 0.075 per year.

This is an upper bound, because crude steel exceeds finished steel. Less scrapping at 1/30 per year, it gives a doubling time of at least 16.6 years. It shows what economies did, not what a plant devoted to copying itself could do: most machinery makes other goods.

**Wartime shows the highest achieved rate found.** US makers built about 800,000 machine tools from 1941 to 1945 ([Carlsson](https://wiki.opensourceecology.org/images/7/73/Carlsson1.pdf), search extract only), or 0.13 of the average stock per year. The peak rate, in August 1942, was 0.30. Held for good and with nothing scrapped, that peak would double the stock in 2.3 years. By 1944 output was below half the peak ([Santa Clara study](https://www.scu.edu/media/leavey-school-of-business/economics/WWII-and-Potential-Output-0518arev.pdf), search extract only). These are counts, not weights.

No usable equipment mass was found for foundries, steel or aluminium works, semiconductor plants, solar lines, cement or additive manufacturing.

## Growth achieved

| System | Period | What was counted | Doublings | T (years) |
| --- | --- | --- | --- | --- |
| [US machine tools](https://doi.org/10.1111/j.1468-0289.2012.00675.x) | 1940–45 | installed equipment | 0.7 | 7.3 |
| [German machine tools](https://doi.org/10.1111/j.1468-0289.2012.00675.x) | 1938–45 | installed equipment | 0.7 | 10.1 |
| [World machinery](https://doi.org/10.1021/acs.est.3c06180) | 2000–19 | metal footprint of stock | 1.2 | 16.6 |
| [US aircraft floor space](https://webarchive.library.unt.edu/eot2008/20090109083012/http:/www.ndu.edu/inss/McNair/mcnair50/m50c9.html) † | 1939–43 | buildings | 3.7 | 1.1 |
| [Solar manufacturing](https://www.iea.org/reports/the-state-of-clean-technology-manufacturing/analysis) † | 2010–21 | capacity | 3.5 | 3.1 |
| [Solar module output](https://www.eurekalert.org/news-releases/779667) † | 1990–2010 | product | 9.0 | 2.2 |
| [US airframe weight](https://www.ibiblio.org/hyperwar/AAF/VI/AAF-VI-10.html) † | 1940–44 | product | 5.5 | 0.7 |
| [Solar electricity](https://github.com/owid/energy-data) | 2007–11 | energy output | 3.1 | 1.3 |
| [Wind electricity](https://github.com/owid/energy-data) | 1996–2004 | energy output | 3.2 | 2.5 |
| [Nuclear electricity](https://github.com/owid/energy-data) | 1967–75 | energy output | 3.2 | 2.5 |
| [Gas production](https://github.com/owid/energy-data) | 1945–69 | energy output | 3.0 | 8.0 |
| [Oil production](https://github.com/owid/energy-data) | 1900–29 | energy output | 3.3 | 8.7 |
| [Coal production](https://github.com/owid/energy-data) | 1901–2011 | energy output | 3.0 | 36.2 |

† Search extract only; open the page before relying on the figure.

**Output can outrun equipment.** Airframe weight doubled every 0.7 years while floor space took 1.1. More labour, more shifts and converted plants help explain such gaps. A growth curve for output is therefore not a growth curve for equipment.

**Fast growth fades.** World nuclear output doubled in 2.5 years up to 1975, in 5.0 years over the next decade, and has been almost flat since 2005. Wind slowed from 2.9 years (2000 to 2010) to 5.9 (2015 to 2025). Solar slowed from 2.0 to 2.9 over the same periods.

**Longest run.** Installed solar capacity grew about 45% a year from 1975 to 2014, from under 1 MW to about 180 GW ([Louwen 2016](https://doi.org/10.1038/ncomms13728)). That is a doubling time of 1.9 years, or at most 2.2 if it began at 1 MW. It counts the product, not the factories, and overlaps the other solar rows, so it is not pooled.

**Outside supply.** The share of money, parts and labour from outside could not be put in numbers for any case. For energy, solar did depend on outside supply for a time; see Energy limit.

## Closure and copying errors

The only measured closure found is a count, not a mass. The first RepRap printer made 48% of its own parts, fasteners left out ([Sells thesis, Bath](https://researchportal.bath.ac.uk/en/studentTheses/towards-a-self-manufacturing-rapid-prototyping-machine/), abstract only). It cannot make its electronics, motors, metal parts, wiring or hot end ([scaling study](https://arxiv.org/abs/2307.14497)).

The same thesis reports that the child machine made one of its own parts without degeneration. One part from one generation cannot show a trend.

## Published plans against evidence

The NASA seed factory assumes Pₑ = 1 and closure of 90 to 96% (from your brief; not re-read). The lunar plan of [Metzger 2013](https://doi.org/10.1061/%28ASCE%29AS.1943-5525.0000236) implies P of about 3.2 at its own printer speed: 8 printers × 0.5 kg/h × 70% duty on a 7.7 t set. At 0.4 kg/h it is 2.6.

These values are 3 to 40 times the r × Pₑ seen across real equipment stocks. The gap is not proof that the plans are wrong, because those stocks were not devoted to copying themselves. It does show that the plans have no measured precedent.

## Energy limit

**For solar on Earth, energy allows a doubling time of 2 years but only just allows 1.** [Louwen 2016](https://doi.org/10.1038/ncomms13728) puts the energy payback time of silicon systems at about 5 years in 1992 and about 1 year when it was published in 2016. Against the equipment stocks above, energy is the looser limit today.

[Gutowski 2010](https://doi.org/10.1109/issst.2010.5507729) derives the limit for a growing fleet in which each year’s systems start producing the year after they are made. The fleet yields no net energy once yearly growth reaches 1 / payback time. The shortest self-powered T is then ln 2 / ln(1 + 1 / payback time). The last column is the share of the fleet’s yearly output that growth at T = 2 years would use. Both columns are worked out here from the paper’s equations.

| Energy payback time | Shortest T, one-year delay | Shortest T, no delay | Output used at T = 2 years |
| --- | --- | --- | --- |
| 1 year (2016) | 1.0 years | 0.7 years | 41% |
| 2 years | 1.7 years | 1.4 years | 83% |
| 3 years | 2.4 years | 2.1 years | not possible |
| 5 years (1992) | 3.8 years | 3.5 years | not possible |

**What the plan needs.** With a one-year delay, T = 2 years needs an energy payback time below 2.4 years. T = 1 year needs one below 1 year, and at exactly 1 year the whole output goes into growth. A longer delay tightens both.

**The fastest growth is not the most useful.** The paper shows that net energy over the fleet’s life peaks somewhat below the limit. For a payback of 3 years and a life of 25, that is 27% a year, or T of about 2.9 years. At 35% a year the same fleet uses more energy than it makes over all 25 years.

**Fast growth ran on borrowed energy.** At a payback of 5 years, self-powered growth could not have doubled faster than every 3.8 years. Solar averaged 1.9 years over 1975 to 2014. Louwen finds that this growth made the industry a temporary net energy sink. Its best estimate is that solar had repaid that energy before 2012; with low performance, before 2015. The 95% ranges run from 1997 to 2018.

**Estimates by technology.** Gutowski gives critical growth rates, as of 2010, of 80% a year for wind, 32% for solar, 24% for nuclear and 10% for biodiesel. These imply shortest self-powered doubling times of 1.2, 2.5, 3.2 and 7.3 years. They rest on secondary sources and an assumed 25-year life, so they are class A here.

**Do not carry the 1-year figure over to the plan unchanged.** It assumes 1,700 kWh/m² of sunlight a year and a performance ratio of 0.75. The text read does not say that factory equipment is counted, so the true payback may be longer. Collectors near the Sun would have different sunlight, materials and manufacture.

Neither paper’s payback figures include storage. Gutowski expects payback to lengthen once it is counted.

## A correction to the growth formula

T = ln 2 / (r · Pₑ − d) assumes that new equipment works at once. With a delay L between making equipment and using it, the required value rises to r · Pₑ = (g + d) · e^(gL), where g = ln 2 / T. With r = 0.3 and d = 0.05:

| Delay | Pₑ needed for T = 2 years | Pₑ needed for T = 1 year |
| --- | --- | --- |
| none | 1.3 | 2.5 |
| 1 year | 1.9 | 5.0 |
| 2 years | 2.6 | 9.9 |

This is a calculation, not evidence. Build and start-up delay should be a separate input in the model.

## Sensitivity

- **Leaving out each sector in turn** (coal already excluded): P50 for T stays between 2.6 and 4.0 years, and P10 between 0.75 and 1.3.
- **Coal:** without it, P50 falls from 4.5 to 3.2 years and P90 from 27.6 to 11.5.
- **Runs that began before 1970:** P50 is 5.9 years over five systems. Only two began later, too few for an interval.
- **US stock in 1940:** the source gives 940,829 in a table and 896,000 in its text. The second gives T = 6.6 years, not 7.3.
- **Not possible:** buildings in or out, and hours run, because no equipment masses were found.

Within-study error is unknown, so these are simple prediction intervals across systems, not a fitted random-effects meta-analysis.

## Search and selection

| Step | Count |
| --- | --- |
| Crossref records seen, 11 searches | 154 |
| Web results seen, 13 searches | 154 |
| arXiv records seen, 4 searches | 20 |
| Rows in the dataset | 33 |
| of which M / D / S / A | 1 / 24 / 2 / 6 |

The first three counts are before removing duplicates. No log of exclusions by reason was kept, so a PRISMA flow diagram cannot be drawn from this pass. The exact search strings and hit counts are in the search log. Crossref matches loosely, so its totals are not counts of relevant records.

## Limits

- **Databases:** Scopus, Web of Science, Compendex and ecoinvent were not searched. OpenAlex refused the requests. National capital statistics (EU KLEMS, BEA) were not used.
- **Depth:** many growth figures come from search extracts, as marked. The machine tool, machinery and Louwen papers were read through automatic summaries; Gutowski was read in full. Check exact numbers in the papers before reuse.
- **No second reviewer:** the 20% double extraction was not done.
- **Survivorship:** one search for stalled expansions gave nothing usable. The slowdown evidence comes only from the energy series.
- **Selection:** the sector rows are fastest periods, so they lean towards short doubling times.
- **Language:** searches were in English only.
- **Protocol:** written before extraction, but not registered. It named OpenAlex, which could not be used.

## What would settle it

1. **Pₑ by mass:** the equipment list with weights, and the yearly tonnage shipped, for one machine tool builder, one foundry and one steel works. Balance sheets, insurance inventories and plant sale catalogues are likely places.
2. **Closure by mass:** a parts audit of one machine tool or small plant, sorted by what it could make itself.
3. **Copying errors:** accuracy measured over at least three generations of machine tools made on machine tools.
4. **Time delay:** months from equipment order to full output, by plant type.

The first measurement matters most. It replaces the weakest number in the model.
