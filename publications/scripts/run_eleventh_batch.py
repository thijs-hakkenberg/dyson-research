"""A-071, A-072, A-073: python run_eleventh_batch.py [room] [imports] [tug]. Seconds. A-073 needs the legs of run_loaded_tug.py."""
import json, os, sys, time, warnings
import numpy as np
import pole_import_model as Q
import site_model as S
import supply_model as P

warnings.filterwarnings('ignore')
HERE = os.path.dirname(os.path.abspath(__file__))
q = lambda v, d=1: [round(float(x), d) if np.isfinite(x) else None for x in np.percentile(v, [10, 50, 90], method='nearest')]


def save(name, r):
    json.dump(r, open(os.path.join(HERE, '..', 'data', name, 'results.json'), 'w'), indent=1)
    print(name)
    for k, v in r.items():
        print(' ', k, json.dumps(v))


def room():
    mw, rock = Q.need_mw()
    r = {'MW per factory': q(mw), 'rock per factory, t a year': q(rock, 0)}
    for h, d in Q.POWER.items():
        for l in d:
            n = Q.room(h, l)
            r[f'towers {h} m, light {l}%'] = dict(factories=q(n), room_for_5=round(float((n >= 5).mean()), 2), room_for_40=round(float((n >= 40).mean()), 2), room_for_320=round(float((n >= 320).mean()), 2))
    r['panels per factory, 1000 m2'] = q(mw * 1e3 / 0.21 / 0.8 / 1e3)
    r['ground dug for 40 factories in 10 years, km2 at 2 m deep'] = q(rock * 40 * 10 / 1.6 / 2 / 1e6, 1)
    r['output, pole with arrays'] = q(S.factory('lunar pole'), 2)
    for x in (1.0, 3.0):
        r[f'output, pole, towers add {x:.0f} times the weight of the arrays'] = q(Q.pole_with(extra=x), 2)
    r['output, pole with reactors'] = q(Q.pole_with(80), 2)
    for k, v in S.factory('mare', night='all').items():
        r[f'output, mare, {k}'] = q(v, 2)
    _, t = S.rng_t(5)
    r['reactors for one factory, t'] = q(mw * t(*S.REACTOR), 0)
    save('pole-room', r)


def imports():
    a, b = Q.imports()
    r = {}
    for c in ('A', 'AB', 'ABC'):
        x, y = Q.total(a, c), Q.total(b, c)
        r[f'classes {c}'] = dict(of_a_new_factory=q(x, 2), of_all_made_while_growing=q(y, 2), under_2=round(float((y < 2).mean()), 2), under_6=round(float((y < 6).mean()), 2))
    for k in a:
        r[k] = dict(cls=Q.ITEMS[k][0], of_a_new_factory=q(a[k], 2), of_all_made=q(b[k], 2))
    y = Q.total(b, 'A')
    for k in a:
        if Q.ITEMS[k][0] == 'A':
            r[f'A with twice the {k}'] = q(y + b[k], 2)
    save('import-list', r)


def tug():
    import run_loaded_tug as L
    import run_tug_legs as R
    import tug_windows as T
    r = {}
    day = lambda y: (y - 2000) * T.YEAR
    _, share = Q.imports(400)
    f, x = P.draws()
    imps = {'6%': x['imp'], 'A and B': Q.total(share, 'AB') / 100, 'A only': Q.total(share, 'A') / 100}
    pole = {k: P.supplied(f['pole'], i, x['lead'])[0] for k, i in imps.items()}
    cargo = {'as before': 10.0, '100 out, 225 home': 100.0, '225 out, empty home': 225.0, '225 both ways': 225.0}
    for lab, m in L.START_T.items():
        row = {}
        for n in L.TARGETS:
            home = T.read_legs(os.path.join(R.OUT, n.replace(' ', '_') + '.csv.gz'))[n]['in']
            out = T.read_legs(L.path(n, m))[n]['out']
            net = T.Network({n: T.usable({'out': out, 'in': home})})
            trips = net.run(day(2033), day(2053)) if net.sets else []
            row[n] = dict(legs=len(net.sets.get(n, {'out': []})['out']), trips=len(trips), years_per_trip=round(float(T.service(trips)), 2), first_home=round(trips[0].back / T.YEAR + 2000, 1) if trips else None,
                          round_trip=[round((t.back - t.leave) / T.YEAR, 1) for t in trips], way_out_days=[round(t.arrive - t.leave) for t in trips])
        r[lab] = dict(start_t=m, cargo_out_t=cargo[lab], tonnes_out_per_window_of_25_tugs=25 * cargo[lab], targets=row)
    k = np.exp(4.6e3 / (9.80665 * 2500))
    r['propellant per t of cargo out, 225 t and empty home'] = round(float((54 + 225 + 54 * (k - 1)) * (k - 1) + 54 * (k - 1)) / 225, 2)
    for c in (10, 100, 225):
        for i, imp in imps.items():
            y = P.supplied(f['H'], imp, x['lead'], window=x['window'], cap=1.0, loads=25 * c / P.TUG, off=-0.3)[0]
            r[f'factory at H, 25 tugs with {c} t, imports {i}'] = dict(years=q(y), pole=q(pole[i]), faster=round(float((y < pole[i]).mean()), 2))
    save('loaded-tug', r)


if __name__ == '__main__':
    for k, g in dict(room=room, imports=imports, tug=tug).items():
        if k in sys.argv or len(sys.argv) == 1:
            t0 = time.time(); g(); print(f'  {time.time() - t0:.0f} s')
