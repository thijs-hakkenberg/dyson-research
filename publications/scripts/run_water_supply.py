"""Water for the SEL1 node: asteroid, Moon or Earth (A-042). Writes publications/data/water-trips/results.json.

    python run_water_supply.py [-v]        (run_water_legs.py first, if legs-water.csv is missing)
"""

from __future__ import annotations

import csv
import json
import os
import sys
import time

import numpy as np
from scipy.stats import spearmanr

import water_supply_model as M
import water_trips as W

OUT = os.path.join(W.HERE, '..', 'data', 'water-trips')
N, YEARS = 20_000, 20
DEMANDS = (10, 20, 30, 100, 300, 500, 1000, 3000, 10_000)
KNOWN = ['101955', '162173', '175706', '65679']  # hydrated, plus the B-type 1989 UQ


def pct(x, digits=0):
    return [round(float(v), digits) if digits else int(round(float(v))) for v in np.percentile(x, [10, 50, 90])]


def share(x):
    return round(100 * float(np.mean(x)), 1)


def semi_major():
    return {r['pdes']: (float(r['a']), r['taxonomy']) for r in csv.DictReader(open(os.path.join(W.DATA, 'targets.csv')))}


# ------------------------------------------------------------------ part 1: trips

def trips(legs, orbits):
    out = {'targets': {}, 'groups': {}, 'cargo': {}, 'loading': {}}
    base = W.Tug()
    rep = {t: W.repeat_years(orbits[t][0]) for t in W.GROUPS}
    every = {}
    for t, (group, note) in W.GROUPS.items():
        tiled, rows = W.tile(legs[t], rep[t], 12), {}
        for cap in (5.0, 5.75, 6.5):
            s = np.concatenate([W.steady(W.flyable(tiled, base, cap), rep[t], stay, turn)
                                for stay in (60, 100, 180) for turn in (30, 60)] or [np.empty((0, 7))])
            if len(s):
                every.setdefault(group, []).append(s[:, 0])
                rows[str(cap)] = {'years_per_delivery': pct(s[:, 0], 2), 'round_trip': pct(s[:, 1], 2), 'wait_at_node': pct(s[:, 2], 2),
                                  'out_dv': pct(s[:, 3], 2), 'in_dv': pct(s[:, 4], 2)}
        a = orbits[t][0]
        out['targets'][t] = {'group': group, 'note': note, 'repeat_years': rep[t], 'synodic_years': round(1 / abs(1 - a ** -1.5), 2), 'by_leg_cap_kms': rows}
    for g, v in every.items():
        out['groups'][g] = pct(np.concatenate([x for x in v]), 2)
    out['groups']['hydrated + 1989 UQ (used in the cost model)'] = pct(np.concatenate(every['hydrated'] + every['dark']), 2)
    # bigger loads, with legs solved at that mass
    for load, dry, name in ((225, 50, 'legs-water.csv'), (300, 60, 'legs-load-300.csv'), (600, 60, 'legs-load-600.csv')):
        heavy, tug, row = W.load_legs(os.path.join(OUT, name)), W.Tug(payload_t=load, dry_t=dry), {}
        for t in KNOWN:
            for cap in (5.0, 5.75, 6.5):
                s = W.steady(charged(W.tile(heavy[t], rep[t], 12), cap), rep[t], 100, 45)
                if not len(s):
                    continue
                m = s.mean(0)
                po, pi = W.leg_masses(tug, m[3], m[4])[2:]
                row.setdefault(t, {})[str(cap)] = {'years_per_delivery': round(m[0], 2), 'round_trip': round(m[1], 2), 'out_dv': round(m[3], 2), 'in_dv': round(m[4], 2),
                                                   'iodine_t': int(po + pi), 'iodine_per_t_water': round((po + pi) / load, 2),
                                                   'burn_days_home': int(pi * 1e3 * W.G0 * tug.isp_s / tug.thrust_n / W.DAY)}
        out['cargo'][f'{load} t of water, {dry} t dry, 1.5 MW'] = row
    for stay in (30, 60, 100, 180, 365):
        out['loading'][f'{stay} days'] = {t: round(float(W.steady(W.flyable(W.tile(legs[t], rep[t], 12), base, 5.75), rep[t], stay, 45)[:, 0].mean()), 2) for t in KNOWN}
    # targets without a spectrum: legs of rq-0-52 only (departures 2030-2040)
    old = W.load_legs()
    un = [t for t in old if not orbits[t][1] and t not in W.GROUPS]
    best = []
    for t in un:
        k = W.repeat_years(orbits[t][0], longest=10, slack=0.08)
        if k is None:
            continue
        s = W.steady(W.flyable(W.tile(old[t], k, 12), base, 5.75), k, 100, 45)
        best.append(s[:, 0].mean() if len(s) else np.inf)
    best = np.array(best)
    out['unclassified'] = {'targets': len(un), 'with_repeating_windows': len(best), 'closing_at_5.75': int(np.isfinite(best).sum()),
                           'years_per_delivery': pct(best[np.isfinite(best)], 2), 'under_5_years': int((best < 5).sum()), 'under_4_years': int((best < 4).sum()),
                           'expected_hydrated_of_all': [round(len(un) * f, 1) for f in (0.03, 0.06, 0.09, 0.17)],
                           'expected_hydrated_under_5_years': [round(int((best < 5).sum()) * f, 1) for f in (0.03, 0.06, 0.09, 0.17)]}
    # the metal targets of Phase 0: one best cycle against regular service, by the rules of rq-0-52 (5 km/s, 60 days of stay)
    single = {r['pdes']: r['cycle_halo_leg5.0'] for r in csv.DictReader(open(os.path.join(W.DATA, 'targets-flyby-3d.csv')))}
    closing = [r['pdes'] for r in csv.DictReader(open(os.path.join(W.DATA, 'targets-node-stations-direct-halo-120-c5-y5.csv')))]
    pairs = {0.0: [], 0.135: []}
    for t in closing:
        k = W.repeat_years(orbits[t][0], longest=10, slack=0.08)
        for dv in pairs:
            s = W.steady(W.flyable(W.tile(old[t], k, 12), base, 5.0, moon_dv=dv), k, 60, 0) if k and single[t] else []
            if len(s):
                pairs[dv].append((float(single[t]), s[:, 0].mean()))
    out['phase0_metal_targets'] = {'targets': len(closing)} | {
        f'extra {dv} km/s per leg': {'studied': len(v), 'best_single_cycle_years': pct([a for a, _ in v], 2), 'years_per_delivery_in_service': pct([b for _, b in v], 2),
                                    'ratio': pct([b / a for a, b in v], 2), 'five_years_or_less': [int(sum(a <= 5 for a, _ in v)), int(sum(b <= 5 for _, b in v))]}
        for dv, v in pairs.items()}
    out['archive_check'] = {t: {'2030-2040 legs': len(old[t]['out']) + len(old[t]['in']), 'new': len(legs[t]['out']) + len(legs[t]['in'])} for t in W.GROUPS}
    return out, rep


