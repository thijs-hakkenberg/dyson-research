# Simulators taken off the site

These ran in the browser and were part of the `dyson` repository. They were removed on 29 December 2026, because their results were
wrong or no page used them. The last commit that holds the code is `e49269e` in `dyson`; to run a script that imports it, check that commit out:

    git -C ../dyson worktree add ../dyson-old-simulators e49269e

| Folder under `src/lib/services/simulation/` | What was wrong | What replaces it |
|---|---|---|
| `swarm-dynamics` | collectors as gas drifting at random, no steering, no failures | `steering_swarm`, `swarm_debris`, `small_swarm` models |
| `swarm-coordination` | stopped after minutes of the days it should cover; overhead was a formula | `ns3-validation/packet-level/`, `data/steering-swarm` |
| `depot-logistics` | depots on a flat disc around the Sun, while the swarm is a ring | `data/steering-swarm` |
| `isru-economics` | totals compared at different numbers of units | `data/paper01-recheck` |
| `fleet-logistics` | tugs left at any time | `data/tug-windows` |
| `self-replication` (old) | copy time was an input; factories never failed or wore out | `factory_fleet_model.py`; the new `growth-model.ts` on the site follows it |
| `capture`, `electrical-fault`, `deployment-reliability`, `supply-chain` | not checked; no page used them | none |

Files here that import or cite the old code: `rerun_browser_simulators.ts`, `rerun_isru_simulator.ts` (need the commit above),
`swarm_model.py`, `swarm_mc.py` (own code, only named in comments), and development notes of papers 02, 04, 05, 06 and 07.
