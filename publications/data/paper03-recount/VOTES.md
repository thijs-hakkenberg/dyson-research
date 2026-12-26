# Every vote, per round, voter and candidate

Made by `publications/scripts/paper03_recount.py`. A = approve, N = neutral, R = reject; `n` = neutral stored because the
voter's ballot could not be read. In each cell the voters are in the order Claude, Gemini, GPT; the vote for the
voter's own proposal is in brackets. Score: own vote counts half. **Bold** = stored winner; tie = the rule could not
separate the best, and the script took the first in its list.

## The 16 discussions of the paper (7-9 February 2026)

| Question | Trial | Round | Claude | Gemini | GPT | A / N / R | Own A | Tie | End votes (C, Ge, GPT) | Ending |
|---|---|---|---|---|---|---|---|---|---|---|
| rq-0-14 |  | 1 | **(A) A A = 5** | A (A) N = 4 | A A (A) = 5 | 8 / 1 / 0 | 3/3 | yes | stop stop stop | unanimous-conclude |
| rq-0-18 |  | 1 | **(A) A A = 5** | A (A) A = 5 | A N (A) = 4 | 8 / 1 / 0 | 3/3 | yes | stop stop stop | unanimous-conclude |
| rq-0-26 |  | 1 | **(A) A N = 4** | A (A) N = 4 | A N (A) = 4 | 6 / 3 / 0 | 3/3 | yes | stop stop stop | unanimous-conclude |
| rq-0-28 |  | 1 | **(A) n A = 4** | N (n) N = 2.5 | A n (A) = 4 | 4 / 5 / 0 | 2/3 | yes | go go stop |  |
| rq-0-28 |  | 2 | (A) A N = 4 | **A (A) A = 5** | A A (A) = 5 | 8 / 1 / 0 | 3/3 | yes | stop stop go |  |
| rq-0-28 |  | 3 | **(A) A N = 4** | A (A) N = 4 | A N (A) = 4 | 6 / 3 / 0 | 3/3 | yes | stop stop go | consecutive-conclude |
| rq-0-29 |  | 1 | **(A) A A = 5** | A (N) N = 3.5 | A A (A) = 5 | 7 / 2 / 0 | 2/3 | yes | stop stop stop | unanimous-conclude |
| rq-1-11 |  | 1 | **(A) A A = 5** | A (A) N = 4 | A N (A) = 4 | 7 / 2 / 0 | 3/3 |  | stop stop stop | unanimous-conclude |
| rq-1-16 |  | 1 | **(A) A A = 5** | A (A) A = 5 | A N (A) = 4 | 8 / 1 / 0 | 3/3 | yes | stop stop stop | unanimous-conclude |
| rq-1-21 |  | 1 | **(A) A A = 5** | A (A) N = 4 | A A (A) = 5 | 8 / 1 / 0 | 3/3 | yes | stop stop stop | unanimous-conclude |
| rq-1-24 |  | 1 | (A) n A = 4 | **A (n) A = 4.5** | A n (A) = 4 | 6 / 3 / 0 | 2/3 |  | stop go stop |  |
| rq-1-24 |  | 2 | (A) A N = 4 | **A (A) A = 5** | A N (A) = 4 | 7 / 2 / 0 | 3/3 |  | stop stop stop | unanimous-conclude |
| rq-1-33 |  | 1 | **(A) A A = 5** | A (A) N = 4 | A N (A) = 4 | 7 / 2 / 0 | 3/3 |  | stop stop stop | unanimous-conclude |
| rq-1-40 |  | 1 | **(A) n A = 4** | A (n) N = 3.5 | A n (A) = 4 | 5 / 4 / 0 | 2/3 | yes | stop go stop |  |
| rq-1-40 |  | 2 | **(A) A A = 5** | N (A) N = 3 | A A (A) = 5 | 7 / 2 / 0 | 3/3 | yes | stop stop stop | unanimous-conclude |
| rq-1-42 |  | 1 | (A) N N = 3 | **A (N) A = 4.5** | A N (A) = 4 | 5 / 4 / 0 | 2/3 |  | go go stop |  |
| rq-1-42 |  | 2 | **(A) A A = 5** | N (A) N = 3 | A A (A) = 5 | 7 / 2 / 0 | 3/3 | yes | stop stop stop | unanimous-conclude |
| rq-2-17 |  | 1 | **(A) n A = 4** | N (n) N = 2.5 | A n (A) = 4 | 4 / 5 / 0 | 2/3 | yes | stop go stop |  |
| rq-2-17 |  | 2 | **(A) A A = 5** | N (A) N = 3 | A N (A) = 4 | 6 / 3 / 0 | 3/3 |  | stop stop stop | unanimous-conclude |
| rq-2-20 |  | 1 | **(A) n A = 4** | A (n) N = 3.5 | A n (A) = 4 | 5 / 4 / 0 | 2/3 | yes | stop go stop |  |
| rq-2-20 |  | 2 | **(A) A N = 4** | N (A) N = 3 | A N (A) = 4 | 5 / 4 / 0 | 3/3 | yes | go stop stop | consecutive-conclude |
| rq-2-3 |  | 1 | **(A) A A = 5** | N (A) N = 3 | A N (A) = 4 | 6 / 3 / 0 | 3/3 |  | stop stop stop | unanimous-conclude |
| rq-2-8 |  | 1 | **(A) A A = 5** | A (A) A = 5 | A N (A) = 4 | 8 / 1 / 0 | 3/3 | yes | stop stop stop | unanimous-conclude |

