# Which early conclusions the plan leans on (A-047, CI-86)

26 December 2026. Of the first 20 conclusions 17 were written by Claude from Claude's proposals alone (see `SUMMARY.md`). This list says which of the 20 matter for a bet in
`reconciliation/PLAN-2026-12.md` or a finding, and so are rewritten first. Found by searching the plan, design review, decisions, findings files and the site's services for each question number, then reading
the summary of the conclusions named below. A bet can lean on a conclusion without naming it; that would not show here.

## Rewrite first

| Order | Question | What the conclusion says | What leans on it |
|---|---|---|---|
| 1 | rq-1-42 failed units | removing a failed unit is not feasible with the propulsion planned | the bets on collision limit and on a unit that loses control. The study on 1% of the Sun (A-050) needs dead units gone within about 9 days at that size: the two collide |
| 2 | rq-0-14 propellant in Phase 0 (still `answered`) | design the station for it, install it later | source of water; P0-F15 |
| 3 | rq-1-24 coordination of millions of units | tiers of coordinators | P1-F05 (coordinators not counted); control link |
| 4 | rq-0-18 human rating (still `answered`) | all tugs get a structure fit for people | tug mass and cost; P0-F15 |
| 5 | rq-0-11 metallurgy | gravity of 0.05-0.15 g for smelting | P0-F18; its equation is already known not to give this (A-032) |

## No rewrite needed: later studies replaced them

| Question | Replaced by |
|---|---|
| rq-1-11 end use of power | A-040, users of power in space |
| rq-2-20 years to 100 GW and 1 TW | `swarm_buildup_model.py`; A-015 in progress |
| rq-1-21 feedstock | A-013, material demand |
| rq-0-28 cost method | the total for all phases is no longer shown |

## Later, no bet found that leans on them

rq-0-26, rq-0-29, rq-0-30, rq-0-47, rq-0-48, rq-1-16, rq-1-33, rq-1-40, rq-2-3, rq-2-8, rq-2-17. P0-F15 notes that several of these never reached the specifications.

## How

On the machine with Databricks access, after the change to `run-discussion.js` is merged in the site repository:

```
for q in node-end-of-life-disposal propellant-production-phase-0-scope swarm-coordination-architecture-scale human-rating-transport-vehicles microgravity-metallurgy-scaling; do node scripts/run-discussion.js --question=$q --resynthesize --synthesizer=<not a Claude model>; done
```

This writes a second conclusion next to the first one from the same stored answers, now with every proposal in it; it costs one call per question. The first conclusion stays as the dated record. Where
the two disagree on a point a bet uses, run the discussion again with `--framework`.
