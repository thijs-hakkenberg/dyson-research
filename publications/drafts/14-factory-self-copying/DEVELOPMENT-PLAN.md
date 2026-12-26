# Paper 14: how fast can a factory copy itself?

Plan of 26 December 2026. Nothing of the paper is written. This lists what we have, what we must dive into, and what could sink it.

**Working title:** *How fast can industry copy itself? An upper bound from input-output tables, and what is missing for a factory in space.*

## Why it matters

Every plan for a Dyson swarm, ours too, rests on machines that make machines. Papers in the field assume doubling times from weeks to a few years, mostly without a measurement. If the time is 2 years, 0.01% of the Sun takes about a century.
At 17 years it takes nearly five. No other number in our plan moves the end date this much.

## The claim we could defend

1. **No one has measured it.** A review (rq-2-38) found no plant with its own weight and its yearly output of equipment side by side.
2. **There is a yardstick without weights.** An industry that makes nothing but its own machines has a largest growth rate that can be read from national tables. For the US it is a doubling in 1.4 years with people for free, 2.0 (1.7-2.5) with assumed robots, 2.6 with buildings (A-053).
3. **Looking at one factory misleads.** Leaving out its suppliers gives 0.9 years.
4. **Space makes it slower, by a factor nobody knows.** At 2.8 times the machines per product the doubling takes 5 years. The paper shows which parts of that factor matter and how to measure them.

Claim 2 is the possible new part. Von Neumann, Leontief and later authors computed such rates for people-run economies. **Whether anyone did it with robots for labour, or for self-copying factories, must be searched before we claim it.**

## What we have

| Piece | Where | State |
|---|---|---|
| Review of doubling times | `research/rq-2-38-doubling-time/` | made by one AI reviewer; main figures checked by us, five sources not |
| Growth rate from US tables | `publications/data/own-growth/` | first version, one country, 71 industries |
| Growth of a fleet with wear, delay, spares, imports | `publications/data/factory-fleet/` | machinery per kg a year is assumed |
| What a doubling time means for the swarm | `publications/data/one-percent/` | done for 1.1 to 16.6 years |
| Factory design | bom-2-3, 2,400 t, 90-98% made in space | from language models; no list of machines with weights |

## Areas to dive into

### 1. Design: a factory one can count
- **A list of machines with weights**, from rock to finished machine: digging, refining, casting, rolling, machining, wire and motors, bearings, electronics, assembly, power, cooling. Each line with a real machine, its weight, power and output from a data sheet. This is the largest gap.
- **What it cannot make itself** ("vitamins"): chips, bearings, lubricants, seals, cutting edges, sensors. By weight and by kind; a factory can be 98% closed by weight and still stop for want of a seal.
- **Fewer kinds of parts.** How many machines and materials can be dropped if the design is made for copying, not for price?
- **Processes without air, water and gravity**: casting, chips, dust, cooling by radiators only. Ties to Paper 04 (metals) and Paper 10 (film).

### 2. Simulation
- **The tables, done properly.** The detailed US table (402 industries), other countries (Germany, Japan, China, Korea), other years; an own mix of machines per kind of growth instead of one average; labour split by task; hours machines really run.
- **Copy the factory line by line.** A model of the machine list from area 1: which machine is the bottleneck, how the time changes with size, with whole copies against growth in parts.
- **Closure.** Growth against the share made on site, with a fixed stream of imports: when do imports stop the growth?
- **Errors that are copied.** What loss of accuracy per generation is allowed; how often reference gauges must come from outside. `factory_fleet_model.quality()` is a start.
- **The space factor.** Each process with its own penalty instead of one factor for all. Then the two methods, tables and machine list, must agree or explain why not.

### 3. Evidence
- **Weights and yearly tonnage of real plants**: a machine tool builder, a foundry, a small steel works. Searches gave nothing. It needs letters, a visit, insurance or sale lists.
- **Robots per job.** The number that decides our answer (dollars or kg of robot per yearly wage). Unmanned factories, robot prices, share of tasks robots really do.
- **History as a test of the method.** Use the 1939 and 1947 US tables to predict how fast the machine tool industry could grow, and compare with what it did in 1940-45. **This is the only real test we can do at a desk; do it early.**
- **A review to a journal's standard**: a written protocol, two readers, all sources opened. At least one reader is a person.

### 4. Experiment: weigh a shop
- A small shop that makes parts of its own machines, everything weighed in and out for a year: machine mass, hours, energy, bought parts, scrap, repairs, human hours by task.
- First stage without a shop: one lathe, one mill, one printer, and the parts of one of them made on the others. It gives the share made on site and the hours.
- It gives kg of machinery per kg a year for one place. It proves nothing about space, and one shop is an example, not a law.
- Partners to look for: a technical university workshop, an open hardware group, a machine tool builder.

### 5. What it means
- One figure: doubling time against years to 100,000 collectors, 0.01% and 1% of the Sun.
- What it says about others' plans (Armstrong and Sandberg, Shubov, the 1980 NASA study) on equal terms.

## What could sink it

| Risk | Sign | What then |
|---|---|---|
| Someone did claim 2 already | found in the literature search | the paper becomes the space case and the test on history |
| The method fails on 1940-45 | industry grew faster on its own means than the tables allow | the bound is wrong; publish that or stop |
| Prices hide too much | the answer moves more than a factor 2 between countries or levels of detail | give a range only, lean on the machine list |
| Robots per job cannot be sourced | still an assumption at the end | show the time as a curve over it, no single number |
| The tables bound money, not kilograms | reviewers reject the step to a factory | keep to growth rates, which have no unit |

## Order of work

1. Literature search for claim 2 (economics: von Neumann growth, dynamic Leontief, turnpike; engineering: self-replicating factories). **Decides whether there is a paper.**
2. Test on the 1939 and 1947 tables. **Decides whether the method holds.**
3. Detailed and foreign tables; robots per job.
4. Machine list with weights, then the line-by-line model.
5. Letters to plants, and the first stage of the weighing, at the same time as 3 and 4 because answers take long.
6. Write; review by models with `run-peer-review.js`; then an input-output economist and a production engineer. **No draft goes out before a person from each field has read it.**

Steps 1 to 3 can be done here. Step 4 needs a panel or a production engineer to check the list. Step 5 needs people.

**Where it could go:** a journal of industrial ecology or economic systems for claims 1 to 3; a space journal such as Acta Astronautica for the whole. To choose after step 1.

**Authorship.** The text must say what language models did. The lesson of Paper 03 holds: archive the raw data with the first draft.
