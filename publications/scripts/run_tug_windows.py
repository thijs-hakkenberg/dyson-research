"""Tugs in regular service, from dense legs (A-046, rq-0-52, rq-0-89, CI-89, CI-90).

    python run_tug_windows.py --screen   # quick screen of all 58 targets, impulsive legs; four minutes; writes screen.json
    python run_tug_windows.py            # everything else from the stored legs; writes results.json

Needs the leg files of run_tug_legs.py in publications/data/tug-windows/dense-legs/.
"""

from __future__ import annotations

import csv
import itertools
import json
import os
import sys
import time

import numpy as np

import tug_windows as T
import water_trips as W

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, '..', 'data', 'tug-windows')
NEA = W.DATA
Y0 = 2000.0
STARTS = np.arange(2030.0, 2036.0, 0.25)
HORIZON = 30.0
RATE, LOAD = 1150.0, 225.0  # t a year and t per trip: middle of the ranges in phase0_chain_model.ChainSettings
day = lambda year: (year - Y0) * T.YEAR


def pct(x, k=2):
    x = np.asarray(x, float)
    x = x[np.isfinite(x)]
    return [round(float(v), k) for v in np.percentile(x, [10, 50, 90])] if len(x) else None


def table(name):
    return {r['pdes']: r for r in csv.DictReader(open(os.path.join(NEA, name)))}


def ranking():
    """The plan's order: most station places that close (5 km/s, 5 years), then the shortest cycle; targets known to lack metal are left out."""
    st, tg = table('targets-node-stations-direct-halo-120-c5-y5.csv'), table('targets.csv')
    ok = [t for t in st if tg[t]['metal_plausible'] != '0']
    return sorted(ok, key=lambda t: (-int(st[t]['sets_closing_of_8_with_1']), float(st[t]['best_cycle_yr_8'] or 99))), st, tg


def years_per_delivery(net, targets=None, rule='earliest', turns=None, starts=STARTS):
    """Per start: (years per delivery after the first, years to the first delivery, deliveries in 30 years, mean km/s of a round, waits)"""
    rows = []
    for s in starts:
        tr = net.run(day(s), day(s + HORIZON), rule=rule, turns=turns)
        if len(tr) < 2:
            rows.append([np.nan] * 6)
            continue
        ready = [day(s)] + [t.back + net.turn for t in tr[:-1]]
        rows.append([T.service(tr), (tr[0].back - day(s)) / T.YEAR, len(tr), np.mean([t.out_dv + t.in_dv for t in tr]),
                     np.mean([t.leave - r for t, r in zip(tr[1:], ready[1:])]) / T.YEAR, np.mean([t.depart - t.arrive for t in tr[1:]]) / T.YEAR])
    return np.array(rows)


def describe(net, **kw):
    r = years_per_delivery(net, **kw)
    return {'years_per_delivery': pct(r[:, 0]), 'years_to_first_delivery': pct(r[:, 1]), 'deliveries_in_30_years': pct(r[:, 2], 1), 'round_kms': pct(r[:, 3]),
            'wait_at_node_years': pct(r[:, 4]), 'at_asteroid_years': pct(r[:, 5])}


def screen():
    from run_tug_legs import elements_of
    order, st, tg = ranking()
    names, res, t0 = list(st), {}, time.time()
    el = elements_of(names)
    for n in names:
        L = T.impulsive_legs(el[n])
        row = {'synodic_years': round(float(T.synodic(el[n]['a'])), 2), 'metal_plausible': tg[n]['metal_plausible'], 'places_closing': int(st[n]['sets_closing_of_8_with_1'])}
        for cap in (5.0, 5.75):
            net = T.Network({n: T.usable(L, cap)})
            r = years_per_delivery(net, starts=STARTS[::2])[:, 0] if net.sets else [np.nan]
            row[f'{cap} km/s'] = {'single_cycle': round(float(T.single_cycle(net)), 2) if net.sets else None, 'service': pct(r)}
        res[n] = row
    json.dump({'made_by': 'run_tug_windows.py --screen', 'seconds': round(time.time() - t0), 'plan_ranking': order, 'targets': res},
              open(os.path.join(OUT, 'screen.json'), 'w'), indent=1)


