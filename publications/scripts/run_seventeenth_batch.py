"""A-014 and A-009: python run_seventeenth_batch.py [package] [throw] [cost]. About a minute, 6 processes."""
import json, os, sys, time, warnings
from multiprocessing import Pool
import numpy as np
import lunar_package_model as L

warnings.filterwarnings('ignore')
HERE = os.path.dirname(os.path.abspath(__file__))
q = lambda v, d=2: [round(float(x), d) for x in np.percentile(v, [10, 50, 90])]


def save(name, r):
    json.dump(r, open(os.path.join(HERE, '..', 'data', name, 'results.json'), 'w'), indent=1)
    print(name)
    for k, v in r.items():
        print(' ', k, json.dumps(v))


def package():
    r = {}
    for k in L.PORE:
        x = L.package(k)
        r[k] = {a: (q(v) if a in ('diameter', 'length', 'tension', 'skin to core, K') else dict(stress_over_allowed=q(v, 3), breaks=round(float((v > 1).mean()), 3))) for a, v in x.items()}
    r['stop at 100 g, m; pressure on a wall, MPa'] = L.stop()
    save('lunar-package', r)


def _t(a):
    lat, d = a
    e, s = L.steepness(lat, d)
    return f'{lat} deg, {d} days', dict(track_rises_deg=e, **({k: round(v, 3) for k, v in s.items()} if s else {}))


def throw():
    with Pool(6) as p:
        r = dict(p.map(_t, [(l, d) for l in (0, 10, 20, 30, 45, 60, 75, 85, 89) for d in (1, 2, 3, 8)], chunksize=1))
    r['level throw from the north pole'] = {v: L.level_from_pole(v) for v in (2.35, 2.36, 2.38, 2.40, 2.45)}
    save('polar-throw', r)


def cost():
    r = {}
    for lab, kw in {'schedule model, growth 1.3': {}, 'schedule model, growth 1.5': dict(growth=(1.5, 2.5)), 'the same, no management line': dict(manage=(0.0, 1e-9, 2e-9)), 'schedule model, no growth': dict(growth=None), **{f'{y} years, growth 1.3': dict(years=y) for y in (5, 7, 9, 11, 13, 15)}}.items():
        c, y = L.phase0a(**kw)
        r[lab] = dict(years=q(y, 1), billion=[round(float(x) / 1e9, 1) for x in np.percentile(c, [10, 50, 80, 90])], at_most_16=round(float((c <= 16e9).mean()), 2), a_year=q(c / y / 1e9))
    save('phase0a-cost', r)


if __name__ == '__main__':
    for k, f in dict(package=package, throw=throw, cost=cost).items():
        if k in sys.argv or len(sys.argv) == 1:
            t0 = time.time(); f(); print(f'  {time.time() - t0:.0f} s')
