# Tugs in regular service: how often does one deliver? (A-046)

Questions: rq-0-52, rq-0-89. Issues CI-89, CI-90. Item bom-0-4. Screening model. Follows `../water-trips/SUMMARY.md`.

## Design (written 2026-12-26, before the model code)

**Decision it informs.** Whether the Phase 0 fleet stays at 24-25 tugs with five-year cycles, one station and one asteroid at a time.

**What would change the plan.** More than six years per delivery under the best policy: the fleet grows by about half, or targets are
served in turn. Or a dense search that comes back near 4.3 years: then the doubt is withdrawn.

**Quantities.** (1) Years per delivery of one tug over 30 years, from legs solved on a dense grid of real dates. (2) Fleet for the
Phase 0 rate of 1,000-1,300 t a year, with the plan's reserve. (3) Time of the first delivery and tonnes delivered in runs of 6.25, 10 and 20 years.
(4) Cost, from the prices already in `phase0_chain_model.py`.

**Equal terms.** One payload (225 t), one tug (1.5 MW, 2,500 s, 54 t dry), 60 days at the asteroid, no time at the node, 5 km/s per leg: the terms of the
chain model. The time for unloading and the 135 m/s for the Moon's gravity are added to every option or to none. An interval is counted from
delivery to delivery, the first delivery separately. The best single cycle is taken from the same dense legs as the schedule.

**Targets.** The ten that the plan itself ranks best: they close from the most station places, then have the shortest cycle, and are not known to lack
metal. All 58 targets of the five-year bet get a cheaper search, to see whether another ten would do better in regular service.

**Schedules.** With one tug the state is only where it is and when, and waiting is allowed, so arriving earlier is never worse. The earliest return
is then the best schedule for one target; dynamic programming over all leg dates must give the same count, and does the choice between
targets. "Greedy" means: take the next leg that leaves.

**Left out.** Failures during a leg, the Moon's gravity in full, the direct solve of each node leg (both lengthen the wait); Earth flybys, tugs with other thrust,
arrival at a fast flyby instead of a rendezvous (would shorten it).

**Hand calculation.**

- *Windows.* A target with period P years meets the Earth in the same relative place every S = 1/|1 - 1/P| years. Seven of the ten have S of 2.5 to 3.6
  years, one 4.6 (2011 CG2), two above 6 (Apophis 7.8, 2000 EA14 6.5).
- *A round trip of 4.3 years does not fit in one S of 3.* The tug misses the next window and takes the one after: 2 S = 5.1 to 7.3 years. With S = 4.6 it fits:
  one delivery every 4.6 years. With S of 8 the windows are wide but rare: two trips in 8 years at best, one at worst.
- *So expect* 5 to 7 years for one target, with 2 S as the rule, and a dense search changes this only where the grid missed a leg that makes
  the trip shorter than one S.
- *Two or more targets.* The wait at the node goes away, the wait at the asteroid does not. Expect about the single cycle, 4 to 4.5 years.
- *Fleet.* 1,150 t a year / 225 t = 5.1 loads a year. At 4.4 years: 22.5, so 23 + 2 = 25 tugs. At 6.2 years: 32 + 2 = 34. At 6.7: 35 + 2 = 37.
- *A short run.* In 6.25 years, with 1-2 years to start the plant and about 2 years for the way home, only 2.7 years of product arrive: 14 loads.
  No tug needs a second trip for that. The longer interval should therefore hardly matter in a 6.25-year run, and fully in 10 and 20 years.

---