## Rq-0-14 as it stands on the site now (repeated trial 5, 24 February 2026)

| Question | Trial | Round | Claude | Gemini | GPT | A / N / R | Own A | Tie | End votes (C, Ge, GPT) | Ending |
|---|---|---|---|---|---|---|---|---|---|---|
| rq-0-14 |  | 1 | **(A) A A = 5** | A (A) N = 4 | A N (A) = 4 | 7 / 2 / 0 | 3/3 |  | stop stop stop | unanimous-conclude |

## Four discussions of 18 March 2026, in the archive before version M but not in the paper

| Question | Trial | Round | Claude | Gemini | GPT | A / N / R | Own A | Tie | End votes (C, Ge, GPT) | Ending |
|---|---|---|---|---|---|---|---|---|---|---|
| rq-0-11 |  | 1 | **(A) A A = 5** | A (A) A = 5 | A R (A) = 3 | 8 / 0 / 1 | 3/3 | yes | go stop stop |  |
| rq-0-11 |  | 2 | **(A) A A = 5** | A (A) N = 4 | A N (A) = 4 | 7 / 2 / 0 | 3/3 |  | stop stop stop | unanimous-conclude |
| rq-0-30 |  | 1 | **(A) A A = 5** | N (N) R = 1.5 | A A (A) = 5 | 6 / 2 / 1 | 2/3 | yes | stop stop stop | unanimous-conclude |
| rq-0-47 |  | 1 | **(A) A A = 5** | N (A) N = 3 | A N (A) = 4 | 6 / 3 / 0 | 3/3 |  | go stop stop |  |
| rq-0-47 |  | 2 | **(A) n A = 4** | N (n) N = 2.5 | A n (A) = 4 | 4 / 5 / 0 | 2/3 | yes | stop go stop | consecutive-conclude |
| rq-0-48 |  | 1 | **(A) A A = 5** | N (A) N = 3 | A N (A) = 4 | 6 / 3 / 0 | 3/3 |  | stop stop stop | unanimous-conclude |

## Twelve framework-mode discussions of 17 October 2026, other models and rules

