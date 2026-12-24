# Response to the outside audit of 23 December 2026

The audit covers commit f3ffa96 and the emitter branch f3e5810, which has since been merged. It was written by language
models from one vendor; no human expert was involved, as it says itself. We had the report, not its "audit folder" with
the V-numbers, so claims that rest only on that folder are marked "not checked".

## Short summary

- **The audit is mostly right.** Every point we could test held at least in part. None was plainly wrong; four needed
  other numbers.
- **The worst points were not on our radar.** Sample content shown as fact, outside reviews that never took place, a page
  of saved account details, session recording without notice, unsupported tables, and the missing comparison with
  geostationary arrays. Our own checks looked at the engineering files and never at the public claims.
- **What was on the radar** was mostly the technical detail: the view of Earth from the shaded side, relays and ground
  stations missing from Phase 2, collector size, Phase 3 thrust and costs, asteroid types.
- **The comparison confirms the audit and goes further.** With heat and all losses counted, arrays in geostationary
  orbit deliver about three times as much per square metre of film as the swarm. This is now rq-2-37 and finding 0
  of the plan.
- **Fixed on this branch:** the public claims, privacy, headline cost, wrong model costs, seeding fault and notices on
  unsupported or overtaken answers. The rest has an action (A-023 to A-033).

The owner's answers of 23 December are in `DECISIONS.md` (D-07 to D-09).

"Radar" says whether the project had logged the point before the audit. "Check" is our own verification.

## Do this first

| Point | Check | Radar | What we do |
|---|---|---|---|
| 1. Records of funding, volunteers, reviews, experiments | Confirmed: the owner says there are none (D-07) | no | Fixed (A-021) |
| 2. Two saved chat pages with account details | Confirmed: name, work email, identifiers, IP address in `static/content/existing-html/`; nothing linked to them | no | Removed. The git history was rewritten without them on 2026-12-24; old copies on GitHub's side need a request by the owner (A-035). The PDF beside them has no personal data and no links; it stays until research files move |
| 3. Session recording at 100% | Confirmed: `src/lib/services/mixpanel.ts` | no | Off. Privacy text on the About page; `MIXPANEL_TRACKING.md` corrected |
| 4. Phase 1 model costs | Confirmed: `static/content/llm-opinions/phase-1/` says $94.8B and $27B. The "$65B consensus" beside them had no source either | no | Fixed in `src/lib/services/llm-content.ts`; that consensus figure is gone |
| 5. Rule on two falsifiers | See section 6 | partly | A-026, A-008 |

## 1. Public claims without a record

| Point | Check | Radar | What we do |
|---|---|---|---|
| $21.25K from 127 contributors | Confirmed: "Sample campaigns" in the page code | no | Funding page, components and type removed |
| 12 of 21 validation entries are samples | Confirmed: commit c2508a2 | no | Twelve removed; seven claims lowered (six to unvalidated, one to partially validated), each with a dated note |
| Three "experimental" results | Confirmed: rq-0-16, rq-1-4, rq-1-9 | no | Partial answers and what was drawn from them removed, with a note |
| Six experiments funded or running | Confirmed: no award in `experiments.yaml` | no | All ten are "proposed", without a partner. The organisations page says nobody has been contacted |
| "Peer-reviewed", "3/3 Accept" | Confirmed: the review summary has two accepts and one minor revision. A newer model later asked for a major revision of the same version | no | Dated corrections on the posts; the publications page says reviewed by AI models |
| 23 volunteers; "domain experts review all output" | Confirmed: no record | no | Replaced on the home and About pages; correction on the post |

## 2. Privacy

| Point | Check | Radar | What we do |
|---|---|---|---|
| Chat pages; recording without notice | Confirmed, see above | no | Fixed. Whether past recording broke a law is not settled here either |

## 3. Power for Earth

