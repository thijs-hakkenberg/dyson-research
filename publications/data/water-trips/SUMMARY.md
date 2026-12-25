# Water from an asteroid, the Moon or Earth (A-042)

Questions: rq-2-32, rq-0-52. Issue CI-74. Item bom-0-4. Screening model. Follows `../paper05-recheck/SUMMARY.md`.

## Design (written 2026-12-25, before the model code)

**Decision it informs.** Which source of water the plan prepares for, and whether Phase 0 needs one at all.

**What would change the plan.** One source cheapest in at least 80% of draws under every defensible reading; or Earth supply winning
at the plan's own demand, so that neither source is needed in Phase 0.

**Quantities.** (1) Time per delivery round of a cargo tug at water-bearing targets, with windows, loading and turnaround, as a distribution.
(2) $ per kg of water at the SEL1 node for asteroid, Moon and Earth, at 10 to 10,000 t a year. (3) How often each is cheapest, and the
round-trip time at which asteroid and Moon tie.

**Equal terms.** Purified water, at SEL1, the same tonnes each year in the same years, the same discount rate, launch price, hardware price, plant
mass per tonne of rock and learning in one draw. Each dollar is discounted from the day it is spent and each kilogram from the day it arrives:
delay costs the same in every route. Fleets are bought once, sized to the yearly delivery, with spares, losses and replacement at end of life.

**Left out.** Failure of a whole route, politics, resale of by-products (favours Earth); use of the water at the asteroid itself (favours
the asteroid, treated as a separate case); reuse of Phase 0 tugs and plant (favours the asteroid).

**Hand calculation.**

- *Trip.* A 1.5 MW tug at 2,500 s and 60% gives 73 N. At 330 t that is 0.22 mm/s², so 4.5 km/s takes 234 days of thrust, 275 at 85% duty, inside an
  800-day return. So thrust does not set the time; the orbits do: 400 days out + 800 back + 2 x 105 between node and escape + 100 loading = 4.1 years,
  plus waiting. Expect 4.5 to 6.
- *Asteroid, 500 t a year, launch at $2,900/kg to SEL1.* 11 tugs plus spares at $550M, bought 1.3 times in 20 years: $940/kg, about 1,700 with interest. Iodine 0.4 kg per kg of
  water: 1,200. Rock 10,200 t a year at 7% and 70% recovery, plant 100 t at $44,000/kg, two lives: 1,500. Development $5B: 1,200. Operations 200. Sum about **$5,800/kg**.
- *Moon.* A lander with 12% dry mass burns 1.6 kg of propellant per kg delivered, which takes 2.05 kg of water, so 3 kg is mined per kg delivered. At 3% ice that is 73,000 t of
  rock a year and a plant of about 600 t: above **$8,000/kg**. At 6% about half the plant.
- *Earth.* $2,900 x 1.1 for tanks: about **$3,300/kg**.
- *At 20 t a year* development alone is above $20,000/kg for both. So Earth should win at small demand, and the asteroid can win only at large demand or dear launch.

---

*Written after the runs. The design above is unchanged.*

## Short answer

**Phase 0 needs neither source. At 10 to 30 t of water a year, water from Earth is cheapest in 100% of draws** ($4,100 per kg at 20 t a year, 2,900–5,700),
and in at least 98.6% under all 22 other readings we tried. The asteroid costs $23,000 (17,000–32,000), the Moon $27,000 (17,000–51,000): development and staff are spread over too little water.

**Between asteroid and Moon there is still no choice.** The asteroid is cheaper in 60–80% of draws from 20 to 10,000 t a year, but in 5% to 99% depending on
the reading. What decides it is how much ice lunar ground holds, more than the round trip.

**A tug delivers water every 6.3 years (5.3–13), not every 4 to 5.** One round trip takes 4.1 to 6 years; the rest is waiting for the next window. By the old trigger
(under 5 years: asteroid) this points to the Moon, but the trigger itself does not hold: the tie lies between 4 and 11 years.

**Where local water does win:** water used at the asteroid itself, from about 300 t a year (made there cheaper in 85%). Nothing in the plan needs that today.

## 1. Round trips

The 150 targets with solved legs were ranked by orbit; metal was a label added later. Only three are known to carry water: Bennu and Ryugu (samples) and 1996 FG3 (absorption near
3 micron). 1989 UQ is dark and B-type, its water not measured. Three dark ones have no spectrum, 132 have none and no low albedo. We solved the legs of the first seven again
for 2030–2051, and let one tug fly to one target for decades, leaving when a window opens.