def charged(legs, cap, moon_dv=0.135):
    """Legs solved at the right mass: only the velocity cap applies, with the Moon's gravity charged."""
    out = {}
    for d, a in legs.items():
        a = a[a[:, 3] + moon_dv <= cap].copy()
        a[:, 3] += moon_dv
        out[d] = a
    return out


def load_table(name, targets, rep, caps=(5.0, 5.75, 6.5)):
    """As water_supply_model.trip_table, from legs solved for a heavier tug."""
    legs, table = W.load_legs(os.path.join(OUT, name)), {}
    for t in targets:
        for cap in caps:
            s = W.steady(charged(W.tile(legs[t], rep[t], 12), cap), rep[t], 100, 45)
            if len(s):
                m = s.mean(0)
                table.setdefault(t, []).append((m[0], m[3] - 0.135, m[4] - 0.135, m[5], m[1] - m[5] - m[6]))
    return table


def thrust_rule(load, mass_in):
    """The rule 'thrust fraction x mass ratio <= 0.95' against return legs that were solved again at that mass."""
    key = lambda r: (r['target'], r['burn_ms'], r['budget_days'], r['depart_year'], r['tof_days'], r['revs'])
    rd = lambda f: {key(r): r for r in csv.DictReader(open(os.path.join(OUT, f))) if r['leg'] == 'in' and r['target'] in KNOWN}
    light, heavy = rd('legs-water.csv'), rd(f'legs-load-{load}.csv')
    said = {k for k in light if float(light[k]['thrust_fraction']) * mass_in / 330.0 <= 0.95}
    ok = [k for k in said if k in heavy]
    extra = np.array([float(heavy[k]['low_thrust_kms']) - float(light[k]['low_thrust_kms']) for k in ok])
    return {'return_legs': len(light), 'rule_says_flyable': len(said), 'of_which_solved_again': len(ok),
            'solved_though_rule_says_no': len(set(heavy) & set(light) - said), 'extra_dv_kms': pct(extra, 3)}