| Point | Check | Radar | What we do |
|---|---|---|---|
| Never compared with geostationary arrays | Confirmed | no. Ground solar was raised once and not worked out | First pass done: rq-2-37, A-022 |
| Break-even 49% (tracking) and 29% (fixed) before heat | Confirmed: we get 49% and 27% (26–28). With heat 59% and 33% | no | In rq-2-37 |
| Project's laser step 26%, best 43% | Partly: right for main. With the merged emitter it is 19% (15–24), best 35% | no | In rq-2-37 |
| 0.64, 0.73 and 1.22 TW | Partly: same order, wider gap. Per m² of film the swarm gives 0.58 of fixed and 0.32 of tracking arrays, with heat | no | In rq-2-37 |
| Swarm 1.3–2.5 times heavier | Confirmed for the branch: 2.5 times (2.0–3.3) | no | In rq-2-37 |
| Ground solar $6.1/W, Phase 2 $5.6/W | Partly: the $6.1 is confirmed from public reports. On equal terms, with replacement parts of the link counted, the swarm is $10.5 (7.4–16) | no | In rq-2-37 |
| More demand does not help | Confirmed: same transmitters in the same ring | no | In rq-2-37 |
| Better lasers, or a closer orbit with heat-proof cells, would change it | Partly: they close the gap per m² of film. On cost the swarm still loses, because relays and emitters set the price | no | Pass marks in rq-2-37 |

## 4. The power link

| Point | Check | Radar | What we do |
|---|---|---|---|
| Heat is missing | Confirmed: cells at 0.7 AU run at ~361 K and lose 12–23%. We get 0.2–0.4 TW with every loss | partly: emitter at 380 K was logged | CI-45, A-011, A-025 |
| Most of the ring cannot see Earth | Confirmed, 25% | **yes**, CI-42 and rq-2-36 | Already in work |
| Beam safety and misuse | Confirmed as a gap. We get 40–280 kW/m² on 4–6.5 km; the audit's 300 on 3.8 km is the upper end | no, only the microwave limit | CI-47, A-016 |
| Factories must copy themselves, nothing develops it | Confirmed: our model never reaches 100 GW without it | no | CI-48, A-005 |

### Conditions for the emitter branch (already merged)

| Point | Check | Radar | What we do |
|---|---|---|---|
| 1. Every tile must steer over several milliradians | Confirmed: the sheet tilts by 4 mrad (2–12), a tile's beam is 0.02 mrad wide | no | Note in rq-2-36; A-025 |
| 2. The collector hides the sheet half the time | Confirmed: 49% at 87 m behind the film; 13% at 500 m; none beside it | no | CI-46. Mounting stated in rq-2-36: beside the collector |
| 3. Two missing loss stages; 7%, not 10% | Confirmed: 7.2% with NASA's values | no | CI-45; notes in rq-2-36 and rq-2-23 |
| 4. $5.9T provisional beside every total | Confirmed | partly, D-06 marks the items | Shown beside each phase cost and in the plan |

## 5. Results that do not match their source

| Point | Check | Radar | What we do |
|---|---|---|---|
| 8 of 10 answers in one commit | Confirmed, and it is nine: rq-1-2, 1-6, 1-19, 1-24, 1-36, 1-37, 1-39, 2-7, 2-17. Some runs were reduced in size | no | Notice, status back to investigating, CI-51, A-024 |
| 350,000–620,000 depots, not 250–400 | Confirmed: 348,000 and 620,000 | no | Same; figure removed from the BOM text |
| 2 km spacing unsupported | Confirmed. The simulator does not steer, so 2 km is not shown unsafe either | no | Same |
| Seeding fault | Confirmed: first draws span 3.8% of the range | no | Fixed with a test, `src/lib/services/simulation-core/seeded-random.ts`. Older browser numbers predate it |
| Census of 46 and 19 result sets | Not checked; needs the audit folder | no | A-024 covers the batch we could test |
| 34 "answered" questions, nine do not hold | Partly checked. Seven Phase 0 answers were overtaken by October decisions | partly: rq-0-14 had a notice | Notices on seven more. 25 stay answered |

## 6. Phase 0

| Point | Check | Radar | What we do |
|---|---|---|---|
| Falsifier of D-02 met by three technologies | Confirmed, and we count four: excavation, containment, bulk solids and site power (T04, T08, T19, T15) | no | CI-50, A-026 |
| 20-target test needs metal-plausible asteroids | Confirmed that the count takes any type. The 3 and 15 of 27 were not recounted | **partly**: rq-0-52 says types are the gap | A-008 |
| Costly 0A work does not wait for cheap studies | Confirmed: no gate orders it | no | CI-53, A-012 |