1.5 MW, 2,500 s, 225 t of water, 50 t dry, 135 m/s per leg extra for the Moon's gravity:

| Target | One round trip, years | Years per delivery | Waiting at the node | Iodine per t of water |
|---|---|---|---|---|
| Bennu | 4.6–5.6 | **6.0** | 0.3–1.3 | 0.35–0.47 |
| Ryugu | 4.6–4.7 | **6.4–6.6** | 1.6–1.8 | 0.35–0.46 |
| 1996 FG3 | 5.7–7.2 | **8.8–13** | 1.4–7.2 | 0.37–0.47 |
| 1989 UQ, if it holds water | 4.1–4.6 | **5.2–5.3** (4.6–4.7 if loaded in 60 days) | 0.5–1.1 | 0.30–0.32 |
| 2001 FC7, dark, no spectrum | 4.8–5.4 | 5.9–6.1 | 0.4–0.9 | – |

The range is over velocity caps of 5 to 6.5 km/s per leg. P10 / P50 / P90 over targets, caps and loading times: hydrated 6.0 / 6.5 / 13; with 1989 UQ 5.3 / 6.3 / 13.

- **Why 6.** Windows return with the relative position of Earth and asteroid: every 6.1 years for Bennu, 7.0 for 1989 UQ, 13 for 1996 FG3.
- **Loading** 30 to 180 days changes little (Bennu 5.9 to 6.0 years). A year of loading costs 1989 UQ a window: 6.8 years.
- **Heavier loads.** At 300 t (legs solved again) nearly the same: 6.0, 6.4–8.7, 13, 5.2–6.8 years. At **600 t** with the same engine 6.1–8.8, 8.7 and 7.0 years; 1996 FG3 drops out. The thrust
  time home rises from 7–10 months to 16–25.
- **Unclassified targets** (109 with windows we could repeat; 89 close at 5.75 km/s): 5.3 / 7.0 / 10 years per delivery, 2 below five years. If 3 to 17% are hydrated
  (Rivkin & DeMeo 2019), 4 to 22 of the 132 are, but fewer than one of those two.

## 2. Cost at SEL1

$ per kg, P10 / **P50** / P90; 20,000 draws, the same for all routes; 20 years of delivery.

| t a year | Asteroid | Moon | Earth | Cheapest: asteroid / Moon / Earth | Asteroid below Moon |
|---|---|---|---|---|---|
| 10 | 30,000 / **41,400** / 57,000 | 27,100 / **41,500** / 71,300 | 4,300 / **5,900** / 7,900 | 0 / 0 / **100%** | 47% |
| 20 | 16,900 / **23,100** / 31,700 | 17,100 / **27,200** / 51,000 | 2,900 / **4,100** / 5,700 | 0 / 0 / **100%** | 66% |
| 30 | 12,600 / **17,200** / 23,700 | 13,300 / **21,800** / 43,100 | 2,400 / **3,500** / 5,000 | 0 / 0 / **100%** | 73% |
| 100 | 6,400 / **8,900** / 12,600 | 7,100 / **12,700** / 26,700 | 1,600 / **2,700** / 4,100 | 0 / 0 / **100%** | 80% |
| 300 | 4,100 / **6,000** / 8,800 | 4,500 / **8,200** / 18,900 | 1,300 / **2,400** / 3,900 | 0 / 1 / **99%** | 76% |
| 1,000 | 3,000 / **4,500** / 6,800 | 2,800 / **5,600** / 14,900 | 1,200 / **2,300** / 3,800 | 1 / 6 / **92%** | 66% |
| 3,000 | 2,300 / **3,700** / 5,800 | 2,000 / **4,500** / 12,800 | 1,200 / **2,300** / 3,700 | 4 / 14 / **82%** | 63% |
| 10,000 | 1,900 / **3,100** / 5,100 | 1,600 / **3,800** / 11,100 | 1,200 / **2,300** / 3,700 | 10 / 22 / **68%** | 61% |

At 500 t a year the asteroid's $5,200 is tugs 2,000, imported iodine 1,100, development 900, plant 700, operations 200. The Moon's $6,800 is plant 5,100, development 1,100,
landers 250. The lander burns so much that 3.4 t is mined for each tonne delivered.

**How much water does the plan need?**

