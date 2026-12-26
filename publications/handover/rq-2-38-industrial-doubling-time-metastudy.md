---
questionId: "rq-2-38"
title: "How fast can an industrial system make its own weight in new equipment?"
type: "systematic review and meta-analysis"
status: "ready to hand over: no systematic search run yet"
generatedDate: "2026-12-26"
action: "A-050"
relatedQuestions: ["rq-2-34", "rq-0-43", "rq-0-45", "rq-1-49", "rq-3a-2"]
---

# Research question for a meta-study: the doubling time of self-expanding industry

This file stands on its own. You need no knowledge of our project or of space engineering.

## The question

> **Across documented industrial systems, how many kilograms of new production equipment does one kilogram of installed
> equipment yield per year, how much of that equipment can the system make from local material, and what doubling time follows?**

In short: how fast has industry really been able to copy itself, and how far from that are the published plans for self-copying factories?

## Why we ask

Project Dyson is an open, unfunded project that studies how solar collectors around the Sun could be built. Our plan ends at
about 100,000 collectors. Catching 1% of the Sun's light takes about 4×10¹⁶, which is **about 38 further doublings**. The pace of doubling
then decides nearly everything:

| Doubling time | 38 doublings take |
|---|---|
| 1 year | 38 years |
| 2 years | 76 years |
| 5 years | 190 years |
| 10 years | 380 years |

Our plan assumes 1 to 2 years. That figure comes from AI-written design proposals, not from evidence. The published
studies we have seen also assume their pace or derive it from a design. None that we have read measured one.

## Definitions

| Symbol | Meaning | Unit |
|---|---|---|
| **P** | mass of finished product per mass of installed equipment per year | kg/kg/yr |
| **Pₑ** | the same, counting only products that are themselves production equipment | kg/kg/yr |
| **r** | share of output put back into growth | 0–1 |
| **C** | closure: share of the new equipment's mass made inside the system from local material | 0–1 |
| **d** | share of equipment worn out or scrapped per year | 1/yr |
| **T** | doubling time | yr |

With all growth from the system's own output: **T = ln 2 / (r · Pₑ − d)**. If the inputs missing from closure do not arrive in time, growth is slower.
Example: r = 0.3, d = 0.05 and T = 2 years needs Pₑ ≈ 1.3, so equipment must make 1.3 times its own weight in equipment every year.

**Count as equipment** the machines, power supply, structures and handling gear needed to make the product. Record buildings and
civil works separately: including them can change P a great deal.

## Sub-questions

1. **Productivity.** What are P and Pₑ for machine tools, foundries, steel and aluminium works, electronics and semiconductor plants,
   solar module and cell lines, cement, and additive manufacturing?
2. **Growth achieved.** What is the shortest doubling time that any real industry kept up for at least three doublings, by installed mass or capacity?
   Examples: solar module manufacturing, wartime production, early steel and electricity, electronics, national industrialisation.
   How much of that growth was paid for or supplied from outside?
3. **Closure.** What share of its own mass has any machine or plant really made, by mass and by number of part types? What is missing, and why?
4. **Loss over generations.** Where copies made copies, or machine tools made machine tools, how did accuracy, yield or
   failure rate change per generation?
5. **Claims against evidence.** How do the doubling times and closures assumed in studies of self-replicating factories compare with 1 to 4?
6. **Energy.** What limit does energy payback put on growth, for solar power in particular? Report it separately: is it tighter or looser than the mass limit?

## What to include

| | Include | Exclude |
|---|---|---|
| Systems | industrial production on Earth; self-replication experiments; design studies of self-copying factories, kept as a **separate group** | biological and molecular replicators, software, purely mathematical models |
| Evidence | measured or audited data, plant and equipment inventories, life-cycle inventories, national capital statistics, design studies with a mass budget | statements without a mass, a rate or a period |
| Period | any | – |
| Publication | journals, theses, agency and company reports, statistics, patents if they give mass and rate | press articles, except to trace a source |
| Language | any you can read; list the ones you left out | – |

## Where to look

Scopus, Web of Science, NASA NTRS, Engineering Village (Compendex), arXiv, life-cycle databases (ecoinvent, where licensed), national capital-stock
statistics (EU KLEMS, US BEA), and the citations to and from the starting sources below.

Search blocks, to be combined and adapted per database:

- growth: `"doubling time" OR "growth rate" OR "capacity expansion" OR "ramp-up"`
- equipment: `"machine tool*" OR "capital goods" OR "production equipment" OR "capital stock" OR "manufacturing line"`
- mass: `"equipment mass" OR "machine weight" OR "mass throughput" OR "specific productivity" OR "material intensity"`
- replication: `"self-replicat*" OR "self-reproducing" OR "bootstrapping" OR "closure ratio" OR "material closure" OR "mass closure"`
- energy: `"energy payback" OR "net energy" OR "energy cannibalism"`

We expect few papers to report P directly. It will often have to be worked out from an equipment list and a yearly output. If so, show the sum.

## What to record per source