## 7. Phase 1

| Point | Check | Radar | What we do |
|---|---|---|---|
| No collector size | Confirmed | **yes**, CI-10 and P1-F06 | A-004 |
| 3.7 times the sunlight | Confirmed: 5 MW from 1,000 m² at 1 AU | no | CI-43, P1-F07, A-004 |
| $100M price before any design | Confirmed: 63% of the $158B | partly, CI-10 | A-004. The price stays until the panel sets one |

## 8. The $9.59T headline

| Point | Check | Radar | What we do |
|---|---|---|---|
| Do not quote it | Confirmed. With the provisional items the site had come to show an even larger sum | no | All-phase total removed. Phase 0 with its range; later phases are placeholders on their own pages |
| 72% has no quantity-times-price basis | Partly: we count more. Every Phase 2 and 3 item is a "capacity model" without unit prices | partly, CI-09 | Same |
| $5.2T of relays and ground stations left out | Already fixed: D-06, now $5.9T | **yes**, CI-33 | Done before the audit |
| Earth-made parts for 1,300 factories | Confirmed: ~195,000 t, $0.2–2T | no | CI-49, A-005, A-015 |
| Phase 3a priced on a 0.1 kg tile | Partly: the price does not fit a 35–45 kg tile. We did not trace the 0.1 kg | **yes**, CI-09 | A-006 |

## 9. Papers

We checked only Paper 02 and the acceptance claim of Paper 01. All five stay drafts, and none goes out before its check.

| Point | Check | Radar | What we do |
|---|---|---|---|
| 01: 85% falls to 54% and 26% | Not checked | no | Notice on rq-1-12; A-029 |
| 02: "NS-3" curve is a formula | Confirmed: no output, no installation on this machine | no | Run for real on 2026-12-24: design point holds, three other figures did not; A-030 done, A-034 |
| 03: vote counts | Not checked | no | A-031 |
| 04: sources | Not checked | no | A-032 |
| 05: 90.4% falls to 62% and 28% | Not checked | no | A-033 |

## 10. Phase 3

| Point | Check | Radar | What we do |
|---|---|---|---|
| Acceleration 660 times too high | Confirmed: 10⁻⁹ against 1.5 × 10⁻¹² m/s² | **yes**, CI-01 | A-006 |
| Lifting power 4 × 10⁷ times the shortfall | Not checked | partly, CI-24 | A-006 |
| Copying simulated with 50 t, design 50,000 t | Confirmed: `self-replication/monte-carlo.ts` | no | CI-52, A-006 |
| Present Phase 3 apart | Agreed | partly | Labelled speculative. Its figures stay on its own pages as placeholders |

## 11. Agreement and people

| Point | Check | Radar | What we do |
|---|---|---|---|
| Ties in 16 of 23 rounds | Not checked | no | A-031 |
| "All models agree" lines without support | Confirmed for Phase 1: two agreements contradicted or absent in a model's file | no | Those lines removed |
| Depends on one person | Confirmed: all commits on main carry one contributor's names | no | A-027; a second administrator is for the owner to find |
| No server tests, no release | Confirmed: no workflow, no tag | no | A-027 |
| One citation in eight fails | Not checked; needs the audit folder | no | A-028 |

## The audit's plan

| Step | Our position |
|---|---|
| Day 1 and week 1 | Done here, except marking the papers "do not cite", which happens in the other repository |
| Weeks 2–5: one comparison, checked by an outside engineer | First pass done; sources and the engineer are A-023 |
| "Earth delivery continues only if the swarm wins" | Not taken over. The owner has set the purpose (D-09), so the question is which route, not whether |
| Fix one collector, then material demand | A-004, then A-013 |
| Emitter design only if the comparison passes | Agreed: A-025 stays last |
| By day 90: tests, release, second administrator | A-027 |
| Make the open planning method the product | Not taken over; it would change the purpose in D-09 |
