# Status of the papers

**None of these papers is ready to cite or submit.** They are drafts. Reviews in the `reviews/` folders were written by AI models, not by outside experts. An outside audit on 23 December 2026 raised the points below.

| Paper | Open point | Checked by us? | Action |
|---|---|---|---|
| 01 ISRU economic crossover | **Version AQ (28 December 2026)**: a new, short paper on equal terms. The plant wins in 3.5% of runs, not 85%. No outside reader yet | Yes | A-029, A-043 |
| 02 Swarm coordination scaling | Version DS (24 December 2026): channel and slot models repaired. 35 kbps with one retry round holds, but only up to 10 ms acquisition time, not 19. Several supplement parts not checked. See below | Partly | A-030, A-034, A-093 |
| 03 Multi-model AI consensus | **Version O (28 December 2026)**: rewritten around the recount. 207 votes and no rejection; 70% of rounds tied; most conclusions rest on one model. It no longer claims that the method works. No outside reader yet | Yes | A-031, A-043 |
| 04 Microgravity metallurgy | **Version C (28 December 2026)**: four references that could not be found are out, eight statements corrected, threshold tied to droplet size, "lowest mass" withdrawn. Masses, power and cost are still estimates by hand. No outside reader yet | Yes | A-032, A-043 |
| 05 ISRU water extraction | **Version C (28 December 2026) replaces the model and withdraws the 90.4%.** Earth is cheapest up to about 3,000 t a year; no choice between asteroid and Moon. No outside reader yet. See below | Yes | A-033, A-043 |

The actions are in [`reconciliation/REGISTER.yaml`](../../reconciliation/REGISTER.yaml).

## Paper 01: equal dates and one price

Checked on 24 December 2026 against version AP. The code gives the printed numbers, and the equations and inputs in the paper match it apart from small points. The comparison itself is not on equal terms: Earth pays about five years earlier than the local plant, which discounting counts against it, and the "truss segment" is priced as a $50-100M spacecraft module although the paper gives $15-30M for trusses.

| Claim in AP | Result on equal terms | |
|---|---|---|
| Crossover in 85.1% of draws | 53.8% with equal dates; 25.6% at the truss price; 3.5% with both | falls |
| 80.6% of draws favour local production at 20,000 units | 50.3%; 2.9% with both changes | falls |
| Median crossover 4,311 units (P10-P90 1,308-14,860) | 5,620 (1,880-17,182); 11,576 (5,374-23,833) with both | weakens |
| Three factors prevent crossover | Equal dates or the truss price also do | wrong |
| Plant capital and Earth learning rate dominate | Same ranking | holds |
| Learnable launch cost falls less than 0.3% by 4,400 units | 31% | wrong |

The plant capital and both prices are assumptions. A much larger plant can still win if its capital grows slower than its output (44% at 100 times the output, truss price).

Version AQ (28 December 2026) does this. It withdraws the hybrid strategy and the revenue limit, which were not rerun. `REVISION-PLAN-AQ.md` is an older plan for the same letter and is overtaken. Details: [`data/paper01-recheck/SUMMARY.md`](../data/paper01-recheck/SUMMARY.md).

## Paper 02: the NS-3 comparison

Up to version DQ, the section "Independent Validation via NS-3" had no simulator output behind it. The figure came from a formula plus an assumed spread, and the archived scenario (`ns3-validation/tdma-swarm-cluster.cc`) did not compile. The owner confirmed on 24 December 2026 that no output exists on another machine either.

We then ran it properly. The old scenario, made to compile, only adds up slot times from the same formula, so it cannot validate that formula. A new one, `ns3-validation/packet-level/`, sends real frames over ns-3 links. Version DR reports its 266 runs.

| Claim in DQ | Packet-level result | |
|---|---|---|
| 24 kbps infeasible, 35 kbps feasible | 100% and 0% of cycles miss (5,000 cycles, one retry round) | holds |
| Slot efficiency 3-8% below the formula | 0.1-1.4% below | withdrawn |
| 30 kbps with one retry misses about 12% of cycles | 68% | wrong |
| 30 kbps is the lowest usable rate | 33 kbps, for less than 1% misses with one retry | wrong with retries |
| not stated | A second retry round at 35 kbps misses 8.9% | new |

The runs check arithmetic and timing. Acquisition time, guard time and link losses are still assumptions.

### Version DS (A-034)

The Python models stepped a member's channel an extra time only after a loss. Repaired, they agree with ns-3 on 50 settings. Checking the rest of the paper against them turned up more:

- **35 kbps with one retry round holds** (0 of 5,000 cycles missed), if guard plus acquisition time stays below 14.9 ms per slot. We assume 9.7 ms. DR said that 19 ms acquisition was fine; ns-3 misses 90% of cycles there. The abstract says so.
- The "minimum of 29.9 kbps" came from a formula that returns its input. It is 27.7 kbps without retries and 32.7 with one round.
- Withdrawn: coordinator buffer factor, the link between our loss parameters and Lutz et al., 2.8% consensus overhead.
- Slot-structure table, recovery figure, fleet reuse table, supplement B and the claim map are redone.

All changes: [`CHANGELOG.md`](02-swarm-coordination-scaling/CHANGELOG.md). Sources per number: [`claims.md`](02-swarm-coordination-scaling/claims.md).

Still open before this paper is ready:

- An independent reviewer has not reproduced `claims.md`.
- Supplement parts E to H and the age-of-information results were not rerun; references were not opened.
- The consensus equation needs review, and there is no model of the coordinator buffer.
- Acquisition time, turnaround and link losses are assumed, and they decide the result.

## Paper 05: the printed model and the code

Checked on 24 December 2026 against version B. The archived code gives 90.4%, but it runs other equations and inputs than the paper prints.

| Claim in B | Result | |
|---|---|---|
| Asteroid water cheaper in 90.4% of draws | 62% with the printed delay equation, 27% with the printed vehicle table too, 72% with all printed equations (payload misprint corrected) | falls |
| Median 31% below the Moon | Cost ratio 0.87 (P10-P90 0.66-1.19) as printed; 1.71 (1.12-2.68) if tug trips must fit in 30 years | falls |
| Delay narrows the gap but does not close it | The code charges about 1%, the printed equation 30% | falls |
| Water share of the rock is a main driver | It is not used in the cost | wrong |
| Payload equation | Prints the propellant share; the code is right | misprint |
| Phobos above $15,000/kg | $16,723 | holds |

The printed 10 round trips of a tug would take 107 years. Thrust, trip count and extraction rate decide the outcome, and all three are assumptions, so the paper supports no choice of source.

### Version C (A-043)

A new paper around the model of A-042 (`water_supply_model.py`): Earth takes part, trips wait for windows, the fleet is paid once, the water share sets the rock to treat. Its tables are written from the code by `build_paper05_tables.py`, and a test fails if they differ. Water from Earth is cheapest in all draws at 20 t a year, 97% at 500 and 68% at 10,000. About half of the inputs are assumptions.

Open: an outside reader. Details of the check of version B: [`data/paper05-recheck/SUMMARY.md`](../data/paper05-recheck/SUMMARY.md).