if __name__ == '__main__' and '--screen' in sys.argv:
    screen()
    sys.exit()

from dataclasses import replace  # noqa: E402

import phase0_chain_model as C  # noqa: E402
from phase0_cost_risk import load_bom  # noqa: E402
from run_phase0_chain_v2 import run as chain_run  # noqa: E402
from run_tug_legs import CHECKS, EXTRA, PLAN_TEN, masses  # noqa: E402

LEG_DIR = os.path.join(OUT, 'dense-legs')
CAP = 5.0
CAPS = (3.5, 4.0, 4.5, 5.0, 5.25, 5.5, 5.75)
RUNS = (6.25, 10.0, 20.0)  # years of operation, as rq-0-61
COMMISSION = 1.5  # years before the plant makes its first tonne: middle of the chain model's 1-2
RESERVE = 2


def leg_file(name, tag=''):
    return os.path.join(LEG_DIR, name.replace(' ', '_') + (f'-{tag}' if tag else '') + '.csv.gz')


def net_of(legs, names, cap=CAP, moon=0.0, stay=T.STAY, turn=T.TURN):
    return T.Network({n: T.usable(legs[n], cap, moon) for n in names}, stay, turn)


def merge(*sets):
    return {k: np.concatenate([s[k] for s in sets]) for k in ('out', 'in')}


def every_other(legs, step=10.0):
    """The same legs on a grid of twice the step."""
    return {k: a[np.round((a[:, 0] - day(T.FIRST)) / step).astype(int) % 2 == 0] for k, a in legs.items()}


def median(net, **kw):
    x = years_per_delivery(net, **kw)[:, 0] if net.sets else np.array([np.nan])
    return round(float(np.nanmedian(x)), 2) if np.isfinite(x).any() else None


def per_target(legs, names, st, thin_net):
    from run_tug_legs import elements_of
    el, res = elements_of(names), {}
    old = W.load_legs()
    for n in names:
        a = el[n]['a']
        S = float(T.synodic(a))
        base = net_of(legs, [n])
        k = W.repeat_years(a, longest=10, slack=0.08)
        x = W.steady(W.flyable(W.tile(old[n], k, 12), W.Tug(dry_t=50.0), CAP, moon_dv=0.0), k, 60, 0) if k else []
        row = {'synodic_years': round(S, 2), 'legs': [len(legs[n]['out']), len(legs[n]['in'])], 'single_cycle_dense': round(float(T.single_cycle(base)), 2),
               'single_cycle_direct_stored': float(st[n]['best_cycle_yr_8'] or 'nan'), 'service_thin_legs': round(float(x[:, 0].mean()), 2) if len(x) else None,
               'service': describe(base), 'service_moon_30d_unloading': describe(net_of(legs, [n], moon=T.MOON_DV, turn=30.0)),
               'service_by_cap': {str(c): median(net_of(legs, [n], cap=c)) for c in CAPS},
               'service_by_cap_moon_30d': {str(c): median(net_of(legs, [n], cap=c, moon=T.MOON_DV, turn=30.0)) for c in CAPS},
               'next_leg_that_leaves': median(base, rule='next'),
               'work_90_120_180_days': [median(net_of(legs, [n], stay=s)) for s in (90.0, 120.0, 180.0)],
               'one_station': thin_net(n)}
        # exact plan against the earliest-return rule, and the same number of deliveries with least propellant
        same, saved, slow, kms = [], [], [], []
        for s in STARTS[::6]:
            early = base.run(day(s), day(s + HORIZON))
            m, plan = base.best_plan(day(s), day(s + HORIZON), dv_weight=1e-4)
            same.append(m == len(early))
            if len(early) > 1:
                slow.append(T.service(plan))
                kms.append(np.mean([t.out_dv + t.in_dv for t in plan]))
                saved.append(np.mean([t.out_dv + t.in_dv for t in early]) - np.mean([t.out_dv + t.in_dv for t in plan]))
        row['plan_equals_earliest_return'], row['kms_saved_per_round_by_plan'] = bool(all(same)), pct(saved)
        row['least_propellant_plan'] = {'years_per_delivery': pct(slow), 'round_kms': pct(kms)}
        res[n] = row
    return res


