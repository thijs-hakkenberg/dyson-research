"""A-080, A-081, A-082: python run_fourteenth_batch.py [plants] [test] [ship]. About a minute, 6 processes."""
import json, os, sys, time, warnings
from multiprocessing import Pool
import numpy as np
import building_order_model as B
import first_step_model as F
import second_look_model as K

warnings.filterwarnings('ignore')
HERE = os.path.dirname(os.path.abspath(__file__))
q = lambda v, d=1: [round(float(x), d) for x in np.nanpercentile(v, [10, 50, 90])]


def save(name, r):
    json.dump(r, open(os.path.join(HERE, '..', 'data', name, 'results.json'), 'w'), indent=1)
    print(name)
    for k, v in r.items():
        print(' ', k, json.dumps(v))


def plants():
    x = K.plants()
    r = {k: q(v, 3) for k, v in x.items()}
    for k, a, b in (('steel works over our lines from ore to sheet', 'steel', 'ore_to_sheet'), ('car works over our halls', 'cars', 'halls'), ('whole, steel route over list', 'by_steel', 'list'), ('whole, aluminium route over list', 'by_aluminium', 'list')):
        y = x[a] / x[b]
        r[k] = dict(ratio=q(y, 2), over_2=round(float((y > 2).mean()), 2), under_half=round(float((y < 0.5).mean()), 2))
    y = (x['pot'] + x['alumina']) / x['refining']
    r['alumina works and pot over our refinery'] = dict(ratio=q(y, 2), over_2=round(float((y > 2).mean()), 2), under_half=round(float((y < 0.5).mean()), 2))
    for e in (0.6, 0.75, 0.9):
        keep, K.SIZE_EXP = K.SIZE_EXP, (e - 0.001, e, e + 0.001)
        z = K.plants()
        K.SIZE_EXP = keep
        r[f'exponent {e}'] = dict(steel_route=q(z['by_steel'] / z['list'], 2), aluminium_route=q(z['by_aluminium'] / z['list'], 2))
    for k in ('list', 'by_steel', 'by_aluminium'):
        r[f'doubling without delay, years, {k}'] = q(np.log(2) / np.maximum(B.SHARE / B.CLOSURE / x[k] - B.WEAR, 1e-6), 2)
    save('plant-weights', r)


def _s(a):
    e, c, rock = K.refinery_test(*a)
    m = float(np.median(e))
    t = F.test(['refining'], scale=(m, m, m), cases=200)
    return f'{a[0]} t, {a[1]} months', dict(error=q(e, 2), over_40=round(float((e > 0.4).mean()), 2), million=q(c / 1e6, 0), over_1_billion=round(float((c > 1e9).mean()), 2), rock_t=round(rock, 1), range_left=round(t['after'], 2), sorted_right=round(t['sorted_right'], 2))


def _p(a):
    lab, size, late, kw = a
    return lab, K.ship(size, late, **kw)


def test(pool):
    save('refinery-test', dict(pool.map(_s, [(s, m) for s in (0.05, 0.3, 1.0, 3.0, 7.0) for m in (12,)] + [(1.0, 3), (1.0, 36), (0.3, 36)], chunksize=1)))


def ship(pool):
    LATE = {'rolling': ('rolling',), 'machining': ('machining',), 'motors': ('motors',), 'casting': ('casting',), 'rolling, machining': ('rolling', 'machining'), 'rolling, machining, motors': ('rolling', 'machining', 'motors'), 'all four': ('rolling', 'machining', 'motors', 'casting')}
    jobs = [(f'{s} t whole', s, (), {}) for s in (300, 400, 500, 700)]
    jobs += [(f'{s} t, later: {k}', s, v, {}) for k, v in LATE.items() for s in (100, 150, 200, 300, 500)]
    jobs += [(f'{s} t, later: rolling, sent when {b:.0%} busy', s, ('rolling',), dict(busy=b)) for b in (0.25, 1.0) for s in (200, 300)]
    jobs += [('300 t whole, development as for 500 t', 300, (), dict(dev_size=500)), ('200 t, later: rolling, 25% busy, development as for 500 t', 200, ('rolling',), dict(busy=0.25, dev_size=500)),
             ('150 t, later: rolling, machining, development as for 500 t', 150, ('rolling', 'machining'), dict(dev_size=500)), ('150 t, later: rolling, machining, sent when 25% busy', 150, ('rolling', 'machining'), dict(busy=0.25)),
             ('150 t, later: rolling, machining, 25% busy, development as for 500 t', 150, ('rolling', 'machining'), dict(busy=0.25, dev_size=500))]
    out = dict(pool.map(_p, jobs, chunksize=1))
    base, r = out['500 t whole'], {}
    for k, v in out.items():
        x = v['dollars'] / base['dollars']
        r[k] = dict(grows=round(v['grows'], 2), billion=q(v['dollars'] / 1e9), of_500_whole=q(x, 2), saves_a_fifth=round(float((x < 0.8).sum() / len(x)), 2), years=q(v['years']), earth_t=q(v['earth'], 0))
    save('shipping-order', r)


if __name__ == '__main__':
    with Pool(6) as pool:
        for k, g in dict(plants=plants, test=lambda: test(pool), ship=lambda: ship(pool)).items():
            if k in sys.argv or len(sys.argv) == 1:
                t0 = time.time(); g(); print(f'  {time.time() - t0:.0f} s')
