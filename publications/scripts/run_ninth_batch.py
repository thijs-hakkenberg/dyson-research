"""All figures of the ninth batch (A-065, A-066, A-067): writes results.json of each study. Under a minute."""
import json, os, time
import numpy as np
import building_order_model as B
import metal_asteroid_model as A
import metal_sorting_model as K

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'data')
q = lambda x, d=2: [round(float(v), d) for v in np.percentile(x, [10, 50, 90])]


def save(name, r):
    json.dump(r, open(os.path.join(OUT, name, 'results.json'), 'w'), indent=1)
    print(name)
    for k, v in r.items():
        print(' ', k, json.dumps(v))


def asteroids():
    r = {f'within {y} years' if y else 'any round trip': A.table(y) for y in (5.0, 5.5, 6.0, None)}
    for h in (0.08, 0.15, 0.23, 0.29):
        r[f'share of H {h}'] = {'5 years': A.table(5.0, h=h), 'any': A.table(None, h=h)}
    for y in (5.0, 5.5, 6.0, None):
        r['with kind L counted, ' + (f'within {y} years' if y else 'any round trip')] = A.table(y, with_l=True)
    r['known kinds'] = {k: v[1:] for k, v in A.KNOWN.items()}
    b = json.load(open(os.path.join(OUT, 'metal-asteroids', 'brightness.json')))
    s = A.screen()
    openk = [k for k in s if A.KNOWN.get(k, ('?',))[0] not in ('no', 'L')]
    r['open kinds'] = len(openk)
    for v in (18, 19, 20, 21, 22):
        r[f'open kinds brighter than V {v} before 2037'] = sum(bool(b[k]) and b[k]['brightest'] <= v for k in openk)
    r['calendar: open kinds, V at most 19, date and V'] = {k: [b[k]['date'], round(b[k]['brightest'], 1), A.DENSE.get(k) or f"about {s[k]['5.0 km/s']['service'][1] + 0.75:.1f}", s[k]['places_closing']]
                                                            for k in sorted(openk, key=lambda k: b[k]['date'][:4] + k) if b[k] and b[k]['brightest'] <= 19}
    r['open kinds that matter most'] = {k: [b[k]['date'], round(b[k]['brightest'], 1)] for k in ('350523', '401954', '2025 VD24', '762379')}
    save('metal-asteroids', r)


CASES = {'as planned': {}, **{f'lead {v}': dict(lead=v) for v in (0.0, 0.25, 0.5, 1.0, 2.0)}, **{f'machines times {u}, no lead': dict(lead=0.0, unit=u) for u in (0.1, 3.0, 10.0)}}


def case(k):
    return k, B.study(**CASES[k])


def order():
    from multiprocessing import Pool
    with Pool(6) as p:
        res = dict(p.map(case, CASES, chunksize=1))
    x = res.pop('as planned')
    r = {k: q(x[k], 1) for k in ('at_once', 'parts', 'copies', 'copies_lead')}
    r['kg per kg a year'] = q(x['f'])
    gain = x['copies'] - x['at_once']
    r['gain left, same lead time'] = q((x['copies_lead'] - x['parts']) / gain)
    r['gain left, against copies without lead time'] = q((x['copies'] - x['parts']) / gain)
    r['share under half, hard test'] = round(float(((x['copies'] - x['parts']) / gain < 0.5).mean()), 2)
    r['copies over parts, same lead time'] = q(x['copies_lead'] / x['parts'])
    for k, y in res.items():
        r[k] = dict(parts=q(y['parts'], 1), copies=q(y['copies_lead'], 1))
    save('building-order', r)


def sorting():
    ours, earth, space = K.ours(), K.chain(1.0), K.chain()
    r = {'ours, kg per t of rock a year': q(ours, 1), 'machines on Earth': q(earth, 2), 'with no gravity, no air': q(space, 2), 'NASA sorter for the Moon, sieve and magnet only': round(K.LUSTR['kg'] / K.LUSTR['kg_per_h'] / K.HOURS * 1e3, 2),
         'factor on Earth machines that reaches three times ours': q(3 * np.median(ours) / earth, 0)}
    light = space + K.digging()
    for lab, w in (('as in A-061', None), ('light machines', light), ('light machines, ten times slower', K.chain(10.0) + K.digging()), ('light machines, thirty times slower', K.chain(30.0) + K.digging())):
        f = {k: K.factory(k, w if w is not None else (None if k == 'pole' else ours)) for k in ('pole', 'H', 'L', 'LL')}
        r[lab] = {k: dict(kg=q(v), against_pole=q(v / f['pole'], 2), third_faster=round(float((v / f['pole'] > 4 / 3).mean()), 2)) for k, v in f.items()}
    r['three times ours'] = {k: q(K.factory(k, 3 * ours)) for k in ('H', 'L', 'LL')}
    save('metal-sorting', r)


if __name__ == '__main__':
    for f in (asteroids, sorting, order):
        t = time.time(); f(); print(f'  {time.time() - t:.0f} s')
