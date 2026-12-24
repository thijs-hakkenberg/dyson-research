# Where the numbers of version DS come from

Commands run in `publications/scripts/`. **R** = `python run_paper02_checks.py` (40 s), which writes `data/paper02-model-check/results.json`. **N** = `python run_ns3_tdma_study.py --binary ...` and `analyse_ns3_tdma_study.py`, `data/ns3-tdma/summary.csv`. **X** = `python run_ns3_tdma_extra.py --binary ...`, `data/ns3-tdma/runs-extra.csv`.

| Number in the paper | Command | Field |
|---|---|---|
| Slot efficiency 0.761 / 0.744 / 0.732, and tracking, conservative, optimistic rows | R | `structures.*.gamma_*` |
| Minimum 27.7 and 32.7 kbps; table of slot structures | R | `structures.*.min_rate_*`, `margin_35_pct` |
| Margins 680, 1,874, -1,408 ms | R | `sensitivity.margin_ms` |
| 14.9 / 28.6 ms at 35 kbps, 23.9 / 37.7 ms at 40 kbps guard plus acquisition | R | `sensitivity.max_guard_plus_acquisition_ms` |
| 0.31 kbps per ms | R | `sensitivity.min_rate_change_per_ms_of_acquisition` |
| 0.42 kbps per ms with retries | by hand: 115 x 32.66 / (10,000 - 115 x 9.7 - 4) | |
| 0.60 and 43 kbps at 20 ms turnaround | R | `sensitivity.turnaround_20ms` |
| 36.5 and 40.7 kbps at p_BG 0.2 and 0.1 | R | `sensitivity.min_rate_one_retry_by_p_BG` |
| 31.1 kbps at p_B = 0.5 | `tdma_sizing.COLD.min_rate(True, p_B=0.5)` | |
| 16.1 / 73 / 305 kbps for 50 / 200 / 500 units | R | `sensitivity.min_rate_by_cluster` |
| 9.0 lost on average, P95 14, P99 16 | R; binomial(99, 0.0909) | `structures.*.retry_slots_p99` |
| Missed cycles, Python and ns-3 | R, N, X | `against_ns3` |
| Missed cycles against acquisition time | R, X | `sizing_against_ns3` |
| Delivery 90.9, 92.6, 93.4, 96.2, 98.3% | R | `against_ns3.*.exact_delivery` |
| 19% and 27% of lost reports recovered | (0.9263 - 0.9091) / 0.0909 and (0.9337 - 0.9091) / 0.0909 | |
| Recovery mean and P95, recovery figure | R | `recovery` |
| Slot efficiency within 1.4%, 0.08% collisions, ns-3 table | N | `summary.csv` |
| 80% after repair (24 kbps, simplified slots) | R | `slot_simulator` |
| 37% before repair | `packet_level_tdma.py` at commit b854525 | |
| Overhead 5.4 / 9.5 / 46.0% at N = 1,000 | `SwarmCoordinationConfig(node_count=1000, cluster_size=100, simulation_days=1, sync_sample_rate=1.0, max_events=600000, campaign_duty_factor=d)` | not stored |
| Constant coordinator ingress | the same with `max_events=1500000`, `link_model="gilbert_elliott"`, `max_retransmissions=2` and the three campaign settings of `fig_coordinator_buffer_cdf` | not stored |
| Fleet reuse table | by hand from its equation | |
| Command stagger 19 cycles | by hand: 100 x 169.7 / 921.7 | |

## Not traced

- Age-of-information simulation, thundering herd, J2 re-association, link budget and topology comparison in the supplement: not rerun for DS.
- "30 replications, SD below 0.001%, within 0.1%" and the 7 s run time. `table_sweep_results.json` holds 20.7% overhead at the stress case, from an older model; the paper says 46%.
- Mission-phase table and the "under 1% of operational time" note: estimates.
- References were not opened for DS.
