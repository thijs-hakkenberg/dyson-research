"""A-083, A-084: python run_fifteenth_batch.py. Some seconds."""
import json, os
import numpy as np
import size_rule_model as Z

HERE = os.path.dirname(os.path.abspath(__file__))
q = lambda v, d=2: [round(float(x), d) for x in np.nanpercentile(v, [10, 50, 90])]


def save(name, r):
    json.dump(r, open(os.path.join(HERE, '..', 'data', name, 'results.json'), 'w'), indent=1)
    print(name)
    for k, v in r.items():
        print(' ', k, json.dumps(v))


def rule():
    r = {}
    for k, p in Z.MACHINES.items():
        h = len(p) // 2
        r[k] = {a: round(b, 2) for a, b in Z.fit(p).items()} | dict(small_half=round(Z.fit(p[:h])['b'], 2), large_half=round(Z.fit(p[h:])['b'], 2), n=len(p))
    b = [Z.fit(p)['b'] for p in Z.MACHINES.values()]
    c = [Z.fit(p)['b'] for k, p in Z.MACHINES.items() if k != 'forging press']
    r['without presses'] = [round(float(np.mean(c)), 2), round(float(np.std(c, ddof=1)), 2), round(float(np.median(c)), 2)]
    r['mean and spread over kinds'] = [round(float(np.mean(b)), 2), round(float(np.std(b, ddof=1)), 2), round(float(np.median(b)), 2)]
    for lab, kw in (('drawn from the machines', {}), ('the same, no machines side by side', dict(parallel=False)), *((f'exponent {e}', dict(e=e)) for e in (0.6, 0.7, 0.75, 0.8, 0.9))):
        x = Z.whole(**kw)
        r[lab] = dict(e=q(x['e'])) | {k: dict(over_list=q(x[k]), over_2=round(float((x[k] > 2).mean()), 2), under_half=round(float((x[k] < 0.5).mean()), 2)) for k in ('steel', 'aluminium')}
    save('size-rule', r)


def cost():
    r = {}
    f = lambda x: dict(grows=round(x['grows'], 2), small=q(x['small'] / 1e9, 1), large=q(x['large'] / 1e9, 1), ratio=q(x['ratio']), over_half=round(float(np.nanmean(x['ratio'] > 0.5)), 2), years=q(x['years'], 1), year_worth=q(x['year_worth'] / 1e9, 1), before_first_output=q(x['before_first_output'] / 1e9, 1))
    r['A-077, exponent 0.3-0.7'] = f(Z.first_factory(way='as before', exp=None))
    for size in (500, 700, 1000):
        for way in ('as before', 'larger', 'copies'):
            r[f'{size} t, {way}'] = f(Z.first_factory(size, way))
    for e in (0.7, 0.75, 0.8):
        for size in (500, 700, 1000):
            light = (size / 2400) ** (1 - e)
            for way in ('larger', 'copies'):
                r[f'{size} t, {way}, small machines heavier (rule {e}, worth {light:.2f})'] = f(Z.first_factory(size, way, light=light))
    save('development-cost', r)


if __name__ == '__main__':
    rule(); cost()
