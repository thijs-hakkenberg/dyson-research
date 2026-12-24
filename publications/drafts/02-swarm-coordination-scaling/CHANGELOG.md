# Changelog, Paper 02

Started with version DS. Older versions are described in `../PLAN.md` and `../STATUS.md`.

## DS, 24 December 2026 (A-034)

The design point stays: 35 kbps with one retry round for 100 units. Its margin is much thinner than DR said.

| Item | DR | DS | Why |
|---|---|---|---|
| Acquisition time that 35 kbps tolerates (4.7 ms guard) | 19 ms | 10 ms with one retry round, 23.9 ms without | The old limit left out the retries. ns-3: 90% of cycles miss at 19 ms |
| Turnaround that 35 kbps tolerates | 10 ms, still feasible at 20 ms | 7 ms; 20 ms needs 43 kbps | Same; slot efficiency at 20 ms is 0.60, not 0.68 |
| Minimum rate | 29.9 kbps | 27.7 without, 32.7 with one retry round | The old formula returns the rate you put in |
| Tracking slots, efficiency at 30/35 kbps | 0.773 / 0.761 | 0.787 / 0.780 | The program charged acquisition to one slot in three |
| Three reports per slot | 0.803 / 0.793 | 0.798 / 0.792 | No program gives the old values |
| Minimum rates of the four slot structures | 29.9, 24.8, 25.7, 27.1 | 27.7, 26.0, 26.3, 27.6 (with retries 32.7, 33.2, 30.7, 32.5) | One definition for all |
| "Cold start is the most conservative" | yes | not with retries | A lost burst repeats three packets |
| Delivery with two retries, fast channel | 98.9% | 98.3% | Faulty channel step |
| Lost reports that one retry round recovers | 27% | 19% (two rounds: 27%) | 27% belongs to two rounds |
| Recovery P95 at p_BG = 0.10 | 12-18 cycles | 4, 10, 15 | No setting gives the old range; old figure from runs of a few cycles and an approximate formula |
| Coordinator ingress tail, buffer factor 1.30 | claimed | withdrawn | The simulator has no such tail |
| Loss parameters "from Lutz et al." | claimed | withdrawn | Mapping cannot be traced |
| Consensus overhead 2.8% | claimed | withdrawn | The printed equation does not give it |
| Fleet reuse table | mixed | from its equation, at 1.2% and 10% of clusters on RF | Rows did not follow from one input |
| Supplement B | 13.3 kbps per second of acquisition; 92.2 ms slot; 77 ms outside | 0.31-0.42 kbps per ms; 91.7 ms; 241 ms | Arithmetic; broadcasts were missing |
| Supplement J, claim map | "NS-3 placeholder" | one row per claim, with its check | |

The supplement now uses `\appendices`: with `\appendix`, LaTeX dropped every section heading after the first.

## DR, 24 December 2026 (A-030)

The ns-3 section reports runs that exist. See `../STATUS.md`.
