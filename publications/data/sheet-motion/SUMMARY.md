# How much do the real sheets move, against the optical tolerance? (A-010, rq-1-47, rq-2-36)

## Design (2026-12-24, written before the code)

**Decision.** Whether the laser route from 0.7 AU stays in the plan. It ends if a tile's path error is above 100 nm in
most runs. 50 nm costs 8% of the beam, 100 nm 29%, 141 nm half.

**Computed.** For the 240 m collector and the 120 m emitter sheet: modes, amplitude and speed of vibration, wrinkle and
sag slope, share of the bending that reaches a stiff tile, tile path error, tile tilt against steering stroke.

**Options on equal terms** (same random draws): (1) lasers on the collector film; (2) stiff tiles, no steering; (3) with
steering, tile positions not measured; (4) positions measured; (5) as 4, on a sheet built for the job: more tension,
springy links between tiles, low thermal expansion. Options 2 to 4 use the sheet as specified (0.5 N/m, polyimide).

**Inputs.** Ranges with sources in `sheet_motion_model.py`. Damping from flight and vacuum tests; wrinkles from
laboratory measurements; sunlight noise from published solar data. Tile mounts, thrusters, joint steps and slips are assumed.

**What the pilot loop can correct.** Each tile compares the pilot wave arriving now with a shared reference and sends the
opposite phase now. So sheet movement along the beam cancels, whatever the distance: the 2.5–14 minutes of light travel
do not enter. It cannot correct: movement within one loop time; bending inside a tile; sideways tile position times the
lead angle; tilt beyond the steering stroke; errors of the reference. These are what the model counts.

**Left out.** Rim and boom modes (makes the answer too good), large-amplitude stiffening (too bad), meteoroid hits (too
good, one tile at a time), a faster-than-simple control loop (too bad), ageing and creep (too good).

**Hand calculation.** Emitter at 0.5 N/m and 1.5 kg/m²: wave speed 0.58 m/s, lowest mode 3.7 mHz. A 0.1 N thruster on
26 t gives 4e-6 m/s², up to ten times that at the rim through its lever arm: speeds of 0.1–1 mm/s. Over a 0.07 ms loop
that is 7–70 nm. Heat mismatch of 20 ppm/K × 10 K wrinkles polyimide to slopes of about 20 milliradians. A tile 0.2 mm
out of place at the median lead angle costs about 50 nm. Expected: vibration is not what ends it; position and tilt may.

**Changed after a first test run of 2,000 draws.** Added: tiles set crooked on their feet, and the sheet's own pointing error uses
up steering stroke. Without them sheet 5 looked too good (90% of the beam instead of 88%, 24% lost at P10 instead of 41%).
The pointing range was lowered from 2–20 to 0.5–10 milliradians, because the turning joint allows it.

## Short answer

**The test that ends the laser route is not met, but the sheet as specified does not work.** Vibration is not the problem.
A pilot loop cancels it to about 8 nm. The problem is slope: a polyimide sheet at 0.5 N/m wrinkles, and its tiles lean by
about 24 milliradians, more than they can steer back.

- **As specified** (0.5 N/m, polyimide): path error is above 100 nm in 37% of runs. Even so, only 9% of the tiles can
  still aim at the relay, and about 5% of the beam arrives. 2 runs in 10,000 reach 71%, the share that 100 nm alone would leave.
- **Built for it** (about 10 N/m, springy links between tiles, low thermal expansion): median path error 56 nm
  (39–87), above 100 nm in 6% of runs. 88% (59–94) of the beam arrives; 86% of runs reach 71%.
- Nobody has built or designed that second sheet. Its values are assumed. So this is a list of requirements, not a proof.

## Results (10,000 draws, P10 / P50 / P90)

| Build | Path error, nm | Runs above 100 nm | Tiles that can aim | Beam kept |
|---|---|---|---|---|
| 1. Lasers on the collector film | 29,000 / 115,000 / 521,000 | 100% | 0 | 0 |
| 2. Stiff tiles, no steering | 84 / 296 / 871 | 86% | 0 | 0 |
| 3. Plus steering | 84 / 296 / 871 | 86% | 2 / 9 / 26% | 0 / 0 / 10% |
| 4. Plus measured tile positions | 48 / 81 / 244 | 37% | 2 / 9 / 26% | 0 / 5 / 20% |
| 5. Same, sheet built for it | 39 / 56 / 87 | 6% | 84 / 100 / 100% | 59 / 88 / 94% |

"Beam kept" is path error and steering together. Gaps between tiles and dead tiles come on top, as before (rq-2-36).