def grid_check():
    """Halve the date step, halve the flight-time step, try every way past the Moon: years per delivery at 5 km/s."""
    res = {}
    for n in CHECKS:
        base = T.read_legs(leg_file(n))[n]
        have = {tag: T.read_legs(leg_file(n, tag))[n] for tag in ('shift5', 'tof10', 'modes', 'orbit2048') if os.path.exists(leg_file(n, tag))}
        grids = {'20 days': every_other(base), '10 days': base}
        if 'shift5' in have:
            grids['5 days'] = merge(base, have['shift5'])
        if 'tof10' in have:
            grids['20 days, flight times every 10 days'] = have['tof10']
        if 'modes' in have:
            grids['20 days, five ways past the Moon'] = have['modes']
        if 'orbit2048' in have:
            grids['20 days, orbit of 2048 from Horizons'] = have['orbit2048']
        res[n] = {}
        for g, L in grids.items():
            net = net_of({n: L}, [n])
            res[n][g] = {'single_cycle': round(float(T.single_cycle(net)), 2), 'years_per_delivery': describe(net)['years_per_delivery']}
    return res


def by_load():
    """Years per delivery with 150, 225 and 300 t on board, each with its own legs: every other date, 2030 to 2048."""
    res = {}
    for n in CHECKS:
        L = every_other(T.read_legs(leg_file(n))[n])
        sets = {225: {k: a[a[:, 0] < day(2048.0)] for k, a in L.items()}}
        sets |= {q: T.read_legs(leg_file(n, f'load{q}'))[n] for q in (150, 300) if os.path.exists(leg_file(n, f'load{q}'))}
        res[n] = {}
        for q in sorted(sets):
            net = net_of({n: sets[q]}, [n])
            tr = [net.run(day(s), day(2050.0)) for s in STARTS[::3]] if net.sets else []
            res[n][f'{q} t'] = {'single_cycle': round(float(T.single_cycle(net)), 2) if net.sets else None, 'years_per_delivery': pct([T.service(t) for t in tr]) if tr else None}
    return res


def groups(legs, names, sizes=(2, 3)):
    """Tugs that may go to any of a set of targets, against taking turns, and against the simple rule."""
    single = {n: median(net_of(legs, [n])) for n in names}
    res = {'single': single}
    for k in sizes:
        rows = []
        for c in itertools.combinations(names, k):
            rows.append((median(net_of(legs, c), starts=STARTS[::3]), c))
        rows.sort()
        v = [r[0] for r in rows]
        best = rows[0][1]
        net = net_of(legs, best)
        res[f'{k} targets'] = {'sets': len(rows), 'years_per_delivery_over_sets': pct(v), 'best_set': best, 'best': describe(net),
                               'best_in_turns': min((median(net, turns=p) or 99) for p in itertools.permutations(best)),
                               'best_by_next_leg_that_leaves': median(net, rule='next'), 'best_moon_30d_unloading': describe(net_of(legs, best, moon=T.MOON_DV, turn=30.0)),
                               'share_of_sets_below_5_years': round(float(np.mean(np.array(v) < 5)), 2)}
    net = net_of(legs, names)
    res['all'] = {'targets': len(names), 'free_choice': describe(net), 'next_leg_that_leaves': describe(net, rule='next'),
                  'free_choice_moon_30d_unloading': describe(net_of(legs, names, moon=T.MOON_DV, turn=30.0))}
    # exact against the rule 'earliest return', free choice of target
    pairs = []
    for s in STARTS[::6]:
        pairs.append((net.best_plan(day(s), day(s + HORIZON))[0], len(net.run(day(s), day(s + HORIZON))), len(net.run(day(s), day(s + HORIZON), rule='next'))))
    res['all']['deliveries_exact_earliest_next'] = pairs
    return res


