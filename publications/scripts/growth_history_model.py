"""Does fast growth need as many machines per unit of output as the average does? History test of own_growth_model.py (A-054; rq-2-38).
burden = growth of the machine stock / growth of output, both as logarithms. 1: the fixed coefficients of an input-output table hold."""
from __future__ import annotations
import gzip, json
from functools import lru_cache
from pathlib import Path
import numpy as np

DATA = Path(__file__).parent.parent / "data" / "growth-history" / "extract.json.gz"
PAIRS = {  # output index (NAICS) -> stock sheets
    "311A2": ["3110", "3120"], "313A4": ["313T"], "315A6": ["315A"], "321": ["3210"], "322": ["3220"], "323": ["3230"], "324": ["3240"], "325": ["3250"], "326": ["3260"],
    "327": ["3270"], "331": ["3310"], "332": ["3320"], "333": ["3330"], "334": ["3340"], "335": ["3350"], "3361T3": ["336M"], "3364T9": ["336O"], "337": ["3370"], "339": ["3380", "3390"],
}
STATE = {1939: 0.0, 1940: 0.0, 1941: 0.08, 1942: 0.27, 1943: 0.41, 1944: 0.50}   # state-owned plants over private capital, Field 2023 after Gordon 1969; seen in a search result, article not opened


@lru_cache
def data():
    return json.loads(gzip.open(DATA).read())


def stock(sheets, year, kind="equipment", life=None):
    """Constant prices. Net at the end of the year; or gross: purchases of `life` years."""
    d = data()
    if life:
        return sum(d["inv2"][s][kind].get(str(y), 0) for s in sheets for y in range(year - life + 1, year + 1))
    return sum(d["stk2"][s][kind][str(year)] for s in sheets)


def windows(span=5, life=None, skip=("334",), step=1, first=1973, last=2023):
    """One row per industry and window: name, first year, yearly growth of output, yearly growth of machines. The stock is the one at the start of each year."""
    out = []
    for n, sheets in PAIRS.items():
        if n in skip:
            continue
        x = data()["output"][n]
        for a in range(first, last - span + 1, step):
            g = np.log(x[str(a + span)] / x[str(a)]) / span
            k = np.log(stock(sheets, a + span - 1, life=life) / stock(sheets, a - 1, life=life)) / span
            out.append((n, a, g, k))
    return out


def same_use(rows, span, points=3.0):
    """Only windows that start and end with the same share of capacity in use, so that idle machines put back to work do not count as growth without machines."""
    u = data()["use_of_capacity"]
    return [r for r in rows if abs(u[r[0]][str(r[1] + span)] - u[r[0]][str(r[1])]) <= points]


def corrected(rows, span):
    """The other way: output that would come from machines used as at the start. Growth of output less growth of use."""
    u = data()["use_of_capacity"]
    return [(n, a, g - np.log(u[n][str(a + span)] / u[n][str(a)]) / span, k) for n, a, g, k in rows]


def burden(rows, fast=0.05):
    r = [(k / g) for _, _, g, k in rows if g > fast]
    names = {n for n, _, g, _ in rows if g > fast}
    return dict(windows=len(r), industries=len(names), burden=[round(float(v), 2) for v in np.percentile(r, [10, 50, 90])] if r else None)


def slope(rows):
    """Second method: growth of machines against growth of output over all windows, least squares."""
    g, k = np.array([r[2] for r in rows]), np.array([r[3] for r in rows])
    b, a = np.polyfit(g, k, 1)
    return dict(slope=round(float(b), 2), at_zero=round(float(a), 3), correlation=round(float(np.corrcoef(g, k)[0, 1]), 2))


def war(a=1939, b=1944, state=True):
    x = data()["output"]["manufacturing"]
    s = list(data()["stk2"])
    mid = lambda y: (stock(s, y - 1) + stock(s, y)) / 2 * (1 + (STATE[y] if state else 0))
    kx, xx = mid(b) / mid(a), x[str(b)] / x[str(a)]
    return dict(output=round(float(xx), 2), machines=round(float(kx), 2), burden=round(float(np.log(kx) / np.log(xx)), 2), output_per_machine=round(float(xx / kx), 2),
                doubling_output_years=round(float((b - a) * np.log(2) / np.log(xx)), 1), doubling_machines_years=round(float((b - a) * np.log(2) / np.log(kx)), 1))
