# Paper 03: do the printed votes and results match the archive? (A-031)

## Short answer

**No. Paper 03 (version M) should carry a warning on the site until it is revised.**

- The archive of the paper's 16 discussions holds **207 votes: 148 approve, 59 neutral, no rejection**. The paper prints 162
  votes with 13 rejections. (The register states this the wrong way round: 162/13 is the paper, 207/0 is the archive.)
- The 16 discussions took 23 rounds, 1.4 on average and 3 at most. The paper prints 36 rounds, 2.3 on average and 4 at most.
- **The conclusions were not written from all proposals.** The script gave the writing model only the winning proposal of each round.
  Ties went to Claude, so 13 of the 16 conclusions were written by Claude from Claude's text alone. The paper says "from the full deliberation record".
- No source was found for the printed figures. They already stood in the first draft of 14 February 2026 (site commit `fe00294`),
  eight days before the analysis script and its data were committed (`a0b3502`). That script gives 207 and 0, vote for vote as here.
- The baselines, ablation and similarity headlines fall too, each because of how the comparison was made. The repeated trials
  were overwritten by a later run, so their printed table cannot be reproduced.
- What survives: the description of the method, 14 of 16 discussions ending unanimously, own proposals approved about 90% of the
  time, and the small effect of the self-vote weight.

## Design, hand calculation, and what would change the plan

Each round has three voters and three proposals, so nine votes.

- 23 stored rounds x 9 = 207.
- The paper contradicts itself. 162 votes (54 proposals) are 18 rounds, but it also prints 36 rounds, which would be 324 votes.
- 16 discussions at 2.3 rounds are 37 rounds, not 18.

Plan-changing result, from the task: a printed result falls. That happened. No result was expected in advance in writing; this section was
completed after the count.

## The count

[VOTES.md](VOTES.md) lists every round, voter and candidate. [votes.csv](votes.csv) has one line per vote.

| Set | Discussions / rounds | Votes | Approve / neutral / reject | Own proposal approved | Other proposals approved | Round winners | Tied at the top |
|---|---|---|---|---|---|---|---|
| **The paper's 16** (7-9 Feb 2026) | 16 / 23 | **207** | **148 / 59 / 0** | 62 of 69 (90%) | 86 of 138 (62%) | Claude 19, Gemini 4, GPT 0 | 16 of 23 |
| Four of 18 March 2026 (before version M, not in it) | 4 / 6 | 54 | 37 / 15 / 2 | 16 of 18 | 21 of 36 | Claude 6 | 3 of 6 |
| Twelve of 17 October 2026 (other models and rules) | 12 / 12 | 108 | 59 / 34 / 15 | 23 of 36 | 36 of 72 | GPT 9, Claude 3 | 2 of 12 |
| Repeated trials (23-24 Feb 2026) | 20 / 30 | 270 | 181 / 86 / 3 | 81 of 90 | 100 of 180 | Claude 26, Gemini 3, GPT 1 | 10 of 30 |
| rq-0-14 as now on the site (trial 5 overwrote it) | 1 / 1 | 9 | 7 / 2 / 0 | 3 of 3 | 4 of 6 | Claude 1 | 0 |

The original rq-0-14 was read from site commit `7cd8832`.

**The winner of a round is mostly the order of a list.** In 16 of 23 rounds the vote rule could not separate the best proposals. The
script then takes the first in its list, which is Claude, then Gemini, then GPT. Without ties Claude wins 4 rounds and Gemini 3. With the list reversed,
GPT would have won 13, Gemini 6 and Claude 4. The paper says ties go to the previous winner; the code does not do that.

**That order reached the conclusions.** `scripts/run-discussion.js` (site repository) passed only the winner's text to the model that writes the
conclusion. This is so in the versions of 7 February (`4ef7a26`, `7cd8832`) and 19 March 2026 (`0375384`); since October the framework mode passes all
proposals and votes, the older mode still does not. The last round was tied in 11 of the 16 discussions. In 13 of 16 the
writer saw Claude's proposals only (not in rq-0-28, rq-1-24 and rq-1-42). The same holds for all four discussions of March. The texts agree with this: 18 of
these 20 conclusions never name Gemini or GPT. The script version at run time is inferred from commit dates.

## Verdicts

Lines are in `publications/drafts/03-multi-model-ai-consensus/03-multi-model-ai-consensus-m.tex`.

