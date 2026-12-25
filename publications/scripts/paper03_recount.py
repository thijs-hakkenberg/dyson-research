"""Recount of every vote behind Paper 03 (A-031).

Two steps, so that the count can be repeated without the site repository:
    python paper03_recount.py --extract --site /path/to/dyson   # stored rounds -> CSV (no judgement in this step)
    python paper03_recount.py                                   # CSV -> results.json and VOTES.md

The rounds live in the site repository (src/content/research-questions/**/round-N/votes.yaml).
rq-0-14 is special: a repeated trial overwrote its folder on 24 February 2026, so its original
is read from commit 7cd8832. Winners, ties and termination are worked out again here from the
votes and the rules of run-discussion.js, not copied.
"""
from __future__ import annotations

import argparse
import csv
import json
import subprocess
from collections import Counter, defaultdict
from pathlib import Path

import numpy as np

REPO = Path(__file__).resolve().parents[2]
OUT = REPO / 'publications/data/paper03-recount'
DATA = REPO / 'publications/data'
SCORE = {'APPROVE': 2, 'NEUTRAL': 1, 'REJECT': 0}
ORDER = {'claude': 0, 'gemini': 1, 'gpt': 2}  # order in which run-discussion.js lists the panel
ORIGINAL_0_14 = '7cd8832'
SETS = {
    'paper': 'the 16 discussions of the paper (7-9 February 2026)',
    'overwritten': 'rq-0-14 as it stands on the site now (repeated trial 5, 24 February 2026)',
    'march': 'four discussions of 18 March 2026, in the archive before version M but not in the paper',
    'october': 'twelve framework-mode discussions of 17 October 2026, other models and rules',
    'trials': 'the 20 stored repeated trials (23-24 February 2026)',
}


def family(model: str) -> str:
    return model.split('-')[0]


# --- extraction --------------------------------------------------------------------------

def _rows(which, qid, slug, votes_doc, disc_round, trial=''):
    """Votes of one round, checked against the second copy inside discussion.yaml."""
    n = disc_round['roundNumber']
    flat = [(v['voterId'], v['targetId'], v['vote']) for v in votes_doc['votes']]
    nested = [(v['voterId'], v['targetId'], v['vote']) for b in disc_round['votes'] for v in b['votes']]
    base = dict(set=which, question=qid, slug=slug, trial=trial, round=n)
    votes = [dict(base, voter=v['voterId'], candidate=v['targetId'], vote=v['vote'],
                  self_vote=int(v['voterId'] == v['targetId']),
                  parse_failure=int('Parse error' in (v.get('reasoning') or '')))
             for v in votes_doc['votes']]
    term = {family(t['modelId']): t['vote'] for t in disc_round['terminationVotes']}
    rnd = dict(base, winner=disc_round['winnerId'], winner_score=disc_round['winnerScore'],
               copies_agree=int(sorted(flat) == sorted(nested)),
               **{f'end_{m}': term.get(m, '') for m in ORDER},
               reason=disc_round.get('terminationReason') or '')
    return votes, rnd