# ------------------------------------------------------------------ part 2: cost

def compare(d, q, options, years=YEARS, a_kw=None, dev=True):
    a = M.asteroid_best(d, q, years, options, dev=dev, **(a_kw or {}))
    return a, M.moon(d, q, years, dev=dev), M.earth(d, q, years, dev=dev)


def wins(a, m, e):
    c = np.stack([a['cost'], m['cost'], e['cost']])
    w = c.argmin(0)
    return {'cheapest_pct': {k: share(w == i) for i, k in enumerate(('asteroid', 'moon', 'earth'))}, 'asteroid_below_moon_pct': share(c[0] < c[1]),
            'usd_kg': {'asteroid': pct(c[0]), 'moon': pct(c[1]), 'earth': pct(c[2])}, 'asteroid_over_moon': pct(c[0] / c[1], 2),
            'best_local_over_earth': pct(np.minimum(c[0], c[1]) / c[2], 2)}


def with_inputs(seed=42, n=N, **new):
    return M.prepare(M.draws(n, seed, {**M.INPUTS, **new}))


def main():
    t0 = time.time()
    orbits = semi_major()
    legs = W.load_legs(W.WATER_LEGS)
    res = {'made_by': 'publications/scripts/run_water_supply.py', 'draws': N, 'years_of_delivery': YEARS}
    res['trips'], rep = trips(legs, orbits)
    res['thrust_rule_check'] = {'300 t': thrust_rule(300, 435.0), '600 t': thrust_rule(600, 799.0)}
    table = M.trip_table(list(W.GROUPS), rep, legs)
    d = M.prepare(M.draws(N))
    known = M.trips_for(table, KNOWN, d['pick'])

    res['by_demand'] = {str(q): wins(*compare(d, q, known)) for q in DEMANDS}
    res['parts_usd_kg'], res['sizes'] = {}, {}
    for q in (20, 500, 10_000):
        for name, r in zip(('asteroid', 'moon', 'earth'), compare(d, q, known)):
            res['parts_usd_kg'][f'{name} {q}'] = {k: pct(v) for k, v in r['parts'].items()}
            res['sizes'][f'{name} {q}'] = {k: pct(r[k], 2) for k in r if k not in ('parts', 'cost')}

    f = lambda lo, mid, hi, kind='log': (kind, lo, mid, hi, '')
    lcross = {'grade_M': f(0.027, 0.056, 0.085, 'tri')}
    one = lambda t: M.trips_for(table, [t], d['pick'])
    three = ['101955', '162173', '65679']
    big = M.trips_for(load_table('legs-load-600.csv', three, rep), three, d['pick'])
    readings = {
        'base': {},
        'launch at the plan price, 1,800-4,700 $/kg to SEL1': dict(inp={'launch': f(1800, None, 4700, 'u')}),
        'cheap launch, 200-900 $/kg to SEL1': dict(inp={'launch': f(200, 450, 900)}),
        'dear launch, 5,000-15,000 $/kg to SEL1': dict(inp={'launch': f(5000, 8000, 15000)}),
        'lunar ice as neutrons see it on average, 0.28-0.54%': dict(inp={'grade_M': f(0.0028, None, 0.0054, 'u')}),
        'lunar ice as at the LCROSS site, 2.7-8.5%': dict(inp=lcross),
        'lunar ice in rich patches, 10-30%': dict(inp={'grade_M': f(0.10, None, 0.30, 'u')}),
        'Bennu only': dict(options=one('101955')),
        'Ryugu only': dict(options=one('162173')),
        '1989 UQ, if it holds water': dict(options=one('65679')),
        'a target with 4 years per delivery, if one is found': dict(options=M.fixed_trip(4.0, N, 4.2)),
        'light mining gear (0.6-3 kg per t/yr of rock)': dict(inp={'a_rock': f(0.6, 1.3, 3.0)}),
        'heavy mining gear (8-30 kg per t/yr of rock)': dict(inp={'a_rock': f(8.0, 15.0, 30.0)}),
        'tug flies home on asteroid water, 600-1,200 s': dict(a_kw={'water_tug': True}),
        'tug carries 300 t, legs solved at that mass': dict(options=M.trips_for(load_table('legs-load-300.csv', KNOWN, rep), KNOWN, d['pick']), a_kw={'payload': 300.0}),
        'tug carries 600 t, legs solved at that mass, no 1996 FG3': dict(options=big, a_kw={'payload': 600.0}),
        'tugs of Phase 0 come free': dict(a_kw={'tug_free': True}),
        'development paid by others': dict(dev=False),
        'space hardware at a third of the price': dict(scale=('z_plant', 'z_vehicle')),
        'plant price also for tugs and landers': dict(same=True),
        '10 years of delivery': dict(years=10),
        '30 years of delivery': dict(years=30),
        'both sources favoured: LCROSS ice, light gear, development paid, 600 t tug': dict(
            inp={**lcross, 'a_rock': f(0.6, 1.3, 3.0)}, options=big, a_kw={'payload': 600.0}, dev=False),
    }
    res['readings'] = {}
    for name, o in readings.items():
        dd = with_inputs(**o.get('inp', {})) if o.get('inp') else dict(d)
        for k in o.get('scale', ()):
            dd[k] = dd[k] / 3
        if o.get('same'):
            dd['z_vehicle'] = dd['z_plant']
        dd['water_isp'] = np.random.default_rng(5).uniform(600, 1200, N)
        res['readings'][name] = {str(q): wins(*compare(dd, q, o.get('options', known), o.get('years', YEARS), o.get('a_kw'), o.get('dev', True)))
                                 for q in (20, 500, 10_000)}
    both = {q: [r[q]['asteroid_below_moon_pct'] for r in res['readings'].values()] for q in ('20', '500', '10000')}
    res['range_over_readings'] = {'asteroid_below_moon_pct': {q: [min(v), max(v)] for q, v in both.items()},
                                  'earth_cheapest_pct': {q: [min(x), max(x)] for q in both for x in [[r[q]['cheapest_pct']['earth'] for r in res['readings'].values()]]}}

    # break-even trip time between asteroid and Moon
    times = np.arange(1.0, 20.01, 0.5)
    res['break_even_trip'] = {}
    for label, dd in {'base': d, 'LCROSS ice': with_inputs(**lcross)}.items():
        for q in (20, 100, 500, 3000, 10_000):
            moon = M.moon(dd, q, YEARS)['cost']
            ast = np.stack([M.asteroid_best(dd, q, YEARS, M.fixed_trip(T, N))['cost'] for T in times])
            below = (ast < moon).mean(1) * 100
            star = np.where(ast[0] >= moon, times[0], np.where(ast[-1] < moon, times[-1], times[np.maximum((ast < moon).sum(0) - 1, 0)]))
            cross = next((float(t) for t, b in zip(times, below) if b < 50), None)
            res['break_even_trip'][f'{label}, {q} t/yr'] = {'per_draw_years': pct(star, 1), 'asteroid_below_moon_pct_at_years': {str(t): round(float(np.interp(t, times, below)), 1) for t in (2, 3, 4, 5, 6, 8, 12)},
                                                          'even_odds_at_years': cross}

    # break-even share of ice in the lunar ground, with the trips found here
    res['ice_share'] = {}
    for q in (100, 500, 10_000):
        ast = M.asteroid_best(d, q, YEARS, known)['cost']
        res['ice_share'][str(q)] = {str(g): share(ast < M.moon({**d, 'grade_M': np.full(N, g / 100)}, q, YEARS)['cost']) for g in (0.3, 0.5, 1, 2, 3, 4, 5.6, 8, 10, 15, 20, 30)}

    # break-even launch price against Earth
    prices = [300, 600, 1000, 1500, 2500, 4000, 6000, 10_000, 20_000, 40_000]
    res['launch_price'] = {}
    for q in (20, 100, 500, 3000, 10_000):
        row = {}
        for l in prices:
            dd = {**d, 'launch': np.full(N, float(l))}
            a, m, e = compare(dd, q, known)
            row[str(l)] = [share(a['cost'] < e['cost']), share(m['cost'] < e['cost']), share(np.minimum(a['cost'], m['cost']) < e['cost'])]
        res['launch_price'][str(q)] = row

    # water used at the asteroid
    res['used_at_the_asteroid'] = {}
    for q in (10, 20, 100, 300, 1000, 3000, 10_000):
        made, sent = M.local_use(d, q, YEARS, known[0])
        res['used_at_the_asteroid'][str(q)] = {'made_there_cheaper_pct': share(made < sent), 'made_usd_kg': pct(made), 'sent_usd_kg': pct(sent)}

    for label, dd in {'cheap launch, 200-900 $/kg': with_inputs(launch=f(200, 450, 900)), 'heavy mining gear': with_inputs(a_rock=f(8.0, 15.0, 30.0))}.items():
        res['used_at_the_asteroid'][label] = {str(q): share(np.less(*M.local_use(dd, q, YEARS, known[0]))) for q in (20, 100, 300, 3000)}

    # what decides it
    a, m, e = compare(d, 500, known)
    cols = [k for k in M.INPUTS]
    X = np.column_stack([d[k] for k in cols] + [a['T']])
    names = cols + ['years per delivery']
    res['influence'] = {}
    for label, y in {'asteroid over Moon': a['cost'] / m['cost'], 'best local over Earth': np.minimum(a['cost'], m['cost']) / e['cost']}.items():
        rho = [spearmanr(X[:, j], y)[0] for j in range(X.shape[1])]
        res['influence'][label] = {names[j]: round(float(rho[j]), 2) for j in np.argsort(-np.abs(rho))[:9]}

    # stability and second method
    other = with_inputs(seed=7, n=2 * N)
    res['stability'] = {'twice the draws, other seed': {str(q): wins(*compare(other, q, M.trips_for(table, KNOWN, other['pick']))) for q in (20, 500, 10_000)}}
    closed = M.asteroid(d, 500, YEARS, known[0])['cost']
    diff = np.array([M.asteroid_by_dates(d, i, 500, YEARS, known[0]) / closed[i] - 1 for i in range(200)])
    res['second_method'] = {'draws': 200, 'largest_difference_pct': round(100 * float(np.abs(diff).max()), 3)}
    res['demand_in_the_plan_t_per_year'] = {
        'Phase 0 as planned, delivered to SEL1': 0, 'water pilot at the asteroid (bom-0-6, only at a C-type target)': [10, 30],
        'make-up for a hydrogen loop at the asteroid (one design, not chosen)': [1, 20], 'option W-2, unfunded, at the asteroid': [100, 300],
        'tugs on water, desk study (Claude)': [3000, 15000], 'Phase 1 and 2 consensus documents': 'none stated'}
    json.dump(res, open(os.path.join(OUT, 'results.json'), 'w'), indent=1)
    if '-v' in sys.argv:
        print(json.dumps(res, indent=1))
    print(f'{time.time() - t0:.0f} s')


if __name__ == '__main__':
    main()