| Sheet | Lowest modes, mHz | Vibration, mm rms | Speed, mm/s rms | Sag, mm | Slope from wrinkles, mrad | Time to settle, h |
|---|---|---|---|---|---|---|
| Collector, 240 m, 0.6 N/m | 5.7, 9.0, 12, 13 | 1.2 / 2.7 / 5.8 | 0.10 / 0.20 / 0.43 | 31 / 58 / 90 | 17 / 24 / 34 | 0.4 / 0.9 / 2.0 |
| Emitter, 120 m, 0.6 N/m | 4.1, 6.6, 8.8, 9.5 | 1.2 / 2.8 / 8.2 | 0.06 / 0.12 / 0.26 | 8 / 15 / 23 | 17 / 24 / 34 | 0.6 / 1.2 / 2.8 |
| Emitter, 120 m, 11 N/m | 17, 28, 37, 40 | 0.2 / 0.5 / 1.2 | 0.05 / 0.12 / 0.27 | 0.5 / 0.8 / 1.3 | 0 (taut in 97%) | 0.1 / 0.3 / 0.7 |

**What shakes the emitter** (median rms, as specified / built for it): thruster steps 2.2 / 0.06 mm; steps of the turning
joint 1.3 / 0.5 mm; sunlight noise 0.004 / 0.0003 mm; slips in the rim 0.0003 / 0.0002 mm. A 50 Hz reaction wheel moves a
resonating rim by about 20 nm, and the loop leaves less than 1 nm. A sheet of tiles also cannot carry waves faster
than 4–15 Hz. There is no thermal snap from shadow: the collector has no eclipses.

**What makes up the 56 nm** (median): phase reference 29, tile optics 21, pilot noise 15, tile position 15, tile tilt 12, heat
through the tile 8, motion within a loop 8, tile feet 3, sheet bending 0.01. The sheet's own part is 28 nm (12–66).

**Share of the bending that reaches a tile:** 0.05% (0.01–0.2%) as specified, 0.4% (0.1–1.3%) at higher tension. The
earlier condition of "below about 1%" holds. On a taut sheet even 1% does not matter, because little is left to bend.

## What has to be true

One input fixed, the rest drawn (2,000 draws each), for the sheet built for it:

| Requirement | Works | Fails |
|---|---|---|
| Tension **everywhere** on the sheet | 3 N/m or more (84% of the beam) | 1 N/m (37%) |
| Sheet stays taut: tension / stretch stiffness above heat strain plus making errors | 10 N/m on links of 10,000 N/m | 10 N/m on plain 25 µm polyimide (6% as specified) |
| Thermal expansion of sheet and links | 5 ppm/K or less | 20 ppm/K: 32% of runs above 100 nm |
| Damping ratio | 1%; 0.1% still has 79% of runs under 100 nm | 0.01%: 55% above |
| Tile feet, sideways stiffness | 300 N/m or less | 3,000 N/m: 63% above |
| Tile stiffness | 1 N m (0.4 mm solid silicon) | 0.03 N m: 68% above |
| Tile steering, each way | 10 milliradians | 2 milliradians: nothing arrives |
| Sheet pointed at the relay within | 5 milliradians | 20 milliradians: nothing arrives |
| Steering loop | 10 ms | 100 ms: 54% above |
| Piston loop, simple kind | 0.1 ms (about 1.6 kHz) | 1 ms: 72% above |
| Tile position along the lead direction | 0.1 mm over 120 m | 0.3 mm: 56% above |
| Shared phase reference | 15 nm | 50 nm: every run above |

A rim that holds 10 N/m needs a carbon tube ring of about 0.65 t (margin 3 against buckling), 4% of the 17 t sheet. So
tension is affordable. Three things are not in any design yet: about 3.9 million tiles per sheet, each with three
actuators; at 1.5 kg/m² the tile, laser, feet, actuators and wiring together may weigh 3.8 g; and a way
to measure tile positions to 0.1 mm.

## What the pilot loop can and cannot correct

The 2.5–14 minutes do not matter for sheet movement: each tile answers the wave that is arriving now. They matter
only for the lead angle (up to 436 microradians), and there a sideways position error becomes a path error. Unmeasured, that
costs 242 nm as specified. With an expansion of 0.5 ppm/K it nearly disappears even without measurement
(5% of runs above 100 nm). A loop that also tracks speed would lower the lag at 1 ms from about 120 nm to under 1 nm,
so the need for a 0.1 ms loop is a property of the simple loop assumed here.

## How we tried to break it

- **Shake it harder.** 3 times: 21% of runs above 100 nm. 10 times: 57%. The margin on motion is a factor of 3 to 10.
- **All disturbances at their worst with 0.1% damping:** 57% above 100 nm. The weak spot is tile tilt, not piston.
- **Worst point of the orbit:** median 62 nm, 7% above.
- **Sheet as specified, one change only.** Tension 10 N/m, softer links or low expansion alone: 96–99% of runs keep less than
  71% of the beam. Steering of 40 milliradians: 59%. 30 N/m: 64%. It takes tension and links together.
- **Other methods.** A time-domain simulation of the membrane agrees with the mode sum within 5%. The wrinkle formula agrees
  within 30% with slopes measured on 25 µm polyimide (Wong & Pellegrino). That is the only comparison with independent
  data, at 0.13 m, not 120 m.
