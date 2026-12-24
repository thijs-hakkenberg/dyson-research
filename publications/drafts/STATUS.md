# Status of the papers

**None of these papers is ready to cite or submit.** They are drafts. Reviews in the `reviews/` folders were written by AI models, not by outside experts. An outside audit on 23 December 2026 raised the points below.

| Paper | Open point | Checked by us? | Action |
|---|---|---|---|
| 01 ISRU economic crossover | The 85% reproduces but falls on equal terms: 54% with equal delivery dates, 26% at the truss price, 3.5% with both (24 December 2026). See below | Yes | A-029 |
| 02 Swarm coordination scaling | NS-3 section rewritten in version DR from real runs (24 December 2026). The design point holds; three other figures did not. See below | Yes | A-030, A-034 |
| 03 Multi-model AI consensus | Printed vote counts differ from the archive (audit: 162 votes with 13 rejections, against 207 with none) | Not yet | A-031 |
| 04 Microgravity metallurgy | Two sources could not be found, four have wrong details (audit) | Not yet | A-032 |
| 05 ISRU water extraction | Paper and code disagree. The 90.4% becomes 27-72% as printed and 5% if the tug trips must fit in the programme (24 December 2026). See below | Yes | A-033 |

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

Open (A-029): a new version has to choose one product and one set of dates. The hybrid strategy and the revenue limit of $0.94M were not rerun. Details: [`data/paper01-recheck/SUMMARY.md`](../data/paper01-recheck/SUMMARY.md).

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

Open (A-034):

- `scripts/packet_level_tdma.py` advances a member's channel an extra step only after a loss. That favours recovery and gives 37% misses at 30 kbps where 67-68% is right. Figures made with it need a rerun.
- `scripts/tdma_alternative_designs.py` gives other values for the tracking and multi-packet slots than the paper's table does.
- Section \S B of the supplement and the claim map have not been checked against DR.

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

Open (A-033): one set of equations and inputs in paper and code, trips that fit, ore grade in the cost, the fleet paid once. Details: [`data/paper05-recheck/SUMMARY.md`](../data/paper05-recheck/SUMMARY.md).