def one_station(legs, seed=46, reps=24):
    """Service with the station at one fixed place: legs thinned and charged as the direct solve of rq-0-52 found, drawn at random."""
    files = [os.path.join(NEA, f'node-legs-direct-halo-120-p{p}-c5-y5-legs.csv') for p in range(8)]
    outcomes = T.direct_outcomes(files)
    share = {k: round(float(np.isfinite(v[:, 0]).mean()), 2) for k, v in outcomes.items()}

    def f(name, caps=(5.0, 5.75), as_net=False):
        rng = np.random.default_rng(seed)
        res, thinned = {'legs_kept': share}, [T.thin(legs[name], outcomes, rng) for _ in range(reps)]
        for cap in caps:
            for label, kw in (('', {}), (' moon_30d', dict(moon=T.MOON_DV, turn=30.0))):
                v, s = [], []
                for L in thinned:
                    net = net_of({name: L}, [name], cap=cap, **kw)
                    v.append(np.nan if not net.sets else np.nanmedian(np.append(years_per_delivery(net, starts=STARTS[::4])[:, 0], np.nan)))
                    s.append(T.single_cycle(net) if net.sets else np.nan)
                res[f'{cap} km/s{label}'] = {'years_per_delivery': pct(v), 'single_cycle': pct(s), 'draws_without_service': round(float(np.mean(~np.isfinite(v))), 2)}
        return res
    return f


# --------------------------------------------------------------------------- the thrust rule (CI-90)

def leg_pairs(light, heavy, ratio, leg):
    """Rows (thrust fraction at the study mass, mass ratio, velocity change there, at the other mass or nan)."""
    return [(f, ratio, dv, heavy.get(k, np.nan)) for k, (f, dv) in light.items() if k[0] == leg]


def thrust_data():
    """Legs solved at two masses: metal targets (to fit) and the water targets of A-042 (to test)."""
    fit, test = [], []
    study = {'out': 175.0, 'in': 330.0}
    for load in (150, 300):
        m = dict(zip(('out', 'in'), masses(float(load))))
        for n in CHECKS:
            if os.path.exists(leg_file(n, f'load{load}')):
                rd = lambda p: {(r['leg'], r['depart_day'], r['tof_days'], r['revs'], r['burn_ms'], r['allowance_days']): (float(r['thrust_fraction']), float(r['dv_kms']))
                                for r in csv.DictReader(T.gzip.open(p, 'rt'))}
                b = {k: v[1] for k, v in rd(leg_file(n, f'load{load}')).items()}
                tried = lambda k: float(k[1]) < day(2048.0) and round((float(k[1]) - day(T.FIRST)) / 10.0) % 2 == 0 and (load > 225 or k in b)
                a = {k: v for k, v in rd(leg_file(n)).items() if tried(k)}  # for the lighter load other flight times were tried: solved pairs only
                for leg in ('out', 'in'):
                    fit += leg_pairs(a, b, m[leg] / study[leg], leg)
    wd = os.path.join(HERE, '..', 'data', 'water-trips')
    rd = lambda f: {(r['leg'], r['target'], r['burn_ms'], r['budget_days'], r['depart_year'], r['tof_days'], r['revs']): (float(r['thrust_fraction']), float(r['low_thrust_kms']))
                    for r in csv.DictReader(open(os.path.join(wd, f)))}
    a = rd('legs-water.csv')
    for f, mo, mi in (('legs-load-300.csv', 175.0, 435.0), ('legs-load-600.csv', 241.0, 799.0)):
        b = {k: v[1] for k, v in rd(f).items()}
        known = {k[1] for k in b}
        aa = {k: v for k, v in a.items() if k[1] in known}
        for leg, r in (('out', mo / 175.0), ('in', mi / 330.0)):
            if r != 1:
                test += leg_pairs(aa, b, r, leg)
    return np.array(fit), np.array(test)


