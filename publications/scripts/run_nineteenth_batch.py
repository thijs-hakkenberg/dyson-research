"""Nineteenth batch: the asteroid count with the Moon's gravity, by what is known of their metal (A-008).

    python run_nineteenth_batch.py      # one second; reads the runs already stored
"""
import json
import os

DATA = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'data')
STEM = os.path.join(DATA, 'nea-trajectories', 'node-moon-gravity')
POOR = ('LL', 'dark', 'B', 'Cb', 'T', 'E')  # little metal, or none expected (metal-asteroids/SUMMARY.md)


def number(name):
    """The name used in the leg files is a number or a designation; both are used in the table of kinds."""
    return name.split(' (')[0]


def closing():
    """Asteroids whose round trip closes without the Moon's pull, counted as run_moon_gravity_check does."""
    import run_moon_gravity_check as check
    by = {}
    for r in check.load():
        by.setdefault(r['target'], []).append(r)
    return sorted(n for n, legs in by.items() if check.pairs(legs))


def kinds():
    return {number(k): v[0] for k, v in json.load(open(os.path.join(DATA, 'metal-asteroids', 'results.json')))['known kinds'].items()}


def split(names, known):
    out = {'known poor': [], 'known, about 9% metal (L)': [], 'known, group open': [], 'not measured': []}
    for n in names:
        k = known.get(number(n))
        out['not measured' if k is None else 'known, about 9% metal (L)' if k == 'L' else 'known poor' if k.split(': ')[-1].split(',')[0].split(' ')[0] in POOR else 'known, group open'].append(n)
    return out


def with_free_dates(solved=None):
    """Asteroids that close when unsolved legs drop out, except those that joined once the dates were free."""
    import csv
    import run_moon_gravity_check as check
    path = STEM + '-scratch-halo-120-p0-c5-y5-unsolved.json'
    legs = json.load(open(path))['legs'] if os.path.exists(path) else []
    leg_key = lambda x: (x['target'], x['leg'], int(x['burn_ms']), round(float(x['depart']), 3))
    solved = solved if solved is not None else {leg_key(x): x['free']['extra_ms'] for x in legs if x.get('free', {}).get('ok')}
    extra = {}
    for r in csv.DictReader(open(STEM + '-halo-120-p0-c5-y5-legs.csv')):
        e = float(r['extra_ms']) if r['ok'] == 'True' else solved.get(leg_key(r))
        extra[check.key(r)] = None if e is None else max(e, 0.0) / 1000
    by = {}
    for r in check.load():
        extra.setdefault(check.key(r), None)  # not checked: its cost with the Moon is unknown
        by.setdefault(r['target'], []).append(r)
    return solved, sorted(n for n, rows in by.items() if n in closing() and check.pairs(rows, extra))


def main():
    c = json.load(open(STEM + '-halo-120-p0-c5-y5.json'))
    base, known = closing(), kinds()
    res = {'kinds': known, 'asteroids': {}}
    for label, lost in (('without the Moon', []), ('Moon, unsolved legs kept', c['lost_if_unsolved_kept']), ('Moon, unsolved legs dropped', c['lost_if_unsolved_dropped'])):
        names = [n for n in base if n not in lost]
        s = split(names, known)
        res['asteroids'][label] = {'all': len(names), 'not known to be poor': len(names) - len(s['known poor']), **s}
    solved, names = with_free_dates()
    s = split(names, known)
    res['asteroids']['Moon, unsolved legs dropped, some joined with free dates'] = {'all': len(names), 'not known to be poor': len(names) - len(s['known poor']), **s}
    res['legs joined with free dates'] = {' '.join(map(str, k)): v for k, v in solved.items()}
    path = os.path.join(STEM + '-scratch-halo-120-p0-c5-y5.json')
    if os.path.exists(path):
        res['extra_ms'] = json.load(open(path))['extra_ms']
    out = os.path.join(DATA, 'moon-gravity-scratch', 'results.json')
    json.dump(res, open(out, 'w'), indent=1)
    print(json.dumps(res, indent=1))


if __name__ == '__main__':
    main()
