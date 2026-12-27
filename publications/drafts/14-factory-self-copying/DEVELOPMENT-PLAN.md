# Paper 14: how fast can a factory copy itself?

> **27 December 2026:** the state of each claim is now in `OUTLINE.md`. Claim 1 below may not be new: NBER 1957 has a chapter on the same question, not yet read.

Plan of 26 December 2026. Nothing of the paper is written. This lists what we have, what we must dive into, and what could sink it.

**Working title:** *How fast can a factory copy itself? What history, one real plant and a list of machines say.*

## Why it matters

Every plan for a Dyson swarm, ours too, rests on machines that make machines. Papers in the field assume doubling times from weeks to a few years, mostly without a measurement. If the time is 2 years, 0.01% of the Sun takes about a century.
At 17 years it takes nearly five. No other number in our plan moves the end date this much.

## The claim we could defend (rewritten after the first two checks, 26 December)

**The first check took away what we thought was new.** The growth rate of a robot economy from US tables was published in May 2026, in more detail than ours (`research/rq-2-38-prior-work/`). We cite it and do not claim it. What is left, in order of strength:

1. **The method is tested on history, and it is no ceiling.** In fast growth US factories needed about half as many extra machines as the tables say; with idle machines taken out 0.65 to 0.93 times as many (A-054). We found no such test elsewhere. It does not reach the speeds that matter: the war saw machines grow 14% a year, a two-year doubling is 35%.
2. **A real plant can be counted.** At Mazak's Minokamo plant in 1986 each machine tool made about 50 machine tools a year (A-056). Machining is quick; material is slow.
3. **In space the ore decides.** A list of steps from rock to machine gives 0.64 kg per kg a year at a lunar pole, 0.71 on the mare with a reactor for its night, 1.06 on a stony asteroid with much metal and 0.57 on one with little (A-056, A-061, which corrects A-058). The lunar plant in the literature makes an alloy rich in silicon; we work out four fifths from its oxygen, the authors give no share.
4. **Real robot systems cost about six times what the earlier work assumes**: 0.85 dollars per dollar of yearly pay (0.57-1.28) for jobs robots do now (A-055).

**Is there a paper? Yes, but a smaller and different one:** not "we computed how fast", but "what history, one real plant and a list of machines say about how fast". Claim 2 rests on one visit and claim 3 on one published plant design and our own estimate for asteroids; both need more before it can be written.

## What we have

| Piece | Where | State |
|---|---|---|
| Review of doubling times | `research/rq-2-38-doubling-time/` | made by one AI reviewer; main figures checked by us, five sources not |
| Growth rate from US tables | `publications/data/own-growth/` | first version; the earlier work is better, use it as the check |
| Test on history | `publications/data/growth-history/` | done for 1939-44 and 1973-2023; state plants of the war from a second-hand figure |
| Robots per job | `publications/data/robots-per-job/` | for jobs robots do now |
| List of steps with weights | `publications/data/factory-machine-list/` | first version, one line from a real plant |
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

1. ~~Literature search~~ done: not new, see above. A person repeats it in economics journals before anything is sent.
2. ~~Test on history~~ done for the war and for 1973-2023. Still to do: open Field 2023 and Gordon 1969 for the plants of the state.
3. ~~Weight of a refinery~~ done from the full text (A-061). It confirms much silicon and almost no gain from size. **Ask the authors for the make-up of their alloy** before the silicon point is published.
4. **More plants.** Geneva Steel's mill has a weight (A-059). Steel plants sold and moved are the best source of weights; machine tool plants need letters.
5. The list with real machines line by line, checked by a production engineer.
6. The first stage of the weighing experiment, alongside.
7. Write; review by models with `run-peer-review.js`; then an input-output economist and a production engineer. **No draft goes out before a person from each field has read it.**

From here most steps need people: a question to the authors, letters to plants, a production engineer.

**Where it could go:** a journal of industrial ecology or economic systems for claims 1 to 3; a space journal such as Acta Astronautica for the whole. To choose after step 1.

**Authorship.** The text must say what language models did. The lesson of Paper 03 holds: archive the raw data with the first draft.