def extract(site: Path):
    import yaml
    load = lambda s: yaml.load(s, Loader=getattr(yaml, 'CSafeLoader', yaml.SafeLoader))
    votes, rounds = [], []

    def add(which, qid, slug, read, trial=''):
        disc = load(read('discussion.yaml'))
        for r in disc['rounds']:
            if not r.get('terminationReason') and r['roundNumber'] == len(disc['rounds']):
                r['terminationReason'] = disc.get('terminationReason')
            v, x = _rows(which, qid, slug, load(read(f"round-{r['roundNumber']}/votes.yaml")), r, trial)
            x['started'] = str(disc['startedAt'])[:10]
            votes.extend(v), rounds.append(x)

    base = site / 'src/content/research-questions'
    for d in sorted(p.parent for p in base.glob('*/*/discussion.yaml')):
        disc_start = next(l for l in (d / 'discussion.yaml').read_text().splitlines() if l.startswith('startedAt'))
        qid = '-'.join(d.name.split('-')[:3])
        month = disc_start.split("'")[1][:7]
        which = 'overwritten' if qid == 'rq-0-14' else {'2026-02': 'paper', '2026-03': 'march', '2026-10': 'october'}[month]
        add(which, qid, d.name[len(qid) + 1:], lambda f, d=d: (d / f).read_text())
        if qid == 'rq-0-14':
            rel = d.relative_to(site)
            add('paper', qid, d.name[len(qid) + 1:], lambda f, rel=rel: subprocess.run(
                ['git', '-C', str(site), 'show', f'{ORIGINAL_0_14}:{rel}/{f}'], check=True, capture_output=True, text=True).stdout)
    for t in sorted((DATA / 'repeated-trials').glob('[!_]*/trial-*')):
        meta = json.loads((t / 'trial-metadata.json').read_text())
        add('trials', meta['questionId'], meta['questionSlug'], lambda f, t=t: (t / f).read_text(), meta['trialNumber'])
    for name, rows in (('votes.csv', votes), ('rounds.csv', rounds)):
        with open(OUT / name, 'w', newline='') as fh:
            w = csv.DictWriter(fh, fieldnames=list(rows[0]))
            w.writeheader()
            w.writerows(rows)


# --- counting ----------------------------------------------------------------------------

def read(name):
    with open(OUT / name, newline='') as fh:
        return list(csv.DictReader(fh))


def key(r):
    return r['set'], r['question'], r['trial'], int(r['round'])


def group(rows):
    g = defaultdict(list)
    for r in rows:
        g[key(r)].append(r)
    return dict(g)


def clean(votes):
    """One vote per voter and candidate, for candidates that exist. Returns (votes, left out)."""
    panel, seen, keep, out = {(key(v), v['voter']) for v in votes}, set(), [], []
    for v in votes:
        k = key(v), v['voter'], v['candidate']
        ok = (key(v), v['candidate']) in panel and k not in seen
        seen.add(k)
        (keep if ok else out).append(v)
    return keep, out