| Claim (line) | Verdict | What the archive gives | Where |
|---|---|---|---|
| 162 votes (281) | **wrong** | 207 | votes.csv |
| 13 rejections, 8% (281); Claude cast 6 (583) | **wrong** | 0 | votes.csv |
| 11 of 13 rejections were justified (281) | **no evidence** | there are none to review | |
| GPT the most generous voter (584) | **wrong** | approvals: Claude 90%, GPT 68%, Gemini 57% | results.json `counts.paper.by_voter` |
| Approval 72.2% (248) | holds with limits | 71.5% | `counts.paper` |
| Own proposals approved 89% (209, 281, 295) | holds | 89.9% | same |
| Others' proposals approved 68% (same) | **wrong** | 62.3% | same |
| Own and peer votes correlate, r = 0.72, p < 0.001, n = 54 (281, 295) | **wrong** | r = 0.13, p = 0.29, n = 69. Line 209 itself prints 0.13 | same |
| 2.3 rounds on average (246, 567), 36 rounds, 3-4 rounds for governance (253, 265) | **wrong** | 1.44; 23 rounds; ten discussions took 1, five took 2, one took 3 | `rounds.csv` |
| 14 of 16 unanimous, none at the limit (244, 253) | holds | same | same |
| The other two were governance topics (253) | **wrong** | rq-0-28 and rq-2-20, both economic | same |
| Self-vote weight changes 2-3 of 36 winners (314-318) | wrong numbers, conclusion holds | 0, 0, 0 and 1 of 23 | `counts.paper` |
| The conclusion is made "from the full deliberation record" (155) | **wrong** | from the winning proposal of each round; 13 of 16 from Claude's only | `conclusion_input`; `run-discussion.js` |
| Ties go to the previous winner (148) | **wrong** | first in the list | `scripts/run-discussion.js`, site repository |
| 4 of 48 Gemini ballots unreadable (8.3%), not pivotal (281) | **wrong** | 5 of 23 (22%), all in round 1. In 4 of the 6 longer discussions the failed ballot alone caused round 2 | `parse_failures` |
| 47 divergent topics, 12 confirmed, 38 of 47 agreement (326-365, 608) | **no evidence** | no topic list is archived, though line 351 says it is | searched both repositories |
| 14 of 20 later proposals adopted the winner's framework (600) | **no evidence** | there were 21 such proposals; no coding is stored | |
| Trials: winner stable 85%, range 60-100% (78, 534, 539) | holds with limits | 90% in round 1 and 85% in the last round, but on other questions than printed. Claude is always listed first | `trials` |
| Trials: ISRU cost least stable at 60% (539) | **wrong** in the stored run | ISRU cost 100%; propellant scope 60% | same |
| Trials: unanimous 95%, CV 0.39, within 1 round of the median (78, 541, 543, 639) | **wrong** in the stored run | 85%, 0.45, and one trial 2 rounds off | same |
| Baselines: 6% more key points, comparable structure (378, 391-393, 639) | **wrong** | 16 questions against 15. Every synthesis has exactly 6, 4 and 5 items, the upper limits of the prompt | `baselines` |
| Deliberation 14% fewer words (378) | holds with limits | 19% fewer on the same 15 questions | same |
| Self-refinement 93 / 62 / 77 / 19,204 (391-394) | **cannot be traced** | Claude 96/64/80/19,122; Gemini 90/60/75/17,747; GPT 96/64/80/18,203 | same |
| Synthesis at T = 0.3 (378) | **wrong** | stored runs say 0.7 | controlled-baselines |
| Aggregation gives 65 topics, 51 genuine (403) | holds with limits | the arithmetic holds. Claude judged these; one person judged the other 12 of 47. All six questions ended in one round, so nothing "persisted after convergence" | same |
| Hiding the winner: 2.0 to 2.5 rounds (430, 641) | numbers hold, **conclusion wrong** | Gemini failed in all four runs, so an ending in round 1 was impossible. Trials with visible winner average 1.5 | `ablation` |
| Hiding the winner: stability 85% to 75% (430, 641) | **wrong** | compares runs with each other on one side, and rounds within a run on the other | same |
| All six similarity measures fall (78, 441) | **wrong** | round 1 averages 16 questions, round 2 only 6. On the same six, the decision-sentence measure rises by 0.023 (-0.025 to +0.078) and headings by 0.002 | `similarity` |
| The winner keeps its own commitments more, 0.208 against 0.164 (78, 513) | holds with limits | reproduces, but how far losers keep theirs was not measured | |

## Problems by weight

1. **Most conclusions are one model's view, summarised by the same model.** This goes to the heart of the method. Change: say so, and write the conclusions again from all proposals before calling them consensus.
2. **The voting section has no data behind it.** Change: replace the numbers (list below) and drop the paragraph on rejections.
3. **Winners are an effect of list order** in 70% of rounds. This touches every statement on winners, including stability. Change: report ties as ties.
4. **The experiments do not support the anti-sycophancy reading.** Similarity falls only because other questions are averaged, and the ablation was longer for a mechanical reason. Change: remove both conclusions.
5. **The 47 topics cannot be checked.** Change: archive the list, or mark the figure as unsupported.
6. **The trials table belongs to a run that no longer exists.** Change: print the stored run.

