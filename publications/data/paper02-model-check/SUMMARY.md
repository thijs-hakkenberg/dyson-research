# Paper 02: do the Python models, the slot table and ns-3 agree? (A-034)

24 December 2026. Screening model. Roles: simulation engineer, then paper writer.

## Short answer

**35 kbps with one retry round per cluster of 100 units still holds, but with much less room than the paper said.** After the repair, the Python model misses the deadline in the same share of cycles as ns-3. At 35 kbps neither misses one in 5,000 cycles. This is true only while guard time plus acquisition time stays below 14.9 ms per slot. We assume 9.7 ms. The paper called 19 ms acquisition time acceptable; ns-3 misses 90% of cycles there.

| Question | Version DR | Now |
|---|---|---|
| Missed cycles at 30 kbps, one retry round (Python) | 37% in the code, 68% from ns-3 in the text | 69% (ns-3 68%) |
| Lowest rate, no retries | 29.9 kbps | 27.7 kbps |
| Lowest rate, one retry round, at most 1% missed | 33 kbps (ns-3) | 32.7 kbps (ns-3: 3.2% at 32, 0.24% at 33) |
| Longest acquisition time at 35 kbps, one retry round | 19 ms | 10 ms |
| The same at 40 kbps | not given | 19 ms |
| Tracking slots, efficiency at 30 / 35 kbps | 0.773 / 0.761 | 0.787 / 0.780 |
| Three reports per slot | 0.803 / 0.793 | 0.798 / 0.792 |

## Design (written before the runs)

- Decision: which link rate the coordination channel is sized for. It changes if 35 kbps with one retry round misses more than 1% of cycles.
- Hand calculation: a first send is lost with chance 0.0909 x 0.90 + 0.9091 x 0.01 = 0.0909, so 9.0 of 99 members per cycle. At 30 kbps 680-717 ms are free, room for 7 slots of 91.7 ms. The chance of more than 7 losses is 69%. At 35 kbps 23 slots are free.
- Old code: 6.8 losses per cycle where 9.0 is right, because only members that lost a packet got an extra channel step.

## Which slot value is right

For `T_acq = 0` as the paper's own caption says: 0.787 / 0.780. `tdma_alternative_designs.py` charged acquisition to one slot in three; the lossless ns-3 runs without acquisition give 0.786 / 0.779. For three reports per slot the program was right and the paper's table was not. The four minimum rates in the table came from different definitions. In one cycle they are 27.7, 26.0, 26.3 and 27.6 kbps; with a retry round 32.7, 33.2, 30.7 and 32.5.

A burst of three reports works only if one unit sends all three. Its reports are then up to 30 seconds old.

## The same kind of fault elsewhere

| Place | Finding | Done |
|---|---|---|
| `tdma_slot_sim.py` | Same fault. 24 kbps with one retry: 80% missed, not 53%. Its "exception" case was the same run as "no retry" | Repaired; column removed |
| `fig_cross_cycle_recovery` | Formula used the average channel state for members that keep failing, which also favours recovery. The stored figure came from runs of a few cycles | Exact chain; new figure; event simulation agrees |
| `run_joint_experiment.py`, `..2.py` | "GE" runs used independent losses at 80% because the link model was never set | Repaired; not used in DR |
| `tdma_alternative_designs.py` | See above | Repaired |
| `swarm_model.py` | Channel steps once per cycle for everyone: no fault. All commands of a cluster use one shared channel state. Coordinator ingress is counted before losses and commands, so it is constant | Buffer factor 1.30 withdrawn from the supplement |
| `ge_parameter_anchoring.py` | Values "from Lutz et al." cannot be traced. Search summaries of the abstract give elevations of 13-43 degrees; the script lists 60 and 80 | Warning in the file; claim withdrawn |
| `table_sweep_results.json` | Holds 20.7% overhead in the stress case, from an older model; the paper says 46% and the current model gives 46.0% | Listed in `claims.md`; not used in DS |
| Paper, rate formula | `C/(gamma x alpha)` returns the rate you put in, so "29.9 kbps" was 30 | Replaced by a closed form |
| `swarm_mc.py` | No channel model, no fault found | - |