*Written after the runs. The design above is unchanged. One input was wrong: Apophis passes the Earth on 13 April 2029 and leaves on another orbit, 1.103 instead of 0.922 AU
([JPL Horizons](https://ssd.jpl.nasa.gov/api/horizons.api), osculating elements, retrieved 2026-12-26). All dense legs here fly the later orbit; its synodic period is 7.3 years, not 7.8.*

## 1. Short answer

**The doubt is right, but smaller than feared, and it goes away with another choice of asteroid.** Terms of the archived bet: one station, 225 t, 5 km/s per leg, 60 days at the asteroid.

| One station, 20-year run | Years per delivery | Fleet, 2 in reserve | Phase 0B cost | Per kg | Against Earth supply |
|---|---|---|---|---|---|
| Chain model as archived: best single cycle | 4.4 | 24 | $145.8B | $7,780 | 1.84× |
| Any of the plan's ten best asteroids | **5.7 (4.4–6.7)** | **31 (24–37)** | $158.7B | $9,200 | 2.18× |
| One of three chosen for their windows | **4.5 (4.2–5.0)** | **25 (22–29)** | $147.3B | $8,300 | 1.96× |
| Tugs free to choose between two such asteroids | 3.8 (3.6–4.0) | 23 (21–26) | $142.0B + second site | $8,040 + | 1.89× + |

- The thin sample said 6.7 years. On dense dates the ten give 5.4 with the best place for every leg, 5.7 with one station.
- **More dates do not help an asteroid with short intervals.** Halving the step from 10 to 5 days moves three test asteroids by 0.0, 0.0 and 0.2 years.
- **The plan needs a rule more than it needs tugs:** rank asteroids by years per delivery in regular service. Then 24–25 tugs stand. Without that rule, plan for 31.
- **The list gets shorter.** About 7 of the asteroids keep to five years per delivery from one station (estimate, section 7). The gate asks for 20.
- **Neither falsifier is met.** Not over six years under the best policy; not back at 4.3 for the asteroids that the plan ranks today.

## 2. Hand calculation against result

Seven of the ten meet the Earth every 2.5–3.6 years. A round trip of 3.6–4.3 years does not fit in that, so the tug takes the second window. Expected 5.1–7.3 years, found 5.2–6.7. The three with longer
intervals (4.6, 6.5 and 7.3 years) deliver every 4.0–4.6 years.

| Asteroid | Synodic period, y | Best single cycle | Thin sample | **Regular service** | +135 m/s per leg, 30 days unloading | The same, one station |
|---|---|---|---|---|---|---|
| 99942 Apophis | 7.31 | 2.63 | 4.74 | 4.0 (3.9–4.2) | 4.0 (4.0–4.2) | 4.3 (4.2–4.5) |
| 350523 (2000 EA14) | 6.54 | 2.65 | 6.95 | 4.3 (4.2–4.3) | 4.3 (4.2–4.3) | 4.9 (4.5–5.1) |
| 441304 | 2.54 | 3.57 | 5.0 | 5.2 (5.0–5.2) | 5.1 (5.0–5.1) | 5.5 (5.1–6.3) |
| 382875 | 3.08 | 3.64 | 6.01 | 6.2 (6.1–6.3) | 6.3 (6.2–6.3) | 6.3 (6.2–6.3) |
| 307564 | 2.65 | 3.63 | 5.33 | 5.3 (5.3–5.4) | 5.3 (5.3–5.4) | 5.7 (5.3–6.5) |
| 10302 | 3.29 | 4.24 | 6.67 | 6.4 (6.4–6.6) | 6.4 (6.4–6.6) | 6.5 (6.4–6.7) |
| 762379 (2011 CG2) | 4.59 | 2.98 | 8.79 | 4.6 (4.1–4.8) | 4.6 (4.6–4.8) | 5.3 (5.1–5.7) |
| 2015 XA352 | 3.33 | 4.27 | 6.67 | 6.7 (6.5–6.7) | 6.7 (6.5–6.7) | 6.7 (6.6–6.7) |
| 89136 | 2.73 | 3.56 | 8.0 | 5.5 (5.3–5.5) | 5.5 (5.3–5.5) | 5.8 (5.5–6.0) |
| 363305 | 3.64 | 4.24 | 7.0 | 5.8 (5.5–7.1) | 5.8 (5.5–7.1) | 7.1 (6.7–7.3) |
| 341843 | 15.75 | 2.52 | None | 4.5 (4.3–4.8) | 4.8 (4.8–5.2) | 6.5 (5.8–8.4) |
| 2006 YF | 7.01 | 2.94 | 6.96 | 4.7 (4.6–4.7) | 4.7 (4.6–4.9) | 6.3 (5.5–7.0) |
| 2025 VD24 | 7.86 | 2.38 | 7.84 | 4.2 (4.0–4.7) | 4.7 (4.6–4.8) | 4.8 (4.7–5.0) |
| 2016 UP41 | 9.07 | 3.05 | 8.92 | 4.7 (4.2–4.9) | 4.5 (4.3–4.9) | 5.7 (4.8–8.7) |
| 401954 | 2.98 | 3.26 | 6.0 | 4.4 (4.4–4.6) | 4.4 (4.4–4.6) | 5.5 (5.0–5.9) |

First ten: the plan's ranking. Last five: best of the rest in a quick search. Median (P10–P90) over 25 or more starting dates in 2033–2045; one station: over random draws of legs, see section 5.
**The rule has an exception:** 401954 has a synodic period of 3.0 years and still delivers every 4.4. Rank on the computed schedule, not on the period.

## 3. Schedules

- **Exact against simple.** For one asteroid "take the earliest return" gives as many deliveries as dynamic programming over all dates, for all targets and starts tried. "Take the next leg that leaves"
  costs 0–1.2 years per delivery (a good asteroid loses most) and 2 of 8 deliveries in 30 years when tugs may choose.
- **Two or more asteroids.** Pairs from the ten: 4.6 years (3.9–5.4), 62% of the pairs below five. Triples: 4.3 (3.8–5.1). Best pair, Apophis and 350523: 3.6 (3.5–3.8). All ten open: 3.5. Taking turns is about as good as free choice for the best pair (3.74 against 3.64 years).
- **Waiting.** Under the best schedule the tug waits at the node (0.5–2.2 years a round) and only 0.2–0.8 at the asteroid. Waiting at one or the other does not change the interval; at the node a tug can be repaired and refuelled.
- **Velocity cap.** From 5.0 to 5.75 km/s shortens the median of the ten from 5.38 to 5.29 years: not worth it. At 4.0 km/s it is 5.46, with a fifth less propellant. At 3.5 it is 6.7 and two asteroids drop out.
- **Payload.** 150 or 300 t instead of 225 t: 382875 stays at 6.1, 350523 at 4.3–4.6, 762379 goes from 4.4 to 4.9 at 300 t. Windows, not thrust, set the pace, so a larger load pays directly.

## 4. Fleet and first deliveries

A 6.25-year run is another case. Product must be on its way about 2 years before the end, so only 10–14 loads come home.

| One station | 6.25 years | 10 years | 20 years |
|---|---|---|---|
| Tugs that carry off all output, any of the ten | 10 (3–16) | 24 (18–30) | 29 (22–35) |
| Same, chosen for windows | 12 (5–17) | 20 (14–29) | 23 (20–27) |
| Delivered, kt: archived / any / chosen | 2.97 / 2.17 / 2.72 | 7.29 / 6.14 / 6.70 | 18.8 / 17.3 / 17.8 |
| Dollars per kg: archived / any / chosen | 25,300 / 27,400 / 23,200 | 12,100 / 15,000 / 13,000 | 7,780 / 9,200 / 8,300 |
| First delivery, years after the start of operations | 4.4 (3.3–5.7) any, 4.0 (3.0–5.2) chosen | | |

Working tugs, without the reserve of two. Losses and replacement as in the chain model. The archived model buys 24 tugs for a 6.25-year run; about half can bring anything home in that time. The parts list has 14 tugs
(10–18): right for a short run, 40% too few for a steady 1,150 t a year.

**A second mining site** saves $2–5B over 20 years against one well-chosen asteroid, and $14–17B against a randomly chosen one of the ten. Its own cost is not in the figures. It pays only below that price, so choose better first.

## 5. Attacks

| Attack | Outcome |
|---|---|
| Date step 20, 10, 5 days | 382875: 6.21, 6.22, 6.21 years. 350523: 4.30, 4.31, 4.31. 762379: 4.68, 4.60, 4.38, so its value may still fall a little. Best single cycles move by 0.07 at most |
| Flight times every 10 instead of 20 days | 382875: no change. 762379: 4.68 to 4.40 on the 20-day grid |
| Five ways past the Moon instead of three | no change for 382875 and 762379 |
| Orbits in 2048 instead of today's (planets pull; by 2066 the two-body position is off by 0.01–0.7 AU) | 382875: no change. 762379: 4.68 to 4.39. Departure dates shift, the pace does not get worse |
| Station at one place, not the best place for every leg | median asteroid 5.4 to 5.5 years, all draws together 5.7, fleet 29 to 31. Hits asteroids outside the ten hardest: 341843 goes from 4.5 to 5.8 |
| Moon's gravity (+135 m/s per leg, median of the unfinished full run) and 30 days unloading | one station: 5.7 stays, fleet 31; chosen 4.7 years, 26 tugs |
| Work at the asteroid 120 or 180 days instead of 60 | short intervals: none (the tug waits anyway). 350523 +0.2 and +0.7, 762379 +0.4 and +0.7 |
| Do without Apophis | best pair from the ten 4.2 instead of 3.6 years; with 2025 VD24, one-station pair 3.8, 24 tugs |
| Other setting where the old number wins | a run of 6.25 years: no tug needs a second trip |

**Weakest link: "one station".** The legs are not solved from the node one by one. They are thinned with what the direct solve of rq-0-52 found (33% of outbound and 40% of return legs exist at a given place, those that deliver only part cost a median 0.5 km/s extra). That treats the losses as independent of date. A run of bad months in a row would lengthen the wait further.

## 6. The thrust rule (CI-90)

`phase0_chain_model.py` has an option `thrust_rule='loss'`: a heavier tug pays extra velocity, Δv ∝ 1 + f^2.5 with f the share of the time the engine runs, and no leg above f = 0.95. Each draw flies legs
that its own payload allows. Default stays `'ratio'`; a test reproduces the archived bet exactly.

| Legs that the rule allows and that exist within 5 km/s | Old rule | New rule |
|---|---|---|
| Fitted: three metal targets, heavier loads | 76% | 82% |
| Independent: water targets, 300 t | 66% | **81%** |
| Independent: water targets, 600 t | 42% | **66%** |

It misses 15% of the real legs there. **Effect on the bet: small.** Targets 32 to 30, cycle and fleet unchanged (4.4 years, 24 tugs), import ratio 0.453 to 0.446, cost per kg –1%. Do not use either rule at 600 t.

## 7. How many asteroids are left

The bet asks for 20 asteroids and counted them on the best single cycle (24–27 with one station). Counted on regular service there are far fewer. **This is an estimate:** a quick impulsive search of all 58, corrected
by what the 15 dense ones show (+0.75 year, 0.0 to 1.5), then multiplied by the share of station places from which each closes. 54 are not known to lack metal.

| Years per delivery, at most | Best place for every leg | One station |
|---|---|---|
| 5.0 | 12 | about 7 |
| 5.5 | 15 | about 10 |
| 6.0 | 28 | about 15 |
| no limit | 54 | about 28 |

So "five-year cycle" and "20 asteroids" hold together only for single trips. Eight asteroids stay under five years and close from half or more of the places: Apophis, 350523, 762379, 341843, 2006 YF, 2025 VD24,
2016 UP41, 401954. Synodic period above 4.3 years: 4.7 years per delivery (4.2–6.9). Below: 6.2 (5.2–7.4).

## 8. What decides it, and what is assumed

- **Decides:** which asteroid (4.2–6.7 years); one station or free place (+0.3); length of the run.
- **Assumed:** 60 days at the asteroid, no time at the node (30 days tested), 225 t, 1.5 MW at 2,500 s and 60%, 5 km/s, two reserve tugs, 135 m/s for the Moon.
- **Not known:** whether the best ones contain metal. 350523 and 2025 VD24 have no spectral class; Apophis is type Sq, stony with little metal. **A good window does not make a mine.**

**Limits.** Two-body legs, not flight trajectories. No failures under way. No Earth flybys, which could help. Dates 2030–2066 cover 5 to 14 repeat periods of the ten and 2.3 of the slowest extra one (341843, 15.8 years).
Prices are those of the chain model and carry its spread. Schedule results repeated by a second method in the same code base; not independent.

## 9. Bet and trigger

**Bet:** five years, one station, 24–25 tugs stands, **if the asteroid is chosen on years per delivery**. **Revisit when** the chosen asteroid needs more than five years per delivery on directly solved legs from the real station, or surveys
leave no metal-bearing asteroid under five years. Then buy 31 tugs or open a second site.

**Changes in the plan:** the gate for the target asks "at most five years per delivery in regular service" beside "cycle of five years"; keep "20 asteroids" for single trips, and add "three surveyed asteroids with metal at five years or less in service" (three is our proposal: two sites and a spare);
drop "about 1.5 times too few"; tug count depends on the run: 12–14 for 6.25 years, 24–25 for a steady rate.

**Proposed issues.** (1) Apophis is on its orbit from before 2029 in the rq-0-52 screens and leg files; every leg to it leaves after 2030. (2) The parts list has 14 tugs, a steady 1,150 t a year needs 24 or more.
(3) The gate of 20 asteroids and the five-year limit do not hold together in regular service (section 7).
(4) CI-89 can close with this result, CI-90 with the new option.

**Hand over.** *A-050*: the site's 4.3 years and fleet. *A-048*: first delivery 4.0–4.4 years after operations start. *A-015*: output waits for the window at the asteroid, so storage is needed there (up to one window, 2.5–7 years, unless tugs wait ready). *A-049*: tug wear per year falls,
because tugs wait 0.5–2 years a round. *Water study*: its metal-target 6.7 years is replaced; Bennu and Ryugu still rest on thin samples.

## 10. Site updates needed

File paths from the site repository, commit 516bc5f. `SITE-UPDATES.md` has no row on this subject: none confirmed, none changed.

| file:line | Says now | Should say | Kind |
|---|---|---|---|
| `src/content/research-questions/phase-0/rq-0-89-tug-cycle-station-bet.md:26` | to be checked: 6.7 years, 1.5 times larger | checked: 5.7 years (4.4–6.7) for the ten, 31 tugs; 4.5 and 25 if chosen for windows | edit |
| same, `:36` | 24–25 tugs | 24–25 if the asteroid is chosen on years per delivery, else 31 (24–37) | edit |
| same, "Revisit when" | dense search confirms more than six years | the trigger in section 9 | edit |
| `…/rq-0-52-low-thrust-trajectories-cadence.md:479` | 6.7 years (5.0–9.0), a dense search may shorten it | dense search: 5.4 (4.3–6.5), one station 5.7 | edit |
| same, `:105` | Apophis closes with a flyby | dated note: elements from before April 2029; on the later orbit it still closes, 2.6 years | edit |
| `…/rq-0-61-phase-0b-cost-vs-earth-supply.md:116` and next steps 1–2 | repeat windows not enforced | done here; 20-year run 1.96–2.18× Earth instead of 1.84× | edit |
| same, `:174`, `:181` | 24–25 tugs, 6.0 / 2.86 / 1.84× | add: any of the ten 6.6 / 3.6 / 2.2×, chosen 5.6 / 3.1 / 2.0× | edit |
| `src/lib/explore/CONSENSUS-ISSUES.md:643-647` | CI-89 open, CI-90 open | both answered, with these numbers; add the three proposed issues | edit |
| same, `:348` | 24–25 tugs, 6.0× | one line pointing to this result | edit |
| `src/lib/explore/core/metrics.ts:118` | 71 t a year per tug (46–93) | 50 (45–54) for a chosen asteroid, 39 (34–52) for any of the ten; also the logistics lens and its test | simulator repair |
| `src/content/blog/announcements/phase-0-plan-in-the-3d-explorer.md:29` | the tug fleet, about 1 kt a year | 14 tugs carry about 0.7 kt a year | dated correction |
| `src/content/blog/research/fleet-size-vs-vehicle-capacity-findings.md:44-64` and the simulator behind it (`simulation/fleet-logistics/transit-calculator.ts`) | small loads fly faster and make more trips; 7 months out, 4 back; 15×150 t is best | windows set the pace; 150 t delivers no more often than 225 t on two of three asteroids and a round takes 4–7 years | dated correction and notice |
| `…/rq-0-19-*.md:79` | the same claim | the same note | edit |
| Film | no cycle or fleet number found | – | none |

Search terms: `tug`, `fleet`, `4.3`, `24–25`, `6.7`, `Apophis`, `99942`, `cycle`, `round trip`, in `src/`, `film/`, `static/content/bom-specs/phase-0` (specs left alone).

## 11. Reproduce

```bash
cd publications/scripts
python run_tug_legs.py            # 15 targets, about 1.7 hours of computing, one process; files that exist are skipped
python run_tug_legs.py --load=300 && python run_tug_legs.py --load=150 && python run_tug_legs.py --check && python run_tug_legs.py --orbit   # 1.1 hours
python run_tug_windows.py --screen   # 3 minutes, all 58 asteroids
python run_tug_windows.py            # 2.5 minutes, writes results.json
pytest tests/test_tug_windows.py tests/test_phase0_chain_model.py
```