def judge(d, rule, cap=5.0):
    """Of the legs a rule allows under the cap: share that exists when solved again (at any cost, and under the cap), and its error in velocity change."""
    f, r, dv, true = d.T
    legs = np.column_stack([np.arange(len(d)), np.zeros(len(d)), dv, f])
    if rule == 'ratio':
        ok = (f * r <= 0.95) & (dv <= cap)
        said = dv
    else:
        said = dv * (1 + C.LOSS_C * (f * r) ** C.LOSS_P) / (1 + C.LOSS_C * f ** C.LOSS_P)
        ok = (f * r * said / dv <= C.LOSS_MAX) & (said <= cap)
    sol = np.isfinite(true)
    err = (true - said)[ok & sol]
    real = sol & (np.nan_to_num(true, nan=99.0) <= cap)
    return {'legs': len(d), 'allowed': int(ok.sum()), 'of_which_solved': round(float(sol[ok].mean()), 2), 'of_which_within_cap': round(float(real[ok].mean()), 2),
            'share_of_real_legs_allowed': round(float(ok[real].mean()), 2), 'extra_kms_beyond_rule': pct(err)}


def fit_loss(d):
    """Least absolute error over a grid of (c, p) on the legs solved at both masses, for a heavier tug."""
    f, r, dv, true = d[np.isfinite(d[:, 3])].T
    best = min(((np.abs(true / dv - (1 + c * (f * r) ** p) / (1 + c * f ** p)).mean(), c, p) for c in np.arange(0.2, 3.01, 0.1) for p in np.arange(1.0, 5.01, 0.5)))
    return {'mean_abs_error': round(float(best[0]), 4), 'c': round(float(best[1]), 1), 'p': float(best[2])}


# --------------------------------------------------------------------------- fleet and cost

def fleet_rows(net, names, years, starts=np.arange(2033.0, 2043.0, 0.5), rate=RATE):
    """Per plant start: (tugs to carry off all output that can be home in time, tonnes home, years to first delivery after the start of operations)"""
    rows = []
    for s in starts:
        f = T.fleet_for_plants(net, names, day(s), years - COMMISSION, rate, LOAD)
        rows.append((f['fleet'], f['loads'] * LOAD, f['first'] + COMMISSION, f['lag']))
    return np.array(rows, float)


def service_rows(net, names, years):
    """Rows for ChainSettings.service: tug time per load that gives this fleet, velocity changes, and the lag that gives these deliveries."""
    d = [t for s in STARTS[::4] for t in net.run(day(s), day(s + HORIZON), turns=None)]
    o, i = np.mean([t.out_dv for t in d]), np.mean([t.in_dv for t in d])
    r = fleet_rows(net, names, years)
    return [((max(f, 1) - 0.5) / (RATE / LOAD), o, i, min(years - COMMISSION - tonnes / RATE, years)) for f, tonnes, _, _ in r]


def chain(bom, rows, years):
    s = C.ChainSettings(replacements=True, service=tuple(map(tuple, rows)), ops_years=(years, years), tug_reserve=RESERVE)
    r = chain_run(bom, s)
    return {k: r[k] for k in ('fleet', 'delivered_kt', 'cost_0B_B', 'per_kg', 'import_ratio', 'propellant_t_per_yr')} | {'ratio_to_earth': r['ratio_to_earth']['P50']}


def archived(bom, years, **kw):
    """The chain model as archived for the bet: one station (place 0), 5 km/s, five years."""
    s = C.ChainSettings(trajectory='optimised', replacements=True, flyby_legs=os.path.join(NEA, 'legs-direct-halo-120-p0-c5-y5.csv'), flyby_burns_ms=(150, 300),
                        leg_cap=5.0, max_cycle_years=5.0, ops_years=(years, years), **kw)
    r = chain_run(bom, s)
    return {k: r[k] for k in ('targets', 'cycle_yr', 'fleet', 'delivered_kt', 'cost_0B_B', 'per_kg', 'import_ratio', 'propellant_t_per_yr')} | {'ratio_to_earth': r['ratio_to_earth']['P50']}


def fleet_and_cost(legs, sets, bom, **kw):
    """sets: {label: list of target groups}. Every group is one way to run Phase 0; the draw is over groups and plant starts."""
    res = {}
    for label, gs in sets.items():
        nets = [(g, net_of(legs, g, **kw)) for g in gs]
        res[label] = {'groups': [list(g) for g in gs]}
        for y in RUNS:
            f = np.concatenate([fleet_rows(n, g, y) for g, n in nets])
            rows = [r for g, n in nets for r in service_rows(n, g, y)]
            res[label][f'{y} yr'] = {'working_tugs': pct(f[:, 0], 1), 'tonnes_home': pct(f[:, 1], 0), 'first_delivery_year': pct(f[:, 2]), 'chain': chain(bom, rows, y)}
    return res


