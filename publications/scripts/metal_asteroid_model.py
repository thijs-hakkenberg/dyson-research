"""Chance that a reachable asteroid holds much metal (A-065; rq-0-52, rq-2-34)."""
from __future__ import annotations
import json, os
import numpy as np

DATA = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'data')
N, SEED = 20_000, 65
# kind of the asteroids that have one. 'no': little metal; 'stony': S or Q, group unknown; 'X': metal possible
KNOWN = {
    '99942': ('no', 'LL', 'Marsset 2026 table D.1'), '25143': ('no', 'LL', 'Marsset 2026 table D.1; samples'), '163000': ('no', 'LL', 'Marsset 2026 table D.1'),
    '451157': ('no', 'LL', 'Marsset 2026 table D.1'), '471240': ('L', 'L', 'Sanchez 2024 table 2'), '2015 NA14': ('L', 'L', 'Sanchez 2024 table 2; visible Sq, Devogele 2019'),
    '341843': ('no', 'dark, albedo 0.137', 'JPL'), '65679': ('no', 'B', 'JPL'), '68278': ('no', 'dark, albedo 0.087', 'JPL'), '162173': ('no', 'Cb', 'JPL; samples'), '138911': ('no', 'T', 'JPL'),
    '10302': ('no', 'X, albedo 0.37: E', 'JPL; Mueller 2007 (search result)'), '98943': ('stony', 'L in JPL', 'JPL; group unknown'), '350523': ('stony', 'Q', 'search result only'),
    '2013 XV8': ('X', 'X', 'Devogele 2019')}
DENSE = {'99942': 4.0, '2025 VD24': 4.8, '350523': 4.4, '401954': 4.7, '441304': 5.5, '382875': 6.3, '307564': 5.7, '10302': 6.5, '762379': 5.3, '2015 XA352': 6.7, '89136': 5.8, '363305': 7.1,
         '341843': 6.5, '2006 YF': 6.3, '2016 UP41': 5.7}      # years per delivery from one station: A-064 for the first four, A-046 for the rest
SHARES = dict(stony=(0.55, 0.60, 0.66), h=(0.08, 0.15, 0.229, 0.29), x=(0.10, 0.19), metal_in_x=(0.05, 0.30))
# stony: Binzel 2019 and Sanchez 2024 as quoted in the latter; h, of the stony ones: Sanchez 2024, Dunn 2013, Thomas 2014, Binzel 2019; x: MANOS and a 2021 survey (search result); last: assumed, one confirmed by radar


def screen():
    return json.load(open(os.path.join(DATA, 'tug-windows', 'screen.json')))['targets']


def run(limit=None, h=None, seed=SEED, n=N, with_l=False):
    """Draws of the number of asteroids with much metal among those served from one place of the station, within `limit` years per delivery (None: any round trip)."""
    rng = np.random.default_rng(seed)
    stony = rng.triangular(*SHARES['stony'], n)
    hs = np.full(n, h) if h else rng.uniform(SHARES['h'][0], SHARES['h'][-1], n)
    m = rng.uniform(*SHARES['metal_in_x'], n)
    more = rng.uniform(0.10, 0.31, n) if with_l else 0 * hs        # L of the stony ones: 10% Dunn and Thomas, 20% Binzel, 31% Sanchez
    hs = hs + more
    x = rng.uniform(*SHARES['x'], n)
    num, count, unknown = np.zeros(n), np.zeros(n), np.zeros(n)
    for k, v in screen().items():
        s = v['5.0 km/s'].get('service')
        if not s or s[1] is None:
            continue
        if k in DENSE:
            y, closes = DENSE[k] + rng.normal(0, 0.3, n), np.ones(n, bool) if k in ('99942', '2025 VD24', '350523', '401954') else rng.random(n) < v['places_closing'] / 8
        else:
            y, closes = s[1] + rng.triangular(0.0, 0.75, 1.5, n), rng.random(n) < v['places_closing'] / 8
        inn = closes & ((y <= limit) if limit else True)
        kind = KNOWN.get(k, ('?',))[0]
        p = {'no': 0 * hs, 'L': 0 * hs + with_l, 'stony': hs, 'X': m, '?': stony * hs + x * m}[kind]
        num += inn & (rng.random(n) < p)
        count += inn
        unknown += inn & (kind not in ('no', 'L'))
    return num, count, unknown


def table(limit, **k):
    a, c, u = run(limit, **k)
    return dict(asteroids=round(float(c.mean()), 1), open_type=round(float(u.mean()), 1), expected=round(float(a.mean()), 2), at_least_1=round(float((a >= 1).mean()), 2), at_least_3=round(float((a >= 3).mean()), 2))