## Comparison with ns-3

50 settings: 0, 1 and 2 retry rounds, channel constant within the cycle or changing before each round. Differences in missed cycles are at most 2.3 points, apart from 31 kbps (19% against 28%): ns-3 sends whole bytes there and has 10 spare slots instead of 11. Delivery agrees within 0.1 points, and with the exact value.

**What the two share, and so cannot check:** frame sizes, code rate, guard and acquisition time, channel type and loss numbers, the order of the phases, and members knowing at no cost that they must retry.

## What decides it

1. Acquisition plus guard time: **assumed**. Each extra ms costs 0.31 kbps without and 0.42 kbps with a retry round.
2. How long a bad channel lasts: **assumed**. 2 cycles on average gives 32.7 kbps; 5 cycles 36.5; 10 cycles 40.7. So 35 kbps is too low if bad states last longer than about 3 cycles.
3. Size and rate of the reports: project choices.

## How we attacked it

| Attack | Outcome |
|---|---|
| Other method: ns-3, binomial count, exact Markov chain | Agree |
| New ns-3 runs with 8-19 ms acquisition at 35 kbps | 0.84% missed at 10 ms, 1.64% at 10.5, 90% at 19: the paper's limit fell |
| 20 ms turnaround, inside the 2-50 ms the paper quotes for real radios | One retry round no longer fits; 43 kbps needed. The paper said "still feasible" |
| Clusters of 50 and 200 in ns-3 | Sizing holds: 1.2% missed at 16 kbps (50), 0.62% at 73 kbps (200) |
| Setting in which another slot design wins | Tracking needs 2 kbps less; three-packet bursts lose their gain once retries count |
| Two retry rounds | 8.9% missed at 35 kbps, 1.3% if the channel changes in between; fits at 40 kbps |

## The bet

Keep 35 kbps for sizing, with one retry round. **Reconsider and go to 40 kbps when** a radio is chosen whose measured acquisition time (95th percentile) is above 10 ms or whose turnaround is above 7 ms, or when bad channel states last longer than 3 cycles. 40 kbps holds up to 19 ms acquisition. The cost is small: the paper's link budget has 14 dB of margin at 35 kbps, and 40 kbps takes 0.6 dB of it.

## What it changes in the plan

- A-034 can close. The rate does not change.
- Measuring acquisition time, turnaround and fade length now ranks above further simulation of this link.
- New work: a model of the coordinator buffer; the consensus equation; supplement parts E-H.

## Limits

One cluster, 500 km radius, no Doppler, no interference between clusters, no cost for telling members to retry. ns-3 was not run with other loss parameters. Supplement parts E to H and the age-of-information results were not rerun, and no references were opened for this version.

## Reproduce

```bash
cd publications/scripts
python run_paper02_checks.py                       # 40 s, one core
python run_ns3_tdma_extra.py --binary <ns-3 binary>  # 33 s on two cores; only needed to redo runs-extra.csv
python -m pytest tests/test_paper02_channel.py tests/test_tdma_slot_sim.py tests/test_packet_level_tdma.py tests/test_tdma_alternative_designs.py tests/test_ns3_tdma_study.py
```

The first three tests in `test_paper02_channel.py` fail on the old models (6.8 instead of 9.0 losses in both; 37% instead of 68%).

## Site updates needed

Paths are in the site repository, at commit 250757b. `scaling-paper` = `src/content/blog/research/swarm-coordination-scaling-paper.md`. `message-passing.ts` = `src/lib/services/simulation/swarm-coordination/message-passing.ts`.