- **Stable:** half or twice the draws and other seeds move the median by less than 1 nm and the 6% by less than 0.5 points.
- **Against the hand calculation:** speeds came out at 0.12 mm/s, at the low end of 0.1–1. Wrinkle slope 24 against 20.

## Limits

- Screening model. Round sheet, fixed rim. Rim, boom and joint modes are missing; ROSA in orbit was softer than its model.
- Assumed and decisive: tension and links of sheet 5, making errors, tile feet, steering stroke, joint steps, phase reference.
- Averages over the sheet. Tiles close to a slip or a meteoroid hit drop out for a while; that is not counted.
- Damping was measured at 0.1–2 Hz and larger movement. At 0.02 Hz and below 1 mm there are no data.
- Even tension is assumed. ROSA's data point to one blanket edge that had lost almost all its tension.

## What would overturn it

- Local tension below about 1 N/m on a real sheet: the route fails on tilt. Making errors of 0.1% strain already cost a third
  of the beam (median).
- Tile steering that cannot do 5–10 milliradians within the 3.8 g: the route fails, whatever the motion.
- Damping near 0.01%, or shaking 10 times stronger: path error above 100 nm in most runs.
- The other way: a stiff backing truss instead of a tensioned sheet would remove most of the slope. Not studied.

**Next, cheapest first:** a tile foot and steering design with its mass; a 1–2 m tiled panel under 3–10 N/m, measuring slope and
damping in vacuum. Full finite elements should wait for a real rim and link design.

## Sources

- ROSA in orbit, modes 0.4–2.2 Hz, damping 0.5–6.1%, uneven tension: [NTRS 20190000446](https://ntrs.nasa.gov/citations/20190000446)
- 20 m solar sail in vacuum, damping 2–3%: [NTRS 20050245054](https://ntrs.nasa.gov/citations/20050245054)
- Wrinkle wavelength and height on polyimide: [Wong & Pellegrino 2006, part I](https://msp.org/jomms/2006/1-1/jomms-v1-n1-p02-p.pdf)
- 1 m membranes, wrinkles about 2 mm high: [NTRS 20040066101](https://ntrs.nasa.gov/api/citations/20040066101/downloads/20040066101.pdf)
- Sunlight noise, 0.13% per root Hz at 1 mHz: [ASTROD, arXiv 0704.3333](https://arxiv.org/pdf/0704.3333)
- JWST tilt events, mostly under 10 nm, one above 50 nm: [arXiv 2307.11179](https://arxiv.org/pdf/2307.11179)
- Polyimide expansion 20 ppm/K: [Kapton HN data sheet](https://www.epectec.com/downloads/DuPont-Kapton-HN-Polyimide-Film.pdf)
- Everything else: the input table in `sheet_motion_model.py`, marked "assumed" or "hand calculation".

Rerun (about a minute): `python publications/scripts/run_sheet_motion.py`. Tests: `pytest publications/scripts/tests/test_sheet_motion.py`.

## Proposed text for the question pages

**rq-1-47** (status to `investigating`):

> **First results, 2026-12-24** (`sheet_motion_model.py`, a simple mode model, not finite elements). The 240 m collector
> swings at about 6 millihertz, one swing in three minutes. It moves by about 3 mm (1–6) and needs about an hour to
> settle. Sunlight pushes it 6 cm out of flat. Thruster steps and the turning joint cause most of the movement; changes in
> sunlight hardly any. Wrinkles matter more than vibration: at 0.5 N/m the sheet leans by about 24 milliradians from place
> to place. For a solar collector that is harmless. For a laser sheet it is not (rq-2-36).
> Still open: rim and boom movement, damping at such slow swings, and flutter limits in full 3D.

**rq-2-36** (status stays `investigating`; replaces the first point under "What is still open"):

> **Update, 2026-12-24: sheet motion.** The laser sheet works only if it is built for the job. As specified, at 0.5 N/m, it
> wrinkles, tiles lean by about 24 milliradians and 5% of the beam arrives. With at least 3 N/m everywhere, better 10,
> springy links between tiles and low thermal expansion, the median path error is 56 nm (39–87) and 88% (59–94) of the beam
> arrives. Vibration adds only about 8 nm, because each tile answers the pilot beam within 0.1 milliseconds. The light
> delay of minutes plays no part in that. Each tile must also steer by 10 milliradians, stand on soft feet and know its
> position to 0.1 mm. No such sheet has been designed, and tile, laser, feet and motors together may weigh only 3.8 grams.

## Review (2026-12-24, by the session that ordered the study, not by its author)

- Rerun gives an identical `results.json`; 14 tests pass.
- By hand: 20 ppm/K × 10 K is 0.02% too long, so a slope of √(2 × 0.0002) = 20 mrad. With about 7 mrad of stroke left after
  pointing, 1 − exp(−(7.4/24)²) = 9% of tiles can aim. Both agree with the table.
- Not checked: the source documents, and the ranges marked assumed. No outside engineer has looked at this.
- Read the result as "fails as specified, conditional if redesigned". The 88% belongs to a sheet with assumed properties.
