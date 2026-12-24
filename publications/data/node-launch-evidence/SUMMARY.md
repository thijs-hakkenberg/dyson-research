# Does the assembly node have to wait for KDP-0B? (A-036; rq-1-52, rq-0-63)

## 1. Design (2026-12-24, written before the code)

**Decision it informs.** The plan holds the node's launch until KDP-0B. The result that would change it: releasing the node on
tug and mating evidence ends Phase 1 years sooner at a price per year, and a risk of loss, that a funder could accept.

**Computed.** End of Phase 1, spend per year, Phase 1 money spent when KDP-0B is decided, money lost if 0B is cancelled, if the
whole programme stops, or if the node's design proves wrong. All options see the draws of `phase1_start_model.py`.

**Switches kept apart:** node build, node launch, tug fleet, lunar equipment. Each waits for KDP-0B, for the tug and
mating evidence, or for nothing. The earlier study's "five years" released all of them together.

**Options.** W: node build and launch wait. H: build on evidence, launch waits. E: build and launch on evidence.
F: build at once, launch on evidence. S: a node of one fifth scale on evidence, the full node after KDP-0B.

**Hand calculation (start in year 4, all development early).** Evidence and review: year 8.5. Node design ends 8.6, build takes
2.4: node in year 11. Control system is ready in 12.4, first batch 13.6. If the tug fleet still waits for KDP-0B (13.7) it is ready in
16.1; first hundred 20.9; the rest 9.5 to 10: end about year 31, no better than the plan. If the fleet is released too it
is ready in 14.0: end about year 28.5. So the node alone should save almost nothing, node and tugs together about two years.

**What would make the answer go the other way.** A high chance that KDP-0B moves the node or stops the programme; a design
that fails because it was built before its technology was ready; or a tug gate that is itself late.

**Left out, and the direction it pushes.** No launch or receiver cost for Phase 1 (all options). No income for an earlier end. No value
for what an early node teaches the swarm (against E and S). Orbit of the node is not chosen (rq-1-19), which favours E.
