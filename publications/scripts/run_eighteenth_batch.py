"""A-089: python run_eighteenth_batch.py. One to two minutes, 6 processes."""
import json, os, time
from multiprocessing import Pool
import numpy as np
import launcher_catcher_model as M
import lunar_package_model as L

HERE = os.path.dirname(os.path.abspath(__file__))
q = lambda v, d=1: [round(float(x), d) for x in np.percentile(v, [10, 50, 90])]


def _slope(a):
    lat, d = a
    e, s = L.steepness(lat, d)
    return f'{lat} deg, {d} days', dict(rise=e, **({k: round(v, 2) for k, v in s.items()} if s else {}))


if __name__ == '__main__':
    t0 = time.time()
    pts, T, dist, err = M.orbit(40)
    r = {'halo orbit': dict(days=round(T, 2), top_km=round(float(dist.max())), low_km=round(float(dist.min())), closes_to=err)}
    with Pool(6) as p:
        for rise in (0, 10, 20):
            rows = p.starmap(M.meet, [(x, np.radians(rise)) for x in pts], chunksize=1)
            ok = [x for x in rows if x]
            r[f'track rises {rise}'] = dict(points_met=len(ok), of=len(rows), arrive_ms=q([x['arrive_ms'] for x in ok], 0) if ok else None, days=q([x['days'] for x in ok]) if ok else None,
                                            **{f'open with {c} m/s': [round(z, 3) for z in M.open_share(rows, T, c)] for c in (10, 50, 200)})
            if rise == 0:
                r['level throws'] = [dict(day=round(i * T / 40, 2), km=round(float(dist[i])), **({k: round(v, 3) for k, v in x.items()} if x else {})) for i, x in enumerate(rows)]
        r.update(p.map(_slope, [(l, d) for l in (80, 89) for d in (0.5, 0.7, 1.0)], chunksize=1))
    r['haul 17,500 t a year'] = {k: q(v, 0) for k, v in M.haul().items()}
    json.dump(r, open(os.path.join(HERE, '..', 'data', 'launcher-catcher', 'results.json'), 'w'), indent=1)
    for k, v in r.items():
        print(k, json.dumps(v))
    print(round(time.time() - t0), 's')