def fleet_one_station(legs, sets, bom, seed=47, reps=6, **kw):
    """As fleet_and_cost, with the station at one fixed place: the terms of the archived bet (place 0). Legs drawn at random per group, see one_station."""
    outcomes = T.direct_outcomes([os.path.join(NEA, f'node-legs-direct-halo-120-p{p}-c5-y5-legs.csv') for p in range(8)])
    rng, res = np.random.default_rng(seed), {}
    for label, gs in sets.items():
        nets = []
        for g in gs:
            for _ in range(reps):
                net = net_of({n: T.thin(legs[n], outcomes, rng) for n in g}, list(g), **kw)
                if net.sets:
                    nets.append((g, net))
        res[label] = {'groups': [list(g) for g in gs], 'draws': len(nets), 'years_per_delivery': pct(np.concatenate([years_per_delivery(n, starts=STARTS[::4])[:, 0] for _, n in nets]))}
        for y in RUNS:
            f = np.concatenate([fleet_rows(n, g, y) for g, n in nets])
            rows = [r for g, n in nets for r in service_rows(n, g, y)]
            res[label][f'{y} yr'] = {'working_tugs': pct(f[:, 0], 1), 'tonnes_home': pct(f[:, 1], 0), 'first_delivery_year': pct(f[:, 2]), 'chain': chain(bom, rows, y)}
    return res


def count_targets(dense, tg):
    """How many of the 58 targets of the bet serve a tug well, from the quick screen, set against the dense legs where both exist."""
    path = os.path.join(OUT, 'screen.json')
    if not os.path.exists(path):
        return None
    sc = json.load(open(path))['targets']
    mid = {n: r['5.0 km/s']['service'][1] if r['5.0 km/s']['service'] else np.nan for n, r in sc.items()}
    both = [(mid[n], dense[n]['service']['years_per_delivery'][1]) for n in dense if n in mid and dense[n]['service']['years_per_delivery']]
    err = np.array([d - m for m, d in both])
    shift = float(np.nanmedian(err))
    metal = [n for n in sc if tg[n]['metal_plausible'] != '0']
    est = {n: dense[n]['service']['years_per_delivery'][1] if n in dense else mid[n] + shift for n in metal}
    return {'dense_minus_screen_years': pct(err), 'metal_not_excluded': len(metal), 'service_years': pct(list(est.values())),
            'at_most': {str(y): sum(v <= y for v in est.values()) for y in (4.5, 5.0, 5.5, 6.0)},
            'at_most_5_and_closing_from_half_the_places': [n for n, v in est.items() if v <= 5.0 and sc[n]['places_closing'] >= 4],
            'synodic_above_4.3_years': sum(sc[n]['synodic_years'] >= 4.3 for n in metal),
            'expected_with_one_station': {str(y): round(sum(sc[n]['places_closing'] / 8 for n, v in est.items() if v <= y), 1) for y in (5.0, 5.5, 6.0, 99)},
            'service_by_synodic': {'below 4.3': pct([est[n] for n in metal if sc[n]['synodic_years'] < 4.3]), 'above 4.3': pct([est[n] for n in metal if sc[n]['synodic_years'] >= 4.3])}}


