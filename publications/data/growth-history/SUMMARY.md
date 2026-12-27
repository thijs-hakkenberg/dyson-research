# Is the growth rate from input-output tables new, and does history agree? (A-054; rq-2-38)

> **27 December 2026 (A-085):** "seems to be new" is open again. *Problems of Capital Formation* (NBER 1957, p. 287-310) has a chapter on whether these coefficients are stable. We could not open it.

**Answer.** The calculation behind our two-year yardstick **is not new**, so a paper cannot claim it. The test on history seems to be new, and it gives no clean yes: in fast growth, factories needed **fewer** extra machines than the tables say, so the tables are no ceiling.
Nothing in history shows that the yardstick is too fast; nothing shows machines growing at that pace either.

Screening study, one author, no outside reader.

**By the rule set beforehand the method does not pass as a bound.** When output grew more than 5% a year, machines grew 0.49 times as fast over ten years (0.29-0.95) and 0.41 over five. The rule said: below 0.7 over ten years, the table gives no bound.
Much of that is idle machines going back to work: many windows start in a recession. We added a correction for it after seeing the first result, so it counts as less.

| Peace, 1973-2023, 18 industries, without computers | Windows | Burden, P10 / P50 / P90 |
|---|---|---|
| 5 years, output over 5% a year | 46 | -0.10 / 0.41 / 0.84 |
| the same, corrected for use of capacity | 17 | 0.47 / 0.84 / 1.50 |
| 10 years, over 5% a year | 11 | 0.29 / 0.49 / 0.95 |
| 10 years, over 3% a year | 82 | 0.02 / 0.53 / 1.09 |
| the same, corrected | 77 | 0.16 / 0.65 / 1.44 |

(Burden: growth of machines over growth of output. 1 means the table holds. Windows overlap, so they are far fewer than they look.)

| War, all US manufacturing, with the plants of the state | Output | Machines | Burden |
|---|---|---|---|
| 1939-1944 | x 2.37 | x 1.78 | 0.67 |
| 1940-1944 | x 2.01 | x 1.72 | 0.78 |
| 1941-1944, after the idle machines were back at work | x 1.57 | x 1.52 | 0.93 |

**How to read it**
- With machines already busy, output and machines grow at nearly the same pace (0.84 to 0.93). Over longer times, better machines and methods lower the burden to about 0.6.
- So the two years may be somewhat **slow** for Earth, not fast, if better methods go on. It stays a best case for space for the reasons in `../own-growth/`.
- **The test does not reach the speed that matters.** The fastest five years of any industry since 1973 had machines growing 9% a year, the war 14%. A doubling in two years is 35%. No table or history covers that.

**The earlier work.** See `research/rq-2-38-prior-work/README.md`. djbinder (4 May 2026) finds a doubling in 1.1 years with people for free, 1.2 with robots, and 2.1 if robots and computers cost ten times as much. That last case has about 1.5 dollars of robot and computer per dollar of pay; ours gives 2.1 years there.
The two calculations share the national tables and differ in detail, so this checks our sums, not the idea. The author names no test on wartime growth.

## Design (26 December 2026, written after the literature search and before the first run)

**Found first: the calculation is not new.** djbinder, "The AI Industrial Explosion, Part 1" (LessWrong, 4 May 2026) did it for 398 US sectors with robots, delays and mines. So the paper cannot claim it. What was not found is a test on history. That is this study.

**Decision it informs.** Whether we may lean on the two-year yardstick, and whether there is a paper.

**What is tested.** The method assumes that a bit more output needs as many machines as the average output does. If that is wrong in fast growth, the bound is wrong.
Burden = growth of the machine stock / growth of output (logarithms) over a window. 1: the method holds. Below 1: output grows faster than machines, the bound is too slow for a while. Above 1: too fast.

**Data.** (1) US manufacturing 1939-1944: Federal Reserve output index; BEA real equipment stock; plants paid for by the state added (Field 2023, from Gordon). (2) About 18 manufacturing industries 1972-2023, output index and real equipment stock, windows of 5 and 10 years.
(3) The yardstick itself with the yearly tables 1947-2023.

**What counts as what.** Industries that grow fast (over 5% a year):
- median burden 0.7 to 1.4: the method holds within what we need; the paper goes on as a test on history and the case of space.
- above 1.4: the two years are too fast, divide by the burden.
- below 0.7 over ten years: old machines carry growth and the table gives no bound.
The war is reported apart; one case proves nothing.

**Hand calculation.** War: output times 2.13, machines with the state's times 1.68 (Field): burden 0.52/0.76 = 0.69. Peace: about 0.8, since more shifts are run in a boom.

**Weak points.** Quality of computers in the price index makes real output explode; report without computers. Private stock only after the war. An industry that shrinks tells nothing.

**Not done.** The yearly tables of 1947-1996 were downloaded and not used: the earlier work already ran historical tables and reports faster growth in them. A table for 1939 was not found.

## Checks

Twenty industries' output from the Federal Reserve against stocks from BEA, two separate agencies. Net and gross stock give the same picture (gross: 0.46 for ten years over 5%). Computers left out because their price index makes output explode; with them 0.33.
War output agrees with Field's index within 12%, machines within 8%. **The share of state plants (8, 27, 41 and 50% for 1941-44) comes from Field 2023 as quoted in a search result; the article could not be opened.** Without them the burden is 0.2.

## Files

`publications/scripts/growth_history_tables.py`, `growth_history_model.py`, `run_sixth_batch.py`, `tests/test_sixth_batch.py`; `extract.json.gz` and `results.json`. Public data: BEA fixed assets, Federal Reserve G.17 through FRED, downloaded 26 December 2026.
