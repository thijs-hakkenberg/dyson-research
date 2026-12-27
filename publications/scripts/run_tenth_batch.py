"""All figures of the tenth batch (A-068, A-069, A-070): writes results.json of each study. Under a minute."""
import json, os, time
import numpy as np
import building_order_model as B
import supply_model as P

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'data')


def q(x, d=2):
    x = np.where(np.isfinite(x), x, 1e9)
    return [round(float(v), d) if v < 1e8 else None for v in np.percentile(x, [10, 50, 90])]


def save(name, r):
    json.dump(r, open(os.path.join(OUT, name, 'results.json'), 'w'), indent=1)
    print(name)
    for k, v in r.items():
        print(' ', k, json.dumps(v))


def supply():
    f, x = P.draws()
    a = dict(imp=x['imp'], lead=x['lead'])
    pole = P.supplied(f['pole'], **a)[0]
    r = {'pole, supplied every month': q(pole, 1), 'years between deliveries': q(x['window'], 1)}
    for kind in ('H', 'L'):
        r[f'{kind}, always enough'] = q(P.supplied(f[kind], **a)[0], 1)
        for off in (0.0, -0.3, 0.3):
            for cap in (0.1, 0.25, 0.5, 1.0, 2.0, np.inf):
                if off == 0.3 and cap < 1:
                    continue
                y, z = P.supplied(f[kind], window=x['window'], cap=cap, off=off, **a)
                r[f'{kind}, forecast {off:+.0%}, at most {cap} of its mass'] = dict(years=q(y, 1), faster_than_pole=round(float((y < pole).mean()), 2), first_store=q(z['deliveries'][0] / P.START), first_loads=q(z['deliveries'][0] / P.TUG, 1),
                                                                                heaviest_delivery_loads=q(np.nanmax(z['deliveries'], 0) / P.TUG, 0), years_without_parts=q(z['empty'], 1))
        for loads in (250 / P.TUG, 10, 25, 50, 100):                  # 250 t: 25 tugs with the 10 t of cargo they carry out in run_tug_legs.masses
            y = P.supplied(f[kind], window=x['window'], cap=1.0, loads=loads, off=-0.3, **a)[0]
            r[f'{kind}, forecast -30%, at most its mass and {loads:.0f} loads'] = dict(years=q(y, 1), faster_than_pole=round(float((y < pole).mean()), 2))
        for imp in (0.02, 0.10):
            y = P.supplied(f[kind], np.full_like(pole, imp), x['lead'], window=x['window'], cap=0.5, off=-0.3)[0]
            r[f'{kind}, imports {imp:.0%}, -30%, at most half'] = dict(years=q(y, 1), faster_than_pole=round(float((y < P.supplied(f['pole'], np.full_like(pole, imp), x['lead'])[0]).mean()), 2))
    import tug_station_legs as T
    r['way out, days'] = {n: q([t[1] - t[0] for p in range(8) for t in T.replay(n, p, 2033.0)], 0) for n in T.TARGETS}
    save('asteroid-supply', r)


def first():
    w, low, own, lead = P.smallest()
    r = {'smallest lines together with halls, t': q(sum(low.values()) * sum(w.values()) / (sum(w.values()) - w['halls']), 0)}
    for size in (100, 150, 200, 300, 400, 500, 700, 1000, 1500, 2400):
        y, e = P.seed_factory(size, w, low, own, lead)
        ok = np.isfinite(y)
        r[f'{size} t'] = dict(grows=round(float(ok.mean()), 2), years=q(y, 1), from_earth=q(e[ok], 0) if ok.any() else None)
        if ok.any():
            r[f'{size} t']['under 500 t and 5 years'] = round(float(((e < 500) & (y < 5) & ok).mean()), 2)
    save('first-factory', r)


def startup():
    r = {}
    for lab, rep in (('first of its kind', 1.0), ('tenth of its kind, a third of the start-up time', 1 / 3)):
        w, d = P.delay(repeat=rep)
        tot, base = sum(w.values()), np.log(P.END / P.START)
        mean = sum(w[k] * d[k] for k in w) / tot
        r[lab] = dict(months=q(12 * mean, 1), over_a_year=round(float((mean > 1).mean()), 2), years_to_64=q(base / P.rate_lines(w, d), 1), doubling=q(np.log(2) / P.rate_lines(w, d), 2),
                      per_line_months={k: q(12 * d[k], 1) for k in w})
    w, d = P.delay()
    none = {k: 0 * v for k, v in d.items()}
    r['no delay'] = dict(years_to_64=q(base / P.rate_lines(w, none), 1), doubling=q(np.log(2) / P.rate_lines(w, none), 2))
    slow = {**d, 'refining': 0 * d['refining'] + 34 / 12}
    r['refinery with 34 months of delay'] = q(base / P.rate_lines(w, slow), 1)
    for k in w:
        r[f'{k}: at work at once'] = q(base / P.rate_lines(w, {**d, k: 0 * d[k]}), 1)
    r['share of the mass'] = {k: q(w[k] / tot) for k in w}
    save('machine-start-up', r)


if __name__ == '__main__':
    for f in (supply, first, startup):
        t = time.time(); f(); print(f'  {time.time() - t:.0f} s')
