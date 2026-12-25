"""Recount of Paper 03 (A-031) and recalculation of Paper 04 (A-032)."""
import csv
import json

import numpy as np
import pytest

import paper03_recount as V
import paper04_recheck as M


@pytest.fixture(scope='module')
def res():
    return V.analyse()[0]


def vote(voter, cand, v, **kw):
    return dict(set='x', question='q', trial='', round='1', voter=voter, candidate=cand, vote=v,
                self_vote=str(int(voter == cand)), parse_failure='0', **kw)


def test_own_vote_counts_half_and_ties_are_found():
    vs = [vote(a, b, 'APPROVE') for a in ('claude-x', 'gpt-x') for b in ('claude-x', 'gpt-x')]
    assert [s for s, _, _ in V.ranking(vs)] == [3, 3]
    assert set(V.tied(vs)) == {'claude-x', 'gpt-x'}
    vs[0]['vote'] = 'NEUTRAL'
    assert V.tied(vs) == ['gpt-x']


def test_votes_for_unknown_or_repeated_candidates_are_left_out():
    vs = [vote('claude-x', 'claude-x', 'APPROVE'), vote('claude-x', 'claude-x', 'APPROVE'), vote('claude-x', 'gpt-4', 'REJECT')]
    keep, out = V.clean(vs)
    assert (len(keep), len(out)) == (1, 2)


def test_count_by_hand_without_the_module():
    with open(V.OUT / 'votes.csv', newline='') as fh:
        rows = [r for r in csv.DictReader(fh) if r['set'] == 'paper' and r['candidate'] in ('claude-opus-4-6', 'gemini-3-pro', 'gpt-5-2')]
    assert len(rows) == 23 * 9
    assert not [r for r in rows if r['vote'] == 'REJECT']


def test_paper_set(res):
    c = res['counts']['paper']
    assert (c['total'], c['approve'], c['neutral'], c['reject']) == (207, 148, 59, 0)
    assert (c['discussions'], c['rounds'], c['rounds_with_tie_at_top']) == (16, 23, 16)
    assert res['paper_csv']['differing'] == 0 and c['winner_not_reproduced'] == []
    assert res['october_against_raw'] == dict(ballots=36, differing=0)


def test_conclusions_were_written_from_the_winner_only(res):
    c = res['conclusion_input']['paper']
    assert (c['discussions'], c['only_claude'], c['last_round_tied']) == (16, 13, 11)


def test_structure_counts_of_the_baselines_cannot_differ(res):
    assert res['baselines']['distinct_counts'] == [(6, 4, 5)]


def test_mass_table_does_not_add_up():
    assert M.analyse()['mass_table']['sum'] == [291, 408]


def test_drag_only_slows_and_vanishes_for_small_drops():
    assert M.with_drag(1, 1e-3) < M.stokes(1, 1e-3)
    assert M.with_drag(0.01, 1e-5) == pytest.approx(M.stokes(0.01, 1e-5), rel=1e-3)
    assert M.stokes(0.05, 1e-3) == pytest.approx(M.stokes(1, 1e-3) / 20)