## Corrections, ready to apply to a next version

| Line | Old text | New text | Why |
|---|---|---|---|
| 78, 639 | winner "stable across 85% of trials (range: 60-100%), convergence rounds vary within ±1 of the median, and termination conditions are reached unanimously in 95% of runs" | "the same model wins round 1 in 90% of trials (range 60-100%), although the order of the model list was not varied; 85% of runs end unanimously; round counts vary from 1 to 3" | stored run |
| 78 | "all metrics decrease across rounds ... consistent with genuine refinement though not definitive" | "no consistent change in similarity between rounds was found on the six questions with a second round" | unequal sets |
| 78, 641 | "removing winner visibility increases mean rounds from 2.0 to 2.5 and reduces winner stability from 85% to 75%, consistent with mild anchoring effects ..." | "a winner-hidden pilot on 4 questions was inconclusive: one of the three models failed in every run" | see above |
| 78, 326, 347, 365, 635 | "47 divergent topics ... 12 confirmed" and the shares built on them | archive the list first; until then add "(count by the author; the topic list is not archived)" | no evidence |
| 141 | "truncated to 1,000 words" | "truncated to 1,000 characters" | code; version N already has this |
| 148 | "persistent ties favor the prior-round winner" | "remaining ties go to the first model in a fixed list (Claude, Gemini, GPT); this decided 16 of 23 rounds" | code and count |
| 155 | "generates a structured conclusion from the full deliberation record" | "generates a structured conclusion from the winning proposal of each round; the other proposals and the votes were not passed on. In 13 of 16 discussions these were proposals by Claude only" | code |
| 209, 281, 295 | "68%" for peers | "62%" | count |
| 246, 567 | "2.3" | "1.4" | count |
| 248 | "72.2%" | "71.5%" | count |
| 253, 265 | "both involved governance topics ..." and the three patterns with 3-4 rounds | "Both were economic questions (rq-0-28, rq-2-20). Ten discussions ended after one round, five after two and one after three. In four of the six longer ones an unreadable ballot alone caused the second round, so domain effects cannot be read from these counts." | count |
| 281 | "Analysis of 162 individual votes ... non-pivotal." | "The 16 discussions hold 207 votes: 148 APPROVE, 59 NEUTRAL and no REJECT. Fifteen of the NEUTRAL votes stand for five unreadable Gemini ballots (22% of its ballots). Models approved their own proposals in 90% of cases and those of others in 62%. The two were not correlated (r = 0.13, p = 0.29, n = 69). Counting the own vote in full would change the winner in 1 of 23 rounds. Since nobody rejected anything, the votes separate proposals poorly." | count |
| 286, 295 and figures | captions with REJECT, 68%, r = 0.72 | redraw from votes.csv | count |
| 314-318 | 2/36, 2/36, 3/36 and the rest | 0/23, 0/23, 0/23, 1/23 (weights 0, 0.25, 0.75, 1) | count |
| 378, 391-394 | 6% more key points, 7% more actions, 14% fewer words, T = 0.3, self-refinement column | remove the item counts: "the prompt fixed the number of items, so they carry no information"; "19% fewer words on the same 15 questions"; T = 0.7; print the three self-refinement runs apart | see above |
| 403 | "This apparent paradox resolves ..." to the end | "The two shares are not comparable: different judges classified them, and all six questions ended after one round." | see above |
| 430-432 | the three findings | "Gemini failed in all four runs, so no run could end in round 1. The pilot says nothing about anchoring." | see above |
| 441-461, 465, 481 | "All six metrics decrease", table and interval | table on the same six questions, from results.json; the printed interval [-0.068, +0.006] is close to that of the technical parameters (-0.069 to +0.003), not of the decision sentences | see above |
| 531-543 | trial table and text | stored run: rounds 1.4, 1.6, 1.2, 1.8; round-1 stability 60, 100, 100, 100%; approvals 73.3, 70.0, 68.9, 64.4% (rq-0-14, rq-0-28, rq-1-24, rq-1-40) | overwritten |
| 583-584 | "cast the most REJECT votes (6 of 13, 46%), serving as the most critical evaluator"; "the most generous evaluator" | "approved 90% of proposals, the most generous evaluator"; "approved 68%"; Gemini 57% | count |
| 600 | "Of 20 Round 2+ proposals, 14 (70%) adopted ..." | remove, or archive the coding (there are 21) | no evidence |
| 657 | "divergent views for all 16 trade studies are available" | "votes and transcripts are available; the divergent-view records of these 16 are not" | not archived |