| Field | Note |
|---|---|
| Citation, link, full text read (yes/no) | mark abstract-only sources |
| System, place, period | |
| Evidence class | **M** measured · **D** derived by you from measured data · **S** design study · **A** assumed by the authors |
| Equipment mass, and what is counted in it | with or without buildings, power supply, mining |
| Output per year, and what it is | tonnes and units |
| Hours run per year | |
| P, Pₑ, r, C, d, T with ranges | leave blank if absent; never fill in by guess |
| Inputs from outside | parts, energy, money, labour |
| Generations observed | |
| Conflict of interest | maker, promoter, project proposer |

## How to combine the results

1. **Never pool evidence classes.** Report M and D together at most; S and A always apart.
2. Work with the logarithm of P and T. Use a random-effects model per industry group, and report the **prediction interval**, since we need the range for a new system and not the mean of old ones.
3. If the systems are too unlike to pool, say so and give a table with ranges. That is a full answer.
4. Test at least: buildings in or out, per hour run or per calendar year, before or after 1970, and leaving out each source in turn.
5. Two people, or two independent passes, for selection and data extraction on at least 20% of the sources; report the agreement.
6. Look for survivorship bias: industries that grew fast are the ones written about. Search for expansions that stalled.
7. Follow PRISMA 2020 for the flow diagram and checklist, and fix the protocol before extraction starts.

## Which answers would change our plan

| Finding | Consequence |
|---|---|
| Lower end of the prediction interval for T, from M and D, is above 5 years | 1% of the Sun is a matter of centuries; the plan must say so |
| T of 1 to 2 years kept up for at least three doublings without outside supply | our assumption stands |
| No system above about 90% closure by mass | parts from Earth become the limit; growth to 1% cannot be planned |
| Quality falls measurably per generation | inspection and correction become a design item of their own |
| Nothing can be concluded | tell us which measurement would settle it |

An answer that goes against the project is as welcome as one in its favour.

## Starting sources

Opened by us on 26 December 2026. Read in part, for the passages given here; check them before use.

| Source | What it says | Class |
|---|---|---|
| Freitas & Gilbreath (eds.), *Advanced Automation for Space Missions*, NASA summer study 1980. [NTRS 19830007081](https://ntrs.nasa.gov/citations/19830007081) | 100 t lunar seed factory meant to copy itself in 1 year; says that showing this in detail would take tens of thousands of hours. Quotes 90–96% closure as attainable, with 4–10% "vitamin parts" | S, A |
| Metzger et al., *Affordable, rapid bootstrapping of space industry*. [arXiv 1612.03238](https://arxiv.org/abs/1612.03238) | generations 2 years apart; 12–41 t landed grows to 156–40,000 t; notes its rate of 0.5 kg per hour per printer is a high estimate | S, A |
| Armstrong & Sandberg, *Eternity in six hours* (2013). [Preprint](https://www.fhi.ox.ac.uk/wp-content/uploads/intergalactic-spreading.pdf) (the site was unreachable; we read an archived copy) | Mercury taken apart in 31 years, assuming 5 years from raw material to a working collector in orbit | A |
| Shubov, *Guided self-replicating factory*. [arXiv 2110.15198](https://arxiv.org/abs/2110.15198) | about 50 doublings to a Dyson sphere; says a fully robotic version is beyond present technology | A |

Found but **not read in full**, so not yet evidence:

- Ellery, *Are self-replicating machines feasible?*, J. Spacecraft and Rockets 53(2), 2016. [doi 10.2514/1.A33409](https://doi.org/10.2514/1.A33409). Material closure from lunar soil.
- Louwen, van Sark, Faaij & Schropp, *Re-assessment of net energy production and greenhouse gas emissions avoidance after 40 years of photovoltaics development*, Nature Communications, 2016. [PMC5150644](https://pmc.ncbi.nlm.nih.gov/articles/PMC5150644). Energy payback and industry growth.
- Gutowski, Gershwin & Buonassisi, *Energy payback for energy systems ensembles during growth*, IEEE ISSST 2010. [doi 10.1109/issst.2010.5507729](https://doi.org/10.1109/issst.2010.5507729). The energy limit on growth. Known to us only from a search result and its catalogue entry.

## What we would like back

1. The dataset as CSV, one row per system and period, with the fields above.
2. A report of at most 15 pages: answer first, then the PRISMA flow, results per evidence class, limits.
3. One table we can put straight into a model: **P, Pₑ, C, d and T as P10 / P50 / P90, per evidence class**, with the number of sources behind each.
4. The search strings with dates and hit counts, so that others can repeat it.

If time is short, do sub-questions 1 and 2 first. They decide most.

## Not part of this question

How to lift material off Mercury, waste heat, orbits, and effects on Earth's sunlight. We model those ourselves in the same study (A-050).

## Added on 26 December: our own first figures, to test against

Our factory study (A-015, screening model) uses these. Please do not let them steer the search; they are here so that you can say how far off we are.

| | Per kg of equipment per year | Standing |
|---|---|---|
| Machinery made | 0.66 kg (0.34-1.25) | **assumed**: the number we most need |
| Solar film made on ground lines | 1,050-1,180 m2 per tonne of machine (a 5 GW silicon site) | from an equipment list, IEA PVPS 2026 |
| Doubling time that follows | 30 months (13-134) | derived |