| Use | t a year | Where |
|---|---|---|
| Phase 0 as planned (no crew, iodine tugs, no LOX/LH2) | **0** | SEL1 |
| Water pilot, bom-0-6, only at a C-type target | 10–30 | asteroid; a test, nobody uses the water |
| Make-up for a hydrogen loop, one design, not chosen | 1–20 | asteroid |
| Option W-2, not funded | 100–300 | asteroid |
| Tugs that fly on water, desk study by one model | 3,000–15,000 | mostly asteroid |
| Phase 1 and 2 consensus documents | none stated | – |

**Water used at the asteroid** (no tug charged; Earth water rides out in empty tugs): made there is cheaper in 4% of draws at 20 t a year, 61% at 100, 85% at 300, 99% at 3,000. With
launch at $200–900 per kg it is 8% at 300 and 65% at 3,000; with heavy mining gear 53% at 300.

## 3. What decides it

Rank correlation at 500 t a year.

- **Asteroid against Moon:** ice in the lunar ground +0.55 (**measured at one place only**), plant mass per tonne of rock –0.46 (range from published studies that differ 30-fold), years
  per delivery +0.22, lander dry mass –0.20. The factor by which lunar gear may be heavier or lighter than asteroid gear counts –0.33 and is **assumed**.
- **Local against Earth:** launch price –0.69, plant mass per tonne of rock +0.33, interest +0.20.

| Ice in the lunar ground | 0.5% | 1% | 2% | 3% | 5.6% | 10% | 20% |
|---|---|---|---|---|---|---|---|
| Asteroid cheaper than Moon, 100 t a year | 100% | 97% | 89% | 78% | 56% | 33% | 14% |
| 500 t a year | 99% | 94% | 81% | 68% | 44% | 23% | 9% |
| 10,000 t a year | 98% | 89% | 71% | 56% | 31% | 13% | 4% |

**Break-even round trip**, counted as years per delivery, where the chance is even: 8 to 11 years with our range for lunar ice (0.5–10%), 4 to 7 with the LCROSS value. Draw by draw the
spread is wide: at 500 t a year P10 / P50 / P90 is 3 / 9 / 20.

**Break-even launch price.** Best local route against Earth is even at about $8,000 per kg to SEL1 at 500 t a year, $4,000 at 3,000 t, $3,000 at 10,000 t, and $40,000 at 20 t.

## 4. Attacks

| Reading, 500 t a year unless said | Asteroid below Moon | Earth cheapest | Earth cheapest at 10,000 t |
|---|---|---|---|
| Base | 71% | 97% | 68% |
| Launch at the plan's price, $1,800–4,700 | 65% | 90% | 47% |
| Cheap launch, $200–900 | 82% | 100% | 100% |
| Dear launch, $5,000–15,000 | 53% | **43%** | 17% |
| Lunar ice as neutrons see it, 0.28–0.54% | **99%** | 99% | 84% |
| Lunar ice as at LCROSS, 2.7–8.5% | 45% | 94% | 52% |
| Lunar ice in rich patches, 10–30% | **11%** | 82% | 24% |
| Bennu only / Ryugu only / 1989 UQ if wet | 75 / 73 / 82% | 97% | 58–71% |
| 4 years per delivery | 88% | 95% | 50% |
| Light / heavy mining gear | 47 / 93% | 92 / 100% | 42 / 93% |
| Tug flies home on asteroid water | 74% | 95% | 54% |
| Tug carries 600 t, legs solved again, without 1996 FG3 | 91% | 94% | 43% |
| Tugs come free from Phase 0 | 98% | 77% | 18% |
| Development paid by others | 66% | 89% | 66% |
| All space hardware at a third of the price | 62% | 85% | 29% |
| Tugs and landers at the plant's price per kg | 37% | 99% | 80% |
| 10 / 30 years of delivery | 75 / 70% | 99 / 96% | 74 / 66% |
| LCROSS ice, light gear, free development and 600 t tugs together | 39% | 47% | 14% |

- **Second bookkeeping.** The asteroid route written out as dated payments gives the same cost in 200 draws. That checks the discounting, not the inputs.
- **More draws, another seed:** no share moves by more than 0.3 points.
- **Thrust rule.** Our chain model for Phase 0 lets a heavier tug fly a solved leg if the thrust seems enough. Solved again, only 64% of the return legs it allows exist at 300 t, and 17% at 600 t,
  with a median 0.36 and 0.64 km/s more. We therefore use solved legs for heavy loads. Our first run, on the rule, had put the 600 t tug at the same trip time as the 225 t one.
- **Against the hand calculation.** By hand $5,800 at 500 t a year, model $5,200 (3,500–7,800). With the hand values and no learning the model gives $7,500: the hand sum missed that development is paid
  about eight years before the first delivery. Moon: "above $8,000", model 6,800, because learning and lighter gear pull it down. The order is the same.