**Version N** (remote branch `origin/paper-03/decision-framework-extension`, `0fd5dfa`; seen, not touched) still prints 162, 85%, 95%, 75% and +25%. The corrections must go there too, or it
republishes the same errors.

## How it was attacked

- **Compared with the older data beside the paper** (another parser): 0 of 207 votes differ.
- **Compared with raw model replies:** the October ballots match, 36 of 36. No raw replies exist for February, so a wrong record made at that time would not show.
- **Rejections elsewhere?** "vote: REJECT" first enters the site repository on 19 March 2026, after the first draft, and never in the 16 discussions.
- **Other sets of discussions:** none existed when 162 and 13 were first printed. The March and October sets together also hold 162 votes, but with 17 rejections, and they are later.
- **Winners recomputed** with the rule: all 23 agree with the stored ones. In trial rq-0-14 no. 4 GPT won because Gemini's vote was counted twice; without the double, Claude and GPT tie.
- **Stray votes:** two votes name a model that was not taking part (rq-1-42 round 2, and trial rq-0-14 no. 1). They are left out and reported.

## Limits and what was not checked

- Whether the discussions' content is right, and whether the literature confirms the 12 topics.
- The paper's reference list (only Paper 04's was asked).
- The printed first run of the trials may have been real; it is lost.
- `deliberation_analysis.py` and `transcript_similarity.py` look for `src/content` in this repository, where it no longer is. Similarity was rerun on a patched copy outside the repository; the changed copy is not committed.
- `analyze_repeated_trials.py` overwrites `repeated_trials_table.tex` when run. It was restored.

## What it changes in the plan

The paper should not be submitted or cited as evidence that the method works.

It also touches the plan. The 20 discussions of February and March count as answered by three models, while 17 of their conclusions rest on
Claude's proposals alone. The proposals of the others are stored, so nothing is lost. Whether any decision would change was **not checked**.
The bet: treat these 17 as one model's opinion, and write a conclusion again from all three proposals when a decision still leans on it. Trigger: the first rewritten
conclusion that differs in its recommendation; then redo all. For new discussions: vary the list order, record ties as ties, pass every proposal on.

## Site updates needed

| Where (site repository) | Says now | Should say | Kind |
|---|---|---|---|
| `src/content/publications/index.yaml:24-30` (Paper 03) | no note | note: "Checked in December 2026: the printed vote counts do not match the archive, and most conclusions were written from one model's proposal. It needs a revision before anyone cites it." | notice |
| `src/content/blog/announcements/pre-outreach-preparation-complete.md:44,59` | baselines and ablation "strengthened" the paper; submit it "in its current form" | correction: the vote counts are wrong, and the baselines and ablation do not support their conclusions; not to be submitted | dated correction |
| `src/content/blog/announcements/multi-model-discussion-system.md:69` | "Tie-breaker: most APPROVE votes from other models" | add: all approvals count, the own one too; remaining ties go to the first model in the list, which decided 16 of the first 23 rounds | dated correction |
| same post, `:80` and `:134` | the winning model writes the conclusion "from synthesizing multiple viewpoints" | Claude wrote every conclusion, from the winning proposals only; in 17 of the first 20 discussions these were all Claude's | dated correction |
| question pages of the 20 discussions (rq-0-11, -14, -18, -26, -28, -29, -30, -47, -48; rq-1-11, -16, -21, -24, -33, -40, -42; rq-2-3, -8, -17, -20) | "conclusion" of a three-model discussion | one line on the page template: "Written from the winning proposal of each round, not from all three" (the record itself stays) | notice |
| `src/lib/types/discussion.ts:243` | same, in a comment | same | edit |
| `src/lib/explore/hud/ChamberPanel.svelte:43,65` and `scene/chamber/ChamberScene.svelte:126` | "winner" for every round | "tied, first listed" where the top score is shared | edit |

Proposed issue: `scripts/run-discussion.js:677-683` still passes only the winner outside framework mode, and breaks ties by list order.
Proposed issue: `rq-0-14` on the site shows repeated trial 5, not the original of February. Label or restore it.
SITE-UPDATES.md has no row on Paper 03; its done-row on the publications page covers Papers 01, 02 and 05 only.
Searched: `162 votes`, `207 votes`, `47 divergent`, `winner stability`, `14 of 16`, `2.3 rounds`, `self-vot`, `REJECT vote`, `Paper 03`, `winner`, `voting` in src, static/content, film and reconciliation.

## Reproduce

    python publications/scripts/paper03_recount.py --extract --site <site repository>   # reads the stored rounds
    python publications/scripts/paper03_recount.py                                      # from the CSVs, about 1 s
    cd publications/scripts && pytest tests/test_paper03_04_rechecks.py
