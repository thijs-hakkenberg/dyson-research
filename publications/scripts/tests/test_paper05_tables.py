"""Paper 05, version C: the printed tables are what the code and its stored results give (A-043)."""
import json, os, re, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))
import build_paper05_tables as B

PAPER = os.path.join(B.OUT, '..', '05-isru-water-extraction-c.tex')


def test_tables_are_up_to_date():
    for name, text in B.build().items():
        assert open(os.path.join(B.OUT, name)).read() == text, f'{name}: run build_paper05_tables.py'


def test_figures_in_the_text():
    d, t = json.load(open(B.RESULTS)), open(PAPER).read()
    q = d['by_demand']
    k = lambda x: f'{round(x, -2):,.0f}'
    assert rf"\${k(q['20']['usd_kg']['earth'][1])} per kg ({k(q['20']['usd_kg']['earth'][0])}--{k(q['20']['usd_kg']['earth'][2])}" in t
    for s, w in (('asteroid', 'for the asteroid'), ('moon', 'for the Moon')):
        assert rf"\${k(q['20']['usd_kg'][s][1])} {w}" in t
    assert f"cheapest in {B.up(q['500']['cheapest_pct']['earth'])}\\pct{{}} of draws and at 10,000~t in {B.up(q['10000']['cheapest_pct']['earth'])}" in t
    below = [B.up(v['asteroid_below_moon_pct']) for v in q.values()]
    assert f'in {min(below)} to {max(below)}\\pct' in t
    r = d['influence']['asteroid over Moon']
    assert f"+{r['grade_M']}" in t and f"{r['a_rock']}" in t


def test_every_reference_is_used():
    t = open(PAPER).read()
    assert set(re.findall(r'\\bibitem\{(\w+)\}', t)) == set(re.findall(r'\\cite\{(\w+)\}', t))
