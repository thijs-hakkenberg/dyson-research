"""A-077, A-078, A-079: python run_thirteenth_batch.py [cost] [test] [hold]. About a minute."""
import json, os, sys, time, warnings
from multiprocessing import Pool
import numpy as np
import first_step_model as F
import moon_growth_model as G
import site_model as S

warnings.filterwarnings('ignore')
HERE = os.path.dirname(os.path.abspath(__file__))
q = lambda v, d=1: [round(float(x), d) for x in np.nanpercentile(v, [10, 50, 90])]


def save(name, r):
    json.dump(r, open(os.path.join(HERE, '..', 'data', name, 'results.json'), 'w'), indent=1)
    print(name)
    for k, v in r.items():
        print(' ', k, json.dumps(v))


def cost():
    p = F.money()
    r, big = {}, F.start(2400, p)
    for s in (300, 500, 700, 1000, 2400):
        x = F.start(s, p)
        ok = np.isfinite(x['years'])
        ratio, save_y = (x['total'] / big['total'])[ok], ((big['total'] - x['total']) / x['years'])[ok & (x['years'] > 0)]
        r[f'{s} t'] = dict(grows=round(float(ok.mean()), 2), years=q(x['years']), billion={k: q(x[k] / 1e9) for k in ('dev', 'machines', 'landing', 'imports', 'ops', 'total')}, of_the_large=q(ratio, 2), under_half=round(float((ratio < 0.5).mean()), 2),
                           worth_of_a_year_at_which_equal=q(save_y / 1e9) if s < 2400 else None)
    x = F.start(500, p)
    for lab, a, b in (('development the same for both', F.start(500, p, dev_same=True), big),
                      ('operation three times', *[F.start(s, {**p, 'ops': 3 * p['ops']}) for s in (500, 2400)]),
                      ('machines at a fifth of the price', *[F.start(s, {**p, 'fab': p['fab'] / 5, 'dev': p['dev'] / 5}) for s in (500, 2400)]),
                      ('no learning', *[F.start(s, {**p, 'learn': 0 * p['learn'] + 1}) for s in (500, 2400)])):
        r[f'500 t, {lab}'] = dict(billion=q(a['total'] / 1e9), large=q(b['total'] / 1e9), of_the_large=q(a['total'] / b['total'], 2), under_half=round(float((a['total'] / b['total'] < 0.5).mean()), 2), worth_of_a_year=q((b['total'] - a['total']) / a['years'] / 1e9))
    save('first-factory-cost', r)


SETS = {'machine shop': ['machining', 'robots'], 'shop with foundry, mill and motors': ['machining', 'robots', 'casting', 'rolling', 'motors'], 'refinery': ['refining'], 'halls': ['halls'], 'refinery and halls': ['refining', 'halls'],
        'refinery, halls and power': ['refining', 'halls', 'power'], 'all lines': ['refining', 'casting', 'rolling', 'machining', 'motors', 'robots', 'power', 'halls']}


def _t(a):
    lab, lines, kw = a
    return lab, {k: round(v, 2) for k, v in F.test(lines, **kw).items()}


def test():
    jobs = [(k, v, {}) for k, v in SETS.items()]
    jobs += [('refinery and halls, start-up time too', SETS['refinery and halls'], dict(delay_too=True)), ('all lines, start-up time too', SETS['all lines'], dict(delay_too=True)),
             ('refinery and halls, error 40%', SETS['refinery and halls'], dict(scale=(0.4, 0.4, 0.4))), ('refinery and halls, error in common', SETS['refinery and halls'], dict(corr=True))]
    with Pool(6) as pool:
        r = dict(pool.map(_t, jobs, chunksize=1))
    _, _, d = F.prior()
    r['doubling before any test, years'] = q(d, 2)
    for k, v in SETS.items():
        e = F.explained(v)
        r[f'{k}: perfect test'] = dict(explained=round(e[0], 2), after=round(e[1], 2))
    r['share of draws up to 1.5 and from 3 years'] = [round(float((d <= 1.5).mean()), 2), round(float((d >= 3).mean()), 2)]
    r['luck of the stops, one year'] = round(F.chance_error(), 3)
    r['luck of the stops, three months'] = round(F.chance_error(91), 3)
    save('earth-test', r)


def hold():
    a, b = F.hold()
    r = {'from iron furnaces': q(a, 2), 'from its own losses': q(b, 2), 'over half, iron furnaces': round(float((a > 0.5).mean()), 2), 'over half, own losses': round(float((b > 0.5).mean()), 2), 'kW per t of melt, iron furnace': round(F.IRON['kwh'] / 8766 / 60, 1)}
    pole = S.factory('lunar pole')
    r['pole'] = q(pole, 2)
    for lab, h in (('assumed in A-074', (0.03, 0.10, 0.25)), ('iron furnaces', tuple(np.percentile(a, [5, 50, 95]))), ('own losses', tuple(np.maximum(np.percentile(b, [5, 50, 95]), 0.01))), ('half', (0.499, 0.5, 0.501)), ('aluminium cells, 30-50%', (0.30, 0.40, 0.50))):
        for w in ('melt', 'reactor'):
            f, add, kw = G.night(w, hold=h)
            r[f'{lab}, {w}'] = dict(output=q(f, 2), of_the_pole=q(f / pole, 2), under_half=round(float((f < pole / 2).mean()), 2), added_t=q(add, 0), kw=q(kw, 0))
    save('furnace-hold', r)


if __name__ == '__main__':
    for k, g in dict(cost=cost, test=test, hold=hold).items():
        if k in sys.argv or len(sys.argv) == 1:
            t0 = time.time(); g(); print(f'  {time.time() - t0:.0f} s')
