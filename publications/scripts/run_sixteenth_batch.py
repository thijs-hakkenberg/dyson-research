"""A-086, A-087: python run_sixteenth_batch.py. Under a minute, 6 processes."""
import json, os
from multiprocessing import Pool
import numpy as np
import size_growth_model as G

HERE = os.path.dirname(os.path.abspath(__file__))
q = lambda v, d=1: [round(float(x), d) for x in np.percentile(v, [10, 50, 90])]


def save(name, r):
    json.dump(r, open(os.path.join(HERE, '..', 'data', name, 'results.json'), 'w'), indent=1)
    print(name)
    for k, v in r.items():
        print(' ', k, json.dumps(v))


def _g(a):
    lab, size, goals, kw = a
    x = G.grow(size, goals, **kw)
    r = {}
    for g, v in x.items():
        f = np.isfinite(v['years'])
        r[f'{g:g} factories'] = dict(reach=round(float(f.mean()), 3), years=q(np.where(f, v['years'], 999)), t=q(v['t'][f], 0), earth_t=q(v['earth'][f], 0))
    return lab, r


if __name__ == '__main__':
    J = [(f'{s} t, {"rule" if r else "list"}', s, (1.0,), dict(rule=r)) for r in (False, True) for s in (300, 400, 500, 600, 700, 1000)]
    J += [(f'large site, {k}', 2400, (8.0, 64.0), kw) for k, kw in {'list': dict(rule=False), 'rule': {}, 'rule, gains stop at the list': dict(top=1), 'rule, gains to 10 times': dict(top=10), 'rule, gains to 64 times': dict(top=64)}.items()]
    with Pool(6) as p:
        save('size-growth', dict(p.map(_g, J, chunksize=1)))
    r = {w: dict(billion=q(G.year(w) / 1e9), over_5=round(float((G.year(w) > 5e9).mean()), 2)) for w in ('nobody buys', 'forty_sold', 'all_sold')}
    for s, l in ((500, 0.68), (700, 0.73)):
        for f in (0.0, 0.1, 0.3, 0.6, None):
            t = G.tie(s, l, fail=f)
            t = t[np.isfinite(t)]
            r[f'break-even {s} t, failure {f if f is not None else "drawn"}'] = q(t / 1e9)
    save('year-value', r)