def main():
    t0 = time.time()
    order, st, tg = ranking()
    names = [n for n in PLAN_TEN if os.path.exists(leg_file(n))]
    extra = [n for n in EXTRA if os.path.exists(leg_file(n))]
    legs = T.read_legs(*[leg_file(n) for n in names + extra])
    bom = load_bom()
    res = {'made_by': 'publications/scripts/run_tug_windows.py', 'plan_ten': names, 'rule_gives': order[:10], 'extra': extra, 'payload_t': LOAD, 'rate_t_per_yr': RATE}
    station = one_station(legs)
    res['targets'] = per_target(legs, names + extra, st, station)
    ten = [res['targets'][n] for n in names]
    mid = lambda k: pct([r[k]['years_per_delivery'][1] for r in ten])
    res['ten_targets'] = {'single_cycle': pct([r['single_cycle_dense'] for r in ten]), 'service': mid('service'), 'service_moon_30d_unloading': mid('service_moon_30d_unloading'),
                          'service_thin_legs': pct([r['service_thin_legs'] or np.nan for r in ten]),
                          'service_by_cap': {str(c): pct([r['service_by_cap'][str(c)] or np.nan for r in ten]) for c in CAPS},
                          'one_station': pct([r['one_station']['5.0 km/s']['years_per_delivery'][1] if r['one_station']['5.0 km/s']['years_per_delivery'] else np.nan for r in ten]),
                          'one_station_moon_30d': pct([r['one_station']['5.0 km/s moon_30d']['years_per_delivery'][1] if r['one_station']['5.0 km/s moon_30d']['years_per_delivery'] else np.nan for r in ten])}
    res['grid_check'] = grid_check()
    res['by_load'] = by_load()
    res['groups'] = groups(legs, names)
    fit, test = thrust_data()
    if len(fit):
        res['thrust_rule'] = {'fit': fit_loss(fit[fit[:, 1] > 1]), 'used': [C.LOSS_C, C.LOSS_P, C.LOSS_MAX],
                              'fit_data_heavier': {r: judge(fit[fit[:, 1] > 1], r) for r in ('ratio', 'loss')}, 'fit_data_lighter': {r: judge(fit[fit[:, 1] < 1], r) for r in ('ratio', 'loss')},
                              'water_targets_300t': {r: judge(test[(test[:, 1] > 1) & (test[:, 1] < 1.35)], r) for r in ('ratio', 'loss')},
                              'water_targets_600t': {r: judge(test[test[:, 1] > 1.35], r) for r in ('ratio', 'loss')}}
    res['chain_archived'] = {f'{y} yr': {'ratio': archived(bom, y), 'loss': archived(bom, y, thrust_rule='loss')} for y in RUNS}
    # best targets for regular service: chosen on the median over starts, legs charged with the Moon's gravity and unloading
    rank = sorted(names + extra, key=lambda n: res['targets'][n]['service_moon_30d_unloading']['years_per_delivery'][1] if res['targets'][n]['service_moon_30d_unloading']['years_per_delivery'] else 99)
    res['best_for_service'] = rank
    pair = list(res['groups']['2 targets']['best_set'])
    sets = {'one target, any of the ten': [[n] for n in names], 'one target, one of the three best': [[n] for n in rank[:3]], 'best pair, plant split': [pair],
            'best pair without Apophis, plant split': [min((c for c in itertools.combinations([n for n in names if n != '99942'], 2)), key=lambda c: median(net_of(legs, c), starts=STARTS[::3]))]}
    res['fleet_and_cost'] = fleet_and_cost(legs, sets, bom)
    res['fleet_and_cost_moon_30d'] = fleet_and_cost(legs, sets, bom, moon=T.MOON_DV, turn=30.0)
    res['fleet_and_cost_cap_4_kms'] = fleet_and_cost(legs, sets, bom, cap=4.0)
    at_one = sorted(names + extra, key=lambda n: (res['targets'][n]['one_station']['5.0 km/s moon_30d']['years_per_delivery'] or [99, 99])[1])
    res['best_for_service_one_station'] = at_one
    sets1 = {'one target, any of the ten': [[n] for n in names], 'one target, one of the three best': [[n] for n in at_one[:3]],
             'pair of the best two': [at_one[:2]], 'pair of the best two without Apophis': [[n for n in at_one if n != '99942'][:2]]}
    res['fleet_one_station'] = fleet_one_station(legs, sets1, bom)
    res['fleet_one_station_moon_30d'] = fleet_one_station(legs, sets1, bom, moon=T.MOON_DV, turn=30.0)
    res['station_and_screen'] = count_targets(res['targets'], tg)
    res['seconds'] = round(time.time() - t0)
    json.dump(res, open(os.path.join(OUT, 'results.json'), 'w'), indent=1, default=float)
    print(json.dumps(res['ten_targets'], indent=1), res['seconds'], 's')


if __name__ == '__main__':
    main()
