# Status of the papers

**None of these papers is ready to cite or submit.** They are drafts. Reviews in the `reviews/` folders were written by AI models, not by outside experts. An outside audit on 23 December 2026 raised the points below.

| Paper | Open point | Checked by us? | Action |
|---|---|---|---|
| 01 ISRU economic crossover | With the same delivery schedule on both routes, the audit gets 54% instead of 85% of runs with a crossover, and 26% under a further change | Not yet | A-029 |
| 02 Swarm coordination scaling | **The "NS-3 validation" has no simulation output behind it.** See below | Yes | A-030 |
| 03 Multi-model AI consensus | Printed vote counts differ from the archive (audit: 162 votes with 13 rejections, against 207 with none) | Not yet | A-031 |
| 04 Microgravity metallurgy | Two sources could not be found, four have wrong details (audit) | Not yet | A-032 |
| 05 ISRU water extraction | With the printed inputs the audit gets 62% and 28% instead of 90.4% | Not yet | A-033 |

The actions are in [`reconciliation/REGISTER.yaml`](../../reconciliation/REGISTER.yaml).

## Paper 02: the NS-3 comparison

Section "Independent Validation via NS-3" calls the agreement with NS-3 the primary validation result. On 23 December 2026 we found no evidence that it was run:

- `ns3-validation/results/` is empty, and NS-3 is not installed on the machine that holds the archive.
- `scripts/generate_ns3_validation_fig.py`, which draws the figure, evaluates a formula with slightly different framing and an assumed spread of 0.8%. It reads no simulation output.

Until real output turns up or the scenario is run, read the "NS-3" curve as a second calculation with the same formula. It does not validate anything independently. The scenario code in `ns3-validation/` is real and can be built.
