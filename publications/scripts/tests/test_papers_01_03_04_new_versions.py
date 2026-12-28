"""Paper 01 version AQ, Paper 03 version O and Paper 04 version C: numbers from the data, sources in use, withdrawn figures gone (A-043)."""
import re
from pathlib import Path
import pytest
import build_paper01_03_tables as b

D = Path(__file__).resolve().parents[2] / "drafts"
AQ = D / "01-isru-economic-crossover/01-isru-economic-crossover-aq.tex"
O = D / "03-multi-model-ai-consensus/03-multi-model-ai-consensus-o.tex"
C = D / "04-microgravity-metallurgy/04-microgravity-metallurgy-c.tex"


def test_tables_are_the_stored_results():
    for path, text in {**b.paper01(), **b.paper03()}.items():
        assert path.read_text() == text, path.name


@pytest.mark.parametrize("path", [AQ, O, C])
def test_every_source_is_cited_and_listed(path):
    t = path.read_text()
    cited = {k.strip() for g in re.findall(r"\\cite\{([^}]*)\}", t) for k in g.split(",")}
    assert cited == set(re.findall(r"\\bibitem\{(\w+)\}", t))


def test_headline_of_paper01_is_the_equal_terms_case():
    n = (D / "01-isru-economic-crossover/tables/aq_numbers.tex").read_text()
    assert "{\\Hpct}{3.5}" in n and "{\\Hratio}{2.4}" in n


def test_votes_of_paper03_add_up():
    n = dict(re.findall(r"\\newcommand\{\\(\w+)\}\{([^}]*)\}", (D / "03-multi-model-ai-consensus/tables-o/numbers.tex").read_text()))
    assert int(n["App"]) + int(n["Neu"]) + int(n["Rej"]) == int(n["Votes"]) == 9 * int(n["Rounds"])


def test_withdrawn_figures_of_paper04_are_gone():
    t = C.read_text()
    for old in ("340,000", "340--430", "luo2023", "hall2006", "ellery2022", "nasa2020eml", "lowest mass and risk", "\\$50B"):
        assert old not in t, old
    assert re.search(r"291,000--408,000", t)