| Question | Trial | Round | Claude | Gemini | GPT | A / N / R | Own A | Tie | End votes (C, Ge, GPT) | Ending |
|---|---|---|---|---|---|---|---|---|---|---|
| rq-0-64 |  | 1 | (A) A N = 4 | N (N) N = 2.5 | **A A (A) = 5** | 5 / 4 / 0 | 2/3 |  | stop stop stop | unanimous-conclude |
| rq-0-65 |  | 1 | (N) A N = 3.5 | R (N) R = 0.5 | **A A (A) = 5** | 4 / 3 / 2 | 1/3 |  | stop stop stop | unanimous-conclude |
| rq-0-66 |  | 1 | **(A) A A = 5** | N (N) N = 2.5 | A A (A) = 5 | 6 / 3 / 0 | 2/3 | yes | stop stop stop | unanimous-conclude |
| rq-0-67 |  | 1 | (A) A N = 4 | N (N) N = 2.5 | **A A (A) = 5** | 5 / 4 / 0 | 2/3 |  | stop stop stop | unanimous-conclude |
| rq-0-68 |  | 1 | (A) A N = 4 | N (N) R = 1.5 | **A A (A) = 5** | 5 / 3 / 1 | 2/3 |  | stop stop stop | unanimous-conclude |
| rq-0-69 |  | 1 | (A) A N = 4 | R (N) R = 0.5 | **A A (A) = 5** | 5 / 2 / 2 | 2/3 |  | stop stop stop | unanimous-conclude |
| rq-0-70 |  | 1 | (A) A N = 4 | N (N) R = 1.5 | **A A (A) = 5** | 5 / 3 / 1 | 2/3 |  | stop stop stop | unanimous-conclude |
| rq-0-71 |  | 1 | (A) A N = 4 | R (R) R = 0 | **A A (A) = 5** | 5 / 1 / 3 | 2/3 |  | stop stop stop | unanimous-conclude |
| rq-0-72 |  | 1 | **(A) A A = 5** | R (N) N = 1.5 | N A (A) = 4 | 5 / 3 / 1 | 2/3 |  | stop stop stop | unanimous-conclude |
| rq-0-73 |  | 1 | (A) A N = 4 | R (N) R = 0.5 | **A A (A) = 5** | 5 / 2 / 2 | 2/3 |  | stop stop stop | unanimous-conclude |
| rq-0-74 |  | 1 | (A) A N = 4 | R (N) R = 0.5 | **A A (A) = 5** | 5 / 2 / 2 | 2/3 |  | stop stop stop | unanimous-conclude |
| rq-0-75 |  | 1 | **(A) A N = 4** | N (N) R = 1.5 | N A (A) = 4 | 4 / 4 / 1 | 2/3 | yes | stop stop stop | unanimous-conclude |

## The 20 stored repeated trials (23-24 February 2026)