def tally(votes):
    n = Counter(v['vote'] for v in votes)
    own = [v for v in votes if v['self_vote'] == '1']
    peer = [v for v in votes if v['self_vote'] == '0']
    share = lambda vs: sum(v['vote'] == 'APPROVE' for v in vs) / len(vs) if vs else None
    return dict(total=len(votes), approve=n['APPROVE'], neutral=n['NEUTRAL'], reject=n['REJECT'],
                approve_share=share(votes), self_votes=len(own), self_approve=sum(v['vote'] == 'APPROVE' for v in own),
                self_approve_share=share(own), peer_votes=len(peer), peer_approve=sum(v['vote'] == 'APPROVE' for v in peer),
                peer_approve_share=share(peer), parse_failure_votes=sum(int(v['parse_failure']) for v in votes),
                parse_failure_ballots=sum(int(v['parse_failure']) for v in votes) // 3)


def ranking(votes, w_self=0.5, order=None):
    """Candidates by (weighted score, approvals); rest of the order as in run-discussion.js: list order."""
    order = order or ORDER
    s, a = defaultdict(float), Counter()
    for v in votes:
        s[v['candidate']] += SCORE[v['vote']] * (w_self if v['self_vote'] == '1' else 1.0)
        a[v['candidate']] += v['vote'] == 'APPROVE'
    return sorted(((s[c], a[c], c) for c in s), key=lambda t: (-t[0], -t[1], order[family(t[2])]))


def tied(votes, w_self=0.5):
    """Candidates the scoring rule cannot separate at the top."""
    r = ranking(votes, w_self)
    return [c for s, a, c in r if (s, a) == r[0][:2]]


def stats(votes, rounds):
    as_run = group(votes)
    votes, stray = clean(votes)
    g, rr = group(votes), {key(r): r for r in rounds}
    ties = {k: tied(v) for k, v in g.items()}
    last = {}
    for k in sorted(g):
        last[k[:3]] = k
    self_s, peer_s = [], []
    for v in g.values():
        for c in {x['candidate'] for x in v}:
            self_s.append(next(SCORE[x['vote']] for x in v if x['candidate'] == c and x['self_vote'] == '1'))
            peer_s.append(np.mean([SCORE[x['vote']] for x in v if x['candidate'] == c and x['self_vote'] == '0']))
    from scipy.stats import pearsonr
    r, p = pearsonr(self_s, peer_s) if len(set(self_s)) > 1 and len(set(peer_s)) > 1 else (None, None)
    weights = {}
    for w in (0.0, 0.25, 0.75, 1.0):
        weights[w] = dict(changed=sum(ranking(v, w)[0][2] != ranking(v)[0][2] for v in g.values()),
                          top_set_changed=sum(set(tied(v, w)) != set(ties[k]) for k, v in g.items()))
    fam = lambda c: Counter(family(x) for x in c)
    return dict(
        **tally(votes), discussions=len(last), rounds=len(g),
        rounds_per_discussion=dict(sorted(Counter(k[3] for k in last.values()).items())),
        mean_rounds=float(np.mean([k[3] for k in last.values()])),
        endings=dict(Counter(rr[k]['reason'] for k in last.values())),
        not_unanimous=[k[1] for k in last.values() if rr[k]['reason'] != 'unanimous-conclude'],
        by_voter={m: tally([v for v in votes if family(v['voter']) == m]) for m in ORDER},
        by_candidate={m: tally([v for v in votes if family(v['candidate']) == m]) for m in ORDER},
        by_round={n: tally([v for v in votes if int(v['round']) == n]) for n in sorted({int(v['round']) for v in votes})},
        proposals=len(self_s), self_peer_r=r and float(r), self_peer_p=p and float(p),
        stored_winners=dict(fam(x['winner'] for x in rounds)),
        stray_votes=[[k for k in key(v)] + [v['voter'], v['candidate'], v['vote']] for v in stray],
        winner_not_reproduced=[list(k) for k, v in as_run.items() if ranking(v)[0][2] != rr[k]['winner']],
        winner_wrong_by_own_rule=[list(k) for k, v in g.items() if ranking(v)[0][2] != rr[k]['winner']],
        rounds_with_tie_at_top=sum(len(t) > 1 for t in ties.values()),
        tie_won_by_listed_first=sum(len(t) > 1 and rr[k]['winner'] == min(t, key=lambda c: ORDER[family(c)]) for k, t in ties.items()),
        winners_without_ties=dict(fam(t[0] for t in ties.values() if len(t) == 1)),
        score_ties_only=sum(sum(x[0] == ranking(v)[0][0] for x in ranking(v)) > 1 for v in g.values()),
        winners_if_list_reversed=dict(fam(ranking(v, order={'claude': 2, 'gemini': 1, 'gpt': 0})[0][2] for v in g.values())),
        self_vote_weight=weights,
        copies_differ=[list(key(x)) for x in rounds if x['copies_agree'] != '1'],
    )


def parse_failure_effect(votes, rounds):
    """A ballot that could not be read was stored as three NEUTRAL votes and CONTINUE."""
    out = []
    rr = {key(r): r for r in rounds}
    for k, v in sorted(group(votes).items()):
        bad = {family(x['voter']) for x in v if x['parse_failure'] == '1'}
        if not bad:
            continue
        r = rr[k]
        others = [r[f'end_{m}'] for m in ORDER if m not in bad]
        good = [x for x in v if x['parse_failure'] == '0']
        out.append(dict(question=k[1], round=k[3], voter=sorted(bad), others_voted=others,
                        failure_alone_forced_next_round=all(o == 'CONCLUDE' for o in others),
                        winner=r['winner'], top_without_ballot=tied(good)))
    return out


def trials(votes, rounds):
    g, rr = group(votes), {key(r): r for r in rounds}
    out = {}
    for q in sorted({k[1] for k in g}):
        ks = sorted(k for k in g if k[1] == q)
        ts = sorted({k[2] for k in ks})
        last = {t: max(k for k in ks if k[2] == t) for t in ts}
        first = {t: min(k for k in ks if k[2] == t) for t in ts}
        n = [last[t][3] for t in ts]
        modal = lambda ws: Counter(ws).most_common(1)[0][1] / len(ts)
        appr = [tally([v for k in ks if k[2] == t for v in g[k]])['approve_share'] for t in ts]
        reasons = [rr[last[t]]['reason'] for t in ts]
        out[q] = dict(rounds=n, mean_rounds=float(np.mean(n)), sd_rounds=float(np.std(n, ddof=1)),
                      round1_winners=[family(rr[first[t]]['winner']) for t in ts],
                      last_winners=[family(rr[last[t]]['winner']) for t in ts],
                      round1_stability=modal([rr[first[t]]['winner'] for t in ts]),
                      last_stability=modal([rr[last[t]]['winner'] for t in ts]),
                      round1_ties=[sorted(family(c) for c in tied(g[first[t]])) for t in ts],
                      approve_mean=float(np.mean(appr)), approve_sd=float(np.std(appr, ddof=1)),
                      reasons=reasons, term_consistency=modal(reasons),
                      unanimous=sum(r == 'unanimous-conclude' for r in reasons),
                      conclude_round1={m: sum(rr[first[t]][f'end_{m}'] == 'CONCLUDE' for t in ts) for m in ORDER})
    agg = list(out.values())
    ties = sum(len(t) > 1 for x in agg for t in x['round1_ties'])
    firsts = [w for x in agg for w in x['round1_winners']]
    return dict(per_question=out, round1_stability=float(np.mean([x['round1_stability'] for x in agg])),
                last_stability=float(np.mean([x['last_stability'] for x in agg])),
                unanimous=sum(x['unanimous'] for x in agg), runs=len(firsts), round1_ties=ties,
                term_consistency=float(np.mean([x['term_consistency'] for x in agg])),
                claude_round1=sum(w == 'claude' for w in firsts),
                claude_round1_untied=sum(t == ['claude'] for x in agg for t in x['round1_ties']),
                mean_cv=float(np.mean([x['sd_rounds'] / x['mean_rounds'] for x in agg])))


def baselines():
    d = json.loads((DATA / 'controlled-baselines/results.json').read_text())
    F = ('keyPoints', 'unresolvedQuestions', 'recommendedActions', 'wordCount')
    cells = defaultdict(dict)
    for q, r in d['questionResults'].items():
        cells['deliberation'][q] = r['deliberationMetrics']
        cells['aggregation'][q] = r['exp1']['synthesisMetrics']
        for m, x in r['exp2']['perModelResults'].items():
            cells['self-refine ' + family(m)][q] = x['synthesisMetrics']
    full = {c: {q: m for q, m in v.items() if m} for c, v in cells.items()}
    tot = lambda c, qs: {f: sum(full[c][q][f] for q in qs) for f in F}
    common = set(full['aggregation'])
    q = json.loads((DATA / 'controlled-baselines/quality-eval.json').read_text())
    dv = q['experiment1_divergentViews']
    return dict(
        totals={c: dict(questions=len(v), **tot(c, v)) for c, v in full.items()},
        same_15_questions={c: tot(c, common) for c in ('deliberation', 'aggregation')},
        distinct_counts=sorted({tuple(m[f] for f in F[:3]) for v in full.values() for m in v.values()}),
        synthesis_temperature=d['hyperparameters']['synthesisTemperature'],
        divergent=dict(questions=[x['questionId'] for x in dv], topics=sum(x['total_topics'] for x in dv),
                       genuine=sum(x['genuine_tradeoffs'] for x in dv),
                       deliberation_rounds=[d['questionResults'][x['questionId']]['deliberationRounds'] for x in dv]),
        blinded_judge=dict(deliberation=sum(x['deliberation_preferred'] for x in q['experiment2_blindedJudge']),
                           aggregation=sum(x['aggregation_preferred'] for x in q['experiment2_blindedJudge'])))


def ablation(paper_rounds, trial_result):
    d = json.loads((DATA / 'winner-hidden-ablation/results.json').read_text())
    first = {r['question']: family(r['winner']) for r in paper_rounds if r['round'] == '1'}
    out = []
    for q in d['questions']:
        w = [family(x) for x in q['hiddenWinner']['roundWinners']]
        t = trial_result['per_question'][q['questionId']]
        out.append(dict(question=q['questionId'], hidden_rounds=len(w), standard_rounds=q['standardDeliberation']['totalRounds'],
                        trial_mean_rounds=t['mean_rounds'], hidden_winners=w, round_to_round=q['hiddenWinner']['winnerStability'],
                        original_round1=first[q['questionId']], trials_modal=Counter(t['round1_winners']).most_common(1)[0][0],
                        max_conclude=max(q['hiddenWinner']['concludeVotesPerRound'])))
    m = lambda k: float(np.mean([x[k] for x in out]))
    return dict(questions=out, hidden_mean=m('hidden_rounds'), standard_mean=m('standard_rounds'),
                trials_mean=m('trial_mean_rounds'), round_to_round=m('round_to_round'),
                same_round1_as_original=sum(x['hidden_winners'][0] == x['original_round1'] for x in out),
                same_round1_as_trials=sum(x['hidden_winners'][0] == x['trials_modal'] for x in out))


def similarity():
    """Table of the paper compares all 16 questions in round 1 with 6 in round 2. Here also the same 6."""
    with open(REPO / 'publications/scripts/similarity_data.csv', newline='') as fh:
        rows = [r for r in csv.DictReader(fh) if r['comparison_type'] == 'cross_model_within_round' and r['round_number'] in '12']
    out = {}
    for m in sorted({r['metric'] for r in rows}):
        v = defaultdict(list)
        for r in rows:
            if r['metric'] == m:
                v[r['question_slug'], r['round_number']].append(float(r['value']))
        mean = {k: np.mean(x) for k, x in v.items()}
        both = sorted(q for q, n in mean if n == '2')
        d = np.array([mean[q, '2'] - mean[q, '1'] for q in both])
        r1 = np.mean([x for (q, n), xs in v.items() if n == '1' for x in xs])
        r2 = np.mean([x for (q, n), xs in v.items() if n == '2' for x in xs])
        rng = np.random.default_rng(1)
        boot = rng.choice(d, (4000, len(d))).mean(1)
        out[m] = dict(as_printed=dict(r1=float(r1), r2=float(r2), delta=float(r2 - r1)), questions=len(both),
                      same_questions=dict(r1=float(np.mean([mean[q, '1'] for q in both])), delta=float(d.mean()),
                                          ci95=[float(x) for x in np.quantile(boot, [.025, .975])], falls_in=int((d < 0).sum())))
    return out


def _strings(o):
    """All strings in a nested reply; the three vendors wrap theirs differently."""
    if isinstance(o, str):
        yield o
    elif isinstance(o, (list, dict)):
        for x in (o.values() if isinstance(o, dict) else o):
            yield from _strings(x)


def october():
    """Votes of October against the raw exchanges: blind labels cannot be mapped, so compare counts per voter."""
    raw = {}
    for f in sorted((REPO / 'data/raw-exchanges/discussions').glob('*/*/round-1-vote-*.raw.json')):
        text = next(t for t in _strings(json.loads(f.read_text())['response']) if '"terminationVote"' in t)
        j = json.loads(text[text.index('{'):text.rindex('}') + 1])
        raw[f.parts[-3], f.parts[-2]] = (sorted(v['vote'] for v in j['votes']), j['terminationVote'])
    return raw


def versus_old_csv(votes):
    """The CSV that came with the paper, vote by vote."""
    with open(REPO / 'publications/drafts/03-multi-model-ai-consensus/data/votes.csv', newline='') as fh:
        old = {(r['question_id'], int(r['round_number']), r['voter_id'], r['target_id']): r['vote'] for r in csv.DictReader(fh)}
    new = {(v['question'], int(v['round']), v['voter'], v['candidate']): v['vote'] for v in votes}
    return dict(old=len(old), new=len(new), differing=sum(old.get(k) != new.get(k) for k in old.keys() | new.keys()))


def table(votes, rounds):
    rr = {key(r): r for r in rounds}
    L = ['# Every vote, per round, voter and candidate', '',
         'Made by `publications/scripts/paper03_recount.py`. A = approve, N = neutral, R = reject; `n` = neutral stored because the',
         "voter's ballot could not be read. In each cell the voters are in the order Claude, Gemini, GPT; the vote for the",
         "voter's own proposal is in brackets. Score: own vote counts half. **Bold** = stored winner; tie = the rule could not",
         'separate the best, and the script took the first in its list.', '']
    for s, title in SETS.items():
        L += [f'## {title[0].upper()}{title[1:]}', '', '| Question | Trial | Round | Claude | Gemini | GPT | A / N / R | Own A | Tie | End votes (C, Ge, GPT) | Ending |',
              '|---|---|---|---|---|---|---|---|---|---|---|']
        for k, vs in group([v for v in votes if v['set'] == s]).items():
            r = rr[k]
            sc = {family(c): x for x, _, c in ranking(vs)}
            cell = []
            for c in ORDER:
                m = {family(v['voter']): v for v in vs if family(v['candidate']) == c}
                t = ' '.join(('({})' if w == c else '{}').format('n' if m[w]['parse_failure'] == '1' else m[w]['vote'][0]) for w in ORDER)
                t += f' = {sc[c]:g}'
                cell.append(f'**{t}**' if family(r['winner']) == c else t)
            y = tally(vs)
            end = ' '.join({'CONCLUDE': 'stop', 'CONTINUE': 'go'}.get(r[f'end_{m}'], '?') for m in ORDER)
            L.append(f"| {k[1]} | {k[2]} | {k[3]} | {' | '.join(cell)} | {y['approve']} / {y['neutral']} / {y['reject']} | "
                     f"{y['self_approve']}/3 | {'yes' if len(tied(vs)) > 1 else ''} | {end} | {r['reason']} |")
        L.append('')
    return '\n'.join(L)


def conclusion_input(votes, rounds):
    """Whose proposals the conclusion was written from: before October 2026 the script passed only each round's winner."""
    seen, last_tied = {}, 0
    for r in rounds:
        seen.setdefault(r['question'], set()).add(family(r['winner']))
    for k, vs in group(votes).items():
        last_tied += any(key(r) == k and r['reason'] for r in rounds) and len(tied(vs)) > 1
    return dict(discussions=len(seen), only_claude=sum(v == {'claude'} for v in seen.values()), last_round_tied=last_tied,
                saw={q: sorted(v) for q, v in seen.items() if v != {'claude'}})


def analyse():
    stored, rounds = read('votes.csv'), read('rounds.csv')
    votes, _ = clean(stored)
    of = lambda rows, s: [r for r in rows if r['set'] == s]
    res = dict(sets=SETS, counts={s: stats(of(stored, s), of(rounds, s)) for s in SETS})
    res['parse_failures'] = {s: parse_failure_effect(of(votes, s), of(rounds, s)) for s in ('paper', 'march', 'trials')}
    raw, mism = october(), 0
    for k, vs in group(of(votes, 'october')).items():
        for voter in {v['voter'] for v in vs}:
            mism += raw[vs[0]['slug'], voter][0] != sorted(v['vote'] for v in vs if v['voter'] == voter)
    res['october_against_raw'] = dict(ballots=len(raw), differing=mism)
    res['paper_csv'] = versus_old_csv(of(votes, 'paper'))
    res['conclusion_input'] = {s: conclusion_input(of(votes, s), of(rounds, s)) for s in ('paper', 'march')}
    res['trials'] = trials(of(votes, 'trials'), of(rounds, 'trials'))
    res['baselines'] = baselines()
    res['ablation'] = ablation(of(rounds, 'paper'), res['trials'])
    res['similarity'] = similarity()
    return res, table(votes, rounds)


if __name__ == '__main__':
    a = argparse.ArgumentParser(description=__doc__)
    a.add_argument('--extract', action='store_true')
    a.add_argument('--site', type=Path)
    a = a.parse_args()
    if a.extract:
        extract(a.site)
    res, md = analyse()
    res = json.loads(json.dumps(res), parse_float=lambda x: round(float(x), 10))  # same file on every run
    (OUT / 'results.json').write_text(json.dumps(res, indent=1) + '\n')
    (OUT / 'VOTES.md').write_text(md)
    print(json.dumps(res, indent=1))
