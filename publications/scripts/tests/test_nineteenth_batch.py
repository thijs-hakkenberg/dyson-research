"""The asteroid count with legs solved once the dates were free (A-008)."""
import json
import os
import pytest
import run_nineteenth_batch as b


def test_without_new_legs_the_count_is_that_of_the_check():
    c = json.load(open(b.STEM + '-halo-120-p0-c5-y5.json'))
    names = b.with_free_dates({})[1]
    assert sorted(set(b.closing()) - set(names)) == c['lost_if_unsolved_dropped']


def test_a_joined_leg_can_only_add():
    none = set(b.with_free_dates({})[1])
    one = set(b.with_free_dates({('89136', 'out', 300, 2464822.568): 16.0})[1])
    assert one - none == {'89136'} and none <= one


def test_kinds():
    s = b.split(['a', 'b', 'c', 'd'], {'a': 'LL', 'b': 'L', 'c': 'X'})
    assert s['known poor'] == ['a'] and s['known, about 9% metal (L)'] == ['b'] and s['known, group open'] == ['c'] and s['not measured'] == ['d']


def test_stored_result_is_the_script():
    r = json.load(open(os.path.join(b.DATA, 'moon-gravity-scratch', 'results.json')))
    solved, names = b.with_free_dates()
    row = r['asteroids']['Moon, unsolved legs dropped, some joined with free dates']
    assert row['all'] == len(names) >= 25 and row['not known to be poor'] >= 20