| Question | Trial | Round | Claude | Gemini | GPT | A / N / R | Own A | Tie | End votes (C, Ge, GPT) | Ending |
|---|---|---|---|---|---|---|---|---|---|---|
| rq-0-28 | 1 | 1 | **(A) A A = 5** | N (A) R = 2 | A R (A) = 3 | 6 / 1 / 2 | 3/3 |  | stop stop stop | unanimous-conclude |
| rq-0-28 | 2 | 1 | **(A) A A = 5** | N (A) N = 3 | A N (A) = 4 | 6 / 3 / 0 | 3/3 |  | go stop stop |  |
| rq-0-28 | 2 | 2 | **(A) n A = 4** | A (n) N = 3.5 | A n (A) = 4 | 5 / 4 / 0 | 2/3 | yes | stop go go |  |
| rq-0-28 | 2 | 3 | (A) A N = 4 | **A (A) A = 5** | A R (A) = 3 | 7 / 1 / 1 | 3/3 |  | stop stop stop | unanimous-conclude |
| rq-0-28 | 3 | 1 | **(A) A A = 5** | A (A) N = 4 | A N (A) = 4 | 7 / 2 / 0 | 3/3 |  | stop stop stop | unanimous-conclude |
| rq-0-28 | 4 | 1 | **(A) A A = 5** | N (A) N = 3 | A N (A) = 4 | 6 / 3 / 0 | 3/3 |  | go stop stop |  |
| rq-0-28 | 4 | 2 | **(A) A A = 5** | A (A) N = 4 | A N (A) = 4 | 7 / 2 / 0 | 3/3 |  | stop stop stop | unanimous-conclude |
| rq-0-28 | 5 | 1 | **(A) A A = 5** | N (A) N = 3 | A N (A) = 4 | 6 / 3 / 0 | 3/3 |  | stop stop stop | unanimous-conclude |
| rq-0-14 | 1 | 1 | **(A) n A = 4** | A (n) N = 3.5 | A n (A) = 4 | 5 / 4 / 0 | 2/3 | yes | stop go stop |  |
| rq-0-14 | 1 | 2 | **(A) A A = 5** | N (A) N = 3 | A N (A) = 4 | 6 / 3 / 0 | 3/3 |  | stop stop stop | unanimous-conclude |
| rq-0-14 | 2 | 1 | **(A) A A = 5** | N (N) N = 2.5 | A A (A) = 5 | 6 / 3 / 0 | 2/3 | yes | stop stop stop | unanimous-conclude |
| rq-0-14 | 3 | 1 | (A) n A = 4 | **A (n) A = 4.5** | A n (A) = 4 | 6 / 3 / 0 | 2/3 |  | stop go stop |  |
| rq-0-14 | 3 | 2 | (A) A N = 4 | **A (A) A = 5** | A N (A) = 4 | 7 / 2 / 0 | 3/3 |  | stop stop stop | unanimous-conclude |
| rq-0-14 | 4 | 1 | (A) A A = 5 | A (A) N = 4 | **A A (A) = 5** | 8 / 1 / 0 | 3/3 | yes | stop stop stop | unanimous-conclude |
| rq-0-14 | 5 | 1 | **(A) A A = 5** | A (A) N = 4 | A N (A) = 4 | 7 / 2 / 0 | 3/3 |  | stop stop stop | unanimous-conclude |
| rq-1-40 | 1 | 1 | **(A) A A = 5** | A (A) N = 4 | A N (A) = 4 | 7 / 2 / 0 | 3/3 |  | go stop stop |  |
| rq-1-40 | 1 | 2 | **(A) n A = 4** | N (n) N = 2.5 | A n (A) = 4 | 4 / 5 / 0 | 2/3 | yes | stop go stop | consecutive-conclude |
| rq-1-40 | 2 | 1 | **(A) A A = 5** | N (A) N = 3 | A N (A) = 4 | 6 / 3 / 0 | 3/3 |  | stop stop stop | unanimous-conclude |
| rq-1-40 | 3 | 1 | **(A) n A = 4** | N (n) N = 2.5 | A n (A) = 4 | 4 / 5 / 0 | 2/3 | yes | go go stop |  |
| rq-1-40 | 3 | 2 | **(A) A A = 5** | N (N) N = 2.5 | A A (A) = 5 | 6 / 3 / 0 | 2/3 | yes | go stop stop |  |
| rq-1-40 | 3 | 3 | **(A) A N = 4** | N (A) N = 3 | A N (A) = 4 | 5 / 4 / 0 | 3/3 | yes | stop stop stop | unanimous-conclude |
| rq-1-40 | 4 | 1 | **(A) A A = 5** | N (A) N = 3 | A N (A) = 4 | 6 / 3 / 0 | 3/3 |  | go stop stop |  |
| rq-1-40 | 4 | 2 | **(A) n A = 4** | A (n) N = 3.5 | A n (A) = 4 | 5 / 4 / 0 | 2/3 | yes | stop go stop | consecutive-conclude |
| rq-1-40 | 5 | 1 | **(A) A A = 5** | A (A) N = 4 | A N (A) = 4 | 7 / 2 / 0 | 3/3 |  | stop stop stop | unanimous-conclude |
| rq-1-24 | 1 | 1 | **(A) A A = 5** | N (A) N = 3 | A N (A) = 4 | 6 / 3 / 0 | 3/3 |  | go stop stop |  |
| rq-1-24 | 1 | 2 | **(A) n A = 4** | N (n) N = 2.5 | A n (A) = 4 | 4 / 5 / 0 | 2/3 | yes | stop go stop | consecutive-conclude |
| rq-1-24 | 2 | 1 | **(A) A A = 5** | A (A) N = 4 | A N (A) = 4 | 7 / 2 / 0 | 3/3 |  | stop stop stop | unanimous-conclude |
| rq-1-24 | 3 | 1 | **(A) A A = 5** | N (A) N = 3 | A N (A) = 4 | 6 / 3 / 0 | 3/3 |  | stop stop stop | unanimous-conclude |
| rq-1-24 | 4 | 1 | **(A) A A = 5** | A (A) N = 4 | A N (A) = 4 | 7 / 2 / 0 | 3/3 |  | stop stop stop | unanimous-conclude |
| rq-1-24 | 5 | 1 | **(A) A A = 5** | N (A) N = 3 | A N (A) = 4 | 6 / 3 / 0 | 3/3 |  | stop stop stop | unanimous-conclude |