| Where | Says now | Should say | Kind |
|---|---|---|---|
| `message-passing.ts:425` | `M_r = 2` | 1. With 2, **the simulator calls its own default (35 kbps, 100 units) infeasible**: margin -328 ms | simulator repair |
| `message-passing.ts:419-426` | P95 of losses in the bad state only, 14 members | 99th percentile of Binomial(n, 0.0909): 16 of 99. Retry time = 16 slots | simulator repair |
| `message-passing.ts:435` | `coordInfoRateKbps / (gamma * alphaRX)` | Returns the slider value (35 in, 35.0 out). Use `((n + X) * 2460 + 7120) / (T_c - (n + X) * 9.7 ms - 4 ms)` with n = 99; X = 0 gives 27.7, X = 16 gives 32.7 kbps. The 7,120 bits hold 16 per member | simulator repair |
| `message-passing.ts:411-416` | broadcast 20 + 5 ms fixed, no ACKs | the superframe table of the paper (207 ms at 35 kbps) | simulator repair |
| `src/lib/components/simulators/swarm-coordination/CoordinationResults.svelte:93` | "ARQ (P95)" | "One retry round (99% of cycles)" | edit |
| `CoordinationResults.svelte:107-110` | "Min PHY" | "Lowest rate, with one retry round" | edit |
| `src/lib/services/simulation/swarm-coordination/monte-carlo.ts:40` | `phyRateKbps: 35` | stays | none |
| `scaling-paper:20-22` | corrections of 23 and 24 December | add: "**Update, 24 December 2026 (version DS).** 35 kbps holds with one round of retries, but only if a radio locks on within 10 ms. Earlier versions said 19 ms. We assume 5 ms and have not measured it." | dated correction |
| `scaling-paper:4` | "yield a 35 kbps recommended PHY rate ... supports 35 kbps but not 30 kbps" | add "if radios lock on within 10 ms" | edit |
| `scaling-paper:52-56` | 20.2 / 27.1 / 29.9 / 30 kbps (680 ms) / 35 (1,830 ms) | 20.3 / 27.2 / 27.7 without retries / 32.7 with one retry round / 35 (1,874 ms) | dated correction |
| `scaling-paper:58` | 1,830 ms "with margin left over" | 1,874 ms; retries take up to 1,280; 594 ms are left | dated correction |
| `scaling-paper:85-90` | ns-3 table | add row: "How slow may a radio lock on at 35 kbps? 10 ms. At 19 ms 90% of cycles miss" | edit |
| `scaling-paper:98-106` | "Paper (Version DQ)", 20.2 kbps | Version DS, 20.3 kbps | edit |
| `scaling-paper:112` | "four alternative TDMA slot structures" | add that the table was wrong up to DR | dated correction |
| `scaling-paper:116-118` | "Per-Cluster Sizing is Established. The coordinator link needs 35 kbps" | "35 kbps fits our assumed radio. 40 kbps is safer until acquisition time is measured" | dated correction |
| `scaling-paper:122` | "with spatial reuse factor R >= 3, fleet-level coordination is feasible at the 10-second cycle" | only if at most 1.2% of clusters use the channel at once; at 10%, R = 3 gives 90 seconds | dated correction |
| `scaling-paper:131-132` | list of scripts | add `tdma_sizing.py` and `run_paper02_checks.py` | edit |
| `src/content/blog/research/swarm-coordination-architecture-findings.md:24` | "peer-reviewed paper ... independent NS-3 validation ... definitive results" | The notice on line 20 withdraws this, but the text stands. Strike it, and add the 10 ms condition to the 35 kbps | dated correction |
| `src/content/research-questions/phase-1/rq-1-24-swarm-coordination-architecture-scale.md:56` | ns-3 supports "100 units, a report every 10 seconds, 35 kbps, one round of retries" | add "if a radio locks on within 10 ms; we assume 5" | edit |
| `src/content/research-questions/phase-2/rq-2-17-fleet-coordination-scale-constraints.md:56` | the same sentence | the same addition | edit |
| `src/content/publications/index.yaml:14-20` | status draft, no version | stays "draft" | none |

Looked at and nothing found: rq-1-39 (coordinator duty cycle), rq-1-6, `src/lib/explore`, `src/routes`, `src/lib/services/bom*`, `src/content/validations`, `film/`, consensus documents. Search terms: kbps, TDMA, ns-3, Gilbert, 35 kbps, 30 kbps, "Paper 02", packet-level, ingress, spatial reuse, acquisition time, coordination-scaling. Model specifications and `round-*` records were left alone.

## Proposed issues

- **The coordination simulator on the site calls the recommended link infeasible** (`bom-1-7`). At its defaults it counts two retry rounds, the paper recommends one. Its "minimum rate" repeats the slider.
