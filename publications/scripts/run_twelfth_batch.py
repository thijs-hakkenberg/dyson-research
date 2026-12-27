"""A-074, A-075, A-076: python run_twelfth_batch.py [night] [landers] [plants]. Seconds."""
import json, os, sys, time
import numpy as np
import moon_growth_model as G
import site_model as S
import supply_model as P

HERE = os.path.dirname(os.path.abspath(__file__))
q = lambda v, d=1: [round(float(x), d) for x in np.percentile(v, [10, 50, 90])]


def save(name, r):
    json.dump(r, open(os.path.join(HERE, '..', 'data', name, 'results.json'), 'w'), indent=1)
    print(name)
    for k, v in r.items():
        print(' ', k, json.dumps(v))


def night():
    pole = S.factory('lunar pole')
    r = {'pole': q(pole, 2), 'mare, power line': q(S.factory('mare', night='line around the Moon'), 2), 'mare, reactor for everything': q(S.factory('mare', night='reactor'), 2), 'mare, stops at no cost (A-061)': q(S.factory('mare', night='stands still at night'), 2)}
    row = lambda v: dict(output=q(v[0], 2), of_the_pole=q(v[0] / pole, 2), under_half=round(float((v[0] < pole / 2).mean()), 2), added_t=q(v[1], 0), kw_at_night=q(v[2], 0))
    for w in ('freeze', 'melt', 'reactor', 'battery'):
        r[w] = row(G.night(w))
    for d in (1, 3, 5, 7, 8, 10):
        r[f'freeze, restart {d} days'] = row(G.night('freeze', restart=(0.99 * d, d, 1.01 * d)))
    r['molten rock for the night, t'] = q(G.night('melt')[2] * G.NIGHT_H * 3.6e-3 / G.HEAT, 0)
    r['reactor, a quarter of the power to hold'] = row(G.night('reactor', hold=(0.249, 0.25, 0.251)))
    r['freeze, warmth three times'] = row(G.night('freeze', warm=(0.03, 0.09, 0.30)))
    save('lunar-night', r)


def landers():
    r = {}
    w = G.lander()
    for k, v in w.items():
        r[k] = dict(launches_per_landing=q(v['launches']), propellant_t=q(v['propellant'], 0), fits_the_tank=round(float(v['fits'].mean()), 2), million_usd_per_t=q(v['usd_t'] / 1e6, 2))
    rng = np.random.default_rng(1)
    for imp in (0.01, 0.031, 0.06):
        t, m, g = G.shipments(imp, years=12)
        pay = rng.choice(w['ship stays on the Moon']['pay'], len(g))[:, None]
        r[f'imports {100 * imp:.0f}%'] = dict(landings_by_year={int(y + 1): q((t / pay)[:, y]) for y in (0, 4, 9, 11)}, over_100_in_year_10=round(float(((t / pay)[:, 9] > 100).mean()), 3), tonnes_in_10_years=q(t[:, :10].sum(1), 0), mass_at_10=q(m[:, 9] * np.exp(g), 0))
        for k, v in w.items():
            l = rng.choice(v['launches'] / v['pay'], len(g))
            r[f'imports {100 * imp:.0f}%, {k}'] = dict(launches_in_year_10=q(t[:, 9] * l, 0), launches_first_2400_t=q(2400 * l, 0), launches_first_770_t=q(770 * l, 0), launches_in_10_years_with_2400=q((2400 + t[:, :10].sum(1)) * l, 0))
    # up to 30 factories, what the pole has room for
    t, m, g = G.shipments(0.031, years=30)
    full = 30 * 2400.0
    r['years from 1 to 30 factories'] = q(np.log(30) / g)
    r['imports a year at 30 factories that only make good their wear, t'] = q(np.full(5, 0.031 * P.WEAR * full), 0)
    s = w['ship stays on the Moon']
    r['steel of ships left behind, t per t of cargo'] = q(s['steel'] / s['pay'], 2)
    for k, v in w.items():
        r[f'landing the first factory, billion $, {k}'] = {'2,400 t': q(2400 * v['usd_t'] / 1e9), '770 t': q(770 * v['usd_t'] / 1e9)}
    save('pole-landers', r)


def plants():
    r = {}
    for s in (1, 5, 10):
        e = G.extra(s)
        tot = sum(v['percent'] for v in e.values())
        r[f'{s} factories'] = dict(together_percent=q(tot), over_5=round(float((tot > 5).mean()), 2), **{k: dict(needed_t_a_year=q(v['needed']), plant_t=q(v['mass'], 0), percent=q(v['percent'], 2), saved_t_a_year_per_t=q(v['saved'], 2)) for k, v in e.items()})
        names = list(G.PLANTS)
        base, imp0 = G.growth([], s)
        r[f'{s} factories, no extra plants'] = dict(growth=q(base, 3), imports_percent=q(100 * imp0, 2))
        for p in [[k] for k in names] + [names[:2], names]:
            g, imp = G.growth(p, s)
            r[f'{s} factories, ' + ' + '.join(p)] = dict(growth=q(g, 3), slower_percent=q(100 * (1 - g / base), 1), imports_percent=q(100 * imp, 2))
    save('extra-plants', r)


if __name__ == '__main__':
    for k, g in dict(night=night, landers=landers, plants=plants).items():
        if k in sys.argv or len(sys.argv) == 1:
            t0 = time.time(); g(); print(f'  {time.time() - t0:.0f} s')
