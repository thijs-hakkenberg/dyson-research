# Status of the papers

**None of these papers is ready to cite or submit.** They are drafts. Reviews in the `reviews/` folders were written by AI models, not by outside experts. An outside audit on 23 December 2026 raised the points below.

| Paper | Open point | Checked by us? | Action |
|---|---|---|---|
| 01 ISRU economic crossover | With the same delivery schedule on both routes, the audit gets 54% instead of 85% of runs with a crossover, and 26% under a further change | Not yet | A-029 |
| 02 Swarm coordination scaling | NS-3 section rewritten in version DR from real runs (24 December 2026). The design point holds; three other figures did not. See below | Yes | A-030, A-034 |
| 03 Multi-model AI consensus | Printed vote counts differ from the archive (audit: 162 votes with 13 rejections, against 207 with none) | Not yet | A-031 |
| 04 Microgravity metallurgy | Two sources could not be found, four have wrong details (audit) | Not yet | A-032 |
| 05 ISRU water extraction | With the printed inputs the audit gets 62% and 28% instead of 90.4% | Not yet | A-033 |

The actions are in [`reconciliation/REGISTER.yaml`](../../reconciliation/REGISTER.yaml).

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