- **Pilot price.** The smallest plant costs $100–400M, in line with $120–315M in bom-0-6, which was not used to set it.

## 5. Sources and assumptions

Every input with its range is in `INPUTS` in `water_supply_model.py`. Opened as full text on 25 December unless noted.

| Input | Value | Source |
|---|---|---|
| Water in hydrated asteroids | 4 / 7 / 12% | [Ryugu](https://faculty.epss.ucla.edu/~eyoung/reprints/Yokoyama_2022.pdf) 6.84 ± 0.34% H2O; [Bennu](https://arxiv.org/pdf/2404.12536) 0.90–0.93% hydrogen, about 6.7% water if the inorganic share is as in Ryugu (our step); [CM meteorites](https://arxiv.org/pdf/1710.06599) 5.5–13.9%, heated ones below 4%; [Ch asteroids](https://arxiv.org/pdf/1812.02285) 7% |
| Release temperature | 400–770 °C for the clays | [King et al.](https://arxiv.org/pdf/2102.07634) |
| Ice in lunar ground | 0.5 / 3 / 10% | [LCROSS](https://www.chem.uci.edu/~unicorn/old/H2A/handouts/PDFs/LCROSSPaper.pdf) 5.6 ± 2.9%, one crater; neutrons [0.28%](https://arxiv.org/pdf/2303.03911) on average in shadow (lower bound), at most [0.54%](https://science.nasa.gov/wp-content/uploads/2023/05/NuggetHydrogenAtTheLunarPoles20170210.pdf) if spread evenly over 1 m. Search listings only: about 30% in some surface pixels, in 3.5% of the cold traps (Li et al. 2018); no wide areas above 20–30% (ShadowCam 2026). **The middle, 3%, is our judgement** |
| Depth of the ice | up to 1.5 times the rock moved | dry layer of up to 40 cm: NASA fact sheet, search listing only. Effect on cost assumed |
| Heat needed | asteroid 6.5 (4.9–9.0), Moon 3.7 (2.6–6.0) kWh per kg of water | own heat balance; a [report](https://fsi.ucf.edu/wp-content/uploads/sites/4/2022/11/FInal-Report_Aqua-Factorem_v1.pdf) quotes 800 kW for 2,450 t a year, or 2.9, for the Moon |
| Plant mass and price, operations, spares | see code | [Metzger 2023](https://arxiv.org/pdf/2303.09011), Table A-1 and section 4.3; six studies |
| Lander | 450 s, 2.51 km/s | [Jones et al. 2019](https://ntrs.nasa.gov/api/citations/20200002704/downloads/20200002704.pdf) |
| Launch to SEL1 | $600 / 2,500 / 4,700 per kg | plan (bom-0-8); low orbit prices from `../earth-power-prices/SOURCES.md`, not opened again |
| Tug | 150–300 t, 38–70 t dry, $0.3–0.8B | plan (bom-0-4) |

**Assumed, and it matters:** the range of plant mass per tonne of rock is sourced, but using one range for both places is our choice; lander price per kg; loading and setting-up times; lander life; power mass in shadow.
Not opened: Kornuta et al. 2019 and Garenne et al. 2014 (servers refused); used second hand. 1996 FG3: Rivkin et al. 2013, search listing of the abstract.

## 6. Limits

- Targets differ in ways left out: spin, boulders, size. A dark asteroid may be dry: heated CM meteorites hold under 4%.
- Repeat trips assume that windows return after 6, 7 or 13 years, and do not repeat the Moon's position. A denser search for legs could find shorter waits, so the times are on the high side.
- The Moon's gravity is a flat charge. The full-gravity work on the other branch may change it.
- The lunar route has no electric tug from lunar orbit and no mass driver. Both would help the Moon.
- No route can fail as a whole. That would hurt the two local routes, and so strengthens the answer.

## 7. What it changes in the plan

- **Source of water: none for Phase 0; Earth if some is needed.** Keep "none chosen" between asteroid and Moon.
- **New triggers in place of "round trip under 5 years":**
  1. a named customer for 100 t a year or more **at the asteroid**: then rerun, extraction there may win;
  2. demand at SEL1 above about 3,000 t a year, or launch above about $8,000 per kg to SEL1: then a local source is worth a design;
  3. a drill or rover measures lunar ice in ground that can be mined: above 10% favours the Moon, below 2% the asteroid.
- **Bom-0-6 is a test of a technique, not a supply.** Its $120–315M cannot be defended by the water it makes: 20 t from Earth costs about $80M a year.
- **Phase 0 tugs wait too.** The same scheduling at the 58 metal targets of the five-year bet (rq-0-89; 49 with windows we could repeat): the best single cycle is 4.3 years (3.5–4.7), a tug in
  regular service delivers every **6.7 years** (5.0–9.0). Seven of 49 keep to five years. The chain model sizes the fleet on the best single cycle, so 24–25 tugs may be about 1.5 times too few.
  This rests on the stored legs, a thin sample of windows. It should be checked with a dense search before the bet moves.

**Proposed issues**
1. The Phase 0 fleet is sized on the best single cycle of each target, not on repeat trips (`bom-0-4`, rq-0-89).
2. The thrust rule in `phase0_chain_model.py` allows return legs with 300 t that do not exist when solved again (36% of them).

## Site updates needed

Searched in src, static/content and film: water, ice, round trip, 90%, 3,333, 4,845, 1,136, C-type, water-first, five-year, 24–25 tugs, val-011, CI-74. `film/`: none found. SITE-UPDATES.md: the
row of 24 December "fourteen posts … water source" stays right; no open row is touched.

| Where | Now | Should be | Kind |
|---|---|---|---|
| `src/content/research-questions/phase-2/rq-2-32-comparative-feedstock-economics-multi-source.md:39` | round-trip time and ore grade have to come first | both are in: Earth is cheapest at Phase 0 quantities, no choice between asteroid and Moon; table and triggers | edit |
| `src/content/research-questions/phase-0/rq-0-52-low-thrust-trajectories-cadence.md` | shortest cycle per target | add years per delivery in regular service: 6.0–6.6 for Bennu and Ryugu, 6.7 (5.0–9.0) for the metal targets | edit |
| `src/content/research-questions/phase-0/rq-0-89-tug-cycle-station-bet.md:34` | five-year cycles, 24–25 tugs | note: a tug in regular service waits for windows; fleet may be 1.5 times larger; to be checked | edit |
| `src/content/research-questions/phase-0/rq-0-55-water-ep-transport-closure.md` | open, no numbers | from about 300 t a year used at the asteroid, water made there is cheaper than water sent (85%) | edit |
| `src/content/research-questions/phase-0/rq-0-27-water-first-resource-strategy.md:38` | overtaken | add: at 10–30 t a year Earth water is cheapest in every draw | edit |
| `src/content/blog/research/asteroid-vs-lunar-water-extraction-comparison.md:19` | "What decides it is how long a tug takes there and back" | second correction: lunar ice share and mining gear decide more; Earth is cheapest up to about 3,000 t a year | dated correction in a post |
| `src/content/blog/research-resolutions/water-first-resource-extraction-strategy.md:19-77` | no notice; water first; "150-500C" frees bound water | overtaken; clays give up their water at 400–770 °C; Phase 0 water is cheapest from Earth | dated correction in a post |
| `src/content/blog/research/alternative-material-sources-beyond-asteroid-isru.md:61` | $1,136 per kg for asteroid water | that is one paper's figure; ours is $23,000 at 20 t and $3,100 at 10,000 t a year | dated correction in a post |
| `src/content/validations/index.yaml:260` (val-011) | unvalidated, recheck of 24 December | add val-011-4: with trips, grade and Earth supply included 47–80% by demand, 5–99% by reading | edit |
| `src/lib/services/trl-assessment-legacy.ts:122` | Bennu "10%+ water" | 0.90–0.93% hydrogen, about 6.7% water; the text is a dated record | notice |
| `src/lib/explore/CONSENSUS-ISSUES.md:571` (CI-74) | open | resolved by this study for our model; Paper 05 itself is A-043 | edit |
| `src/lib/explore/CONSENSUS-ISSUES.md:546` (CI-66) | $3,333 per kg for asteroid water | asteroid water at SEL1 costs $3,100–5,200 at 500–10,000 t a year; the contradiction stands | edit |
| `src/content/publications/index.yaml` (Paper 05) | no choice between asteroid and Moon | add: with Earth supply included, Earth is cheapest up to thousands of tonnes a year | notice |

## Reproduce

In `publications/scripts`:

    python run_water_legs.py               # 2 minutes, two processes; legs of seven targets
    python run_water_legs.py --load=300    # 80 seconds
    python run_water_legs.py --load=600    # 50 seconds
    python run_water_supply.py             # about a minute; writes results.json
    pytest tests/test_water_supply.py

The Paper 05 model and its recheck are unchanged; `run_water_recheck.py` still gives the stored results.
