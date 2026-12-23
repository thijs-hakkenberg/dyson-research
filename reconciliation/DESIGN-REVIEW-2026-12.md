# Design review: specifications, 3D models and blueprints (2026-12-23)

The film gave most BOM items a proper design. This review moves those designs into the explorer,
checks them against the consensus specifications, and redraws the blueprints from the same models.

## Result

| | Before | Now |
|---|---|---|
| Physical BOM items with their own design | generic shapes shared between items | 42 of 42 |
| Blueprints | 6, drawn by hand, some of superseded designs | 42, drawn from the 3D models |
| Film and explorer | separate models | one shared set in `src/lib/explore/scene/models/` |

Five lines have no hardware and no model: bom-0-7, bom-0-10, bom-0-11, bom-0-17 and bom-3a-5.
`models.test.ts` fails if a physical item has no design.
After a design changes, run `node scripts/build-blueprints.js`; `--check` reports stale sheets.

## Where the film and the specification disagreed

**Settled on 2026-12-23.** The film was corrected and rendered again, and now uses the same designs as the
explorer and blueprints. The table records what the first version showed. The workshop's supply ship in the
film is now the bom-1-6 tug.

| Item | First film | Specification | Film, explorer and blueprint now |
|---|---|---|---|
| Cargo tug (bom-0-4) | ~640 m² of arrays, 4 thrusters | 3,500–16,000 m², 15–24 strings | ~4,200 m², 20 thrusters |
| Processing plant (bom-0-3) | one line, ~310 m² of radiator | three lines, 1,000–2,000 m² | three lines, ~1,700 m² |
| Mining robot (bom-0-2) | 4.5 m long | 3–3.5 m stowed | 3.3 m wide, 4.6 m long with drum head and tether out |

## What the designs assume

- **No agreed size.** Where the models differ, the drawing uses the geometric mean and lists each
  proposal beside it. This applies among others to the tug, the collectors, the assembly node and
  the mass driver.
- **Assumed layout.** Sampling system (0-14), debris control (0-15) and propulsion module (0-16)
  have a specification but no stated layout. Their sheets say so.
- **Provisional items.** Lunar plant (1-8), catcher (1-9), relay (2-4) and ground station (2-5) are
  first sizings; no model panel has specified them. The owner accepted them for now (D-06). Every sheet
  carries a "PROVISIONAL" box.
- **Exaggerated parts.** Phase 3b coils and rims are drawn thicker than true, and the mass
  driver's coils about ten times too large. Both would otherwise be invisible.

## Designs changed by the emitter result

rq-2-36 (2026-12-23) changed two designs. Models and blueprints were redrawn the same day (A-018).

| Item | Was drawn as | Now |
|---|---|---|
| Collector (2-1) | lasers on the back of the 240 m sheet | a second sheet with stiff laser tiles, turning on its own towards the relay: 120 m on a 50,000 m² unit |
| Relay (2-4) | 3.8 km light receiver | 6.5 km |

The second sheet is in no model's specification (CI-42). The film does not show it yet; that waits for the
panel (A-020).

## Points for the specifications

These need the model panel; no consensus text was changed.

| Item | Point | Logged as |
|---|---|---|
| Collector (2-1) | Drawn as a laser emitter, because no other route to Earth closes. No specification asks for it, nor for the separate turning sheet it needs | CI-41, CI-42, P2-F04, rq-2-36 |
| Mass driver (1-5) | Catch zone does not fit the stated destination; no cargo in Phase 1 | CI-37, CI-38, P1-F02, P1-F03 |
| Factories (2-3) | No final number | CI-39, P2-F03 |
| Swarm control (1-7) | Coordinator craft are specified but not counted, so they are not modelled either | CI-40, P1-F05 |
| Debris control (0-15) | Shrouds sit in 0-2 and 0-3 by consensus; GPT wants them here. The model shows them here with that remark | existing divergent view |
| Launch and delivery (0-8) | The 8 × 18 m fairing is Gemini's, the cartridge size Claude's; the sheet combines them and now names who proposed what | this review |
