"""Tables of paper 05, version C, straight from the model's inputs and stored results, so that paper and code cannot differ.

    python build_paper05_tables.py          # writes publications/drafts/05-isru-water-extraction/tables/*.tex
"""
import json
import os

import water_supply_model as M

HERE = os.path.dirname(os.path.abspath(__file__))
RESULTS = os.path.join(HERE, '..', 'data', 'water-trips', 'results.json')
OUT = os.path.join(HERE, '..', 'drafts', '05-isru-water-extraction', 'tables')

# name in the code: (group, symbol, words, unit, divide by)
NAMES = {
    'r': ('Money', 'r', 'Discount rate, real', r'\%', 0.01), 'launch': ('Money', r'\ell', 'Launch, Earth to SEL1', r'\$/kg', 1),
    'z_plant': ('Money', 'z_p', 'Price of plant hardware', r'k\$/kg', 1e3), 'z_vehicle': ('Money', 'z_v', 'Price of tugs and landers', r'k\$/kg', 1e3),
    'learning': ('Money', 'L', 'Price after each doubling', '--', 1), 'dev_plant': ('Money', 'D_0', 'Development, plant of 25 t', r'\$bn', 1e9),
    'dev_vehicle': ('Money', 'D_v', 'Development, vehicle', r'\$bn', 1e9), 'ops': ('Money', 'O', 'Operations', r'\$M/yr', 1e6),
    'reserve': ('Money', 's', 'Spare vehicles', r'\%', 0.01),
    'a_rock': ('Plant, both sources', r'a_\mathrm{rock}', 'Mass per rock treated', 'kg per t/yr', 1), 'a_water': ('Plant, both sources', r'a_\mathrm{water}', 'Mass per water cleaned', 'kg per t/yr', 1),
    'a_prop': ('Plant, both sources', r'a_\mathrm{prop}', 'Mass per water split', 'kg per t/yr', 1), 's_power': ('Plant, both sources', r's_\mathrm{pow}', 'Power supply', 'kg/kW', 1),
    'availability': ('Plant, both sources', 'A', 'Availability', '--', 1), 'spares': ('Plant, both sources', r'\sigma', 'Spare parts a year', r'\% of mass', 0.01),
    'plant_life': ('Plant, both sources', r'\Lambda_p', 'Plant life', 'yr', 1), 'm_min': ('Plant, both sources', r'M_\mathrm{min}', 'Smallest plant', 't', 1),
    'efficiency': ('Plant, both sources', r'\eta', 'Heat that reaches the rock', '--', 1), 'e_purify': ('Plant, both sources', r'e_\mathrm{pur}', 'Cleaning', 'kWh/kg', 1),
    'grade_A': ('Asteroid', 'w_A', 'Water in the rock', r'\%', 0.01), 'recovery_A': ('Asteroid', 'y_A', 'Recovery', '--', 1), 'dT_A': ('Asteroid', r'\Delta T_A', 'Heating', 'K', 1),
    'reuse_A': ('Asteroid', r'\rho_A', 'Heat taken back', '--', 1), 'spread_A': ('Asteroid', r'\epsilon_A', r'Log spread of $a_\mathrm{rock}$', '--', 1),
    'power_A': ('Asteroid', r'\phi_A', 'Factor on power mass', '--', 1), 'tug_payload': ('Asteroid', 'P', 'Water per tug', 't', 1), 'tug_dry': ('Asteroid', 'D', 'Tug, dry', 't', 1),
    'tug_isp': ('Asteroid', r'I_\mathrm{sp}', 'Tug, specific impulse', 's', 1), 'tug_life': ('Asteroid', r'\Lambda_t', 'Tug life', 'yr', 1), 'tug_loss': ('Asteroid', r'\lambda_t', 'Tugs lost per round trip', r'\%', 0.01),
    'iodine': ('Asteroid', r'z_\mathrm{I}', 'Iodine', r'\$/kg', 1), 'moon_dv': ('Asteroid', r'\delta v', "Extra per leg, Moon's pull", 'km/s', 1), 'setup_A': ('Asteroid', r't_s', 'Set-up', 'yr', 1),
    'grade_M': ('Moon', 'w_M', 'Ice in the ground', r'\%', 0.01), 'recovery_M': ('Moon', 'y_M', 'Recovery', '--', 1), 'overburden_M': ('Moon', 'o_M', 'Rock moved per rock treated', '--', 1),
    'dT_M': ('Moon', r'\Delta T_M', 'Heating', 'K', 1), 'spread_M': ('Moon', r'\epsilon_M', r'Log spread of $a_\mathrm{rock}$', '--', 1), 'power_M': ('Moon', r'\phi_M', 'Factor on power mass', '--', 1),
    'e_prop': ('Moon', r'e_\mathrm{prop}', 'Splitting and cooling', 'kWh/kg', 1), 'boiloff': ('Moon', r'\beta', 'Boil-off', r'\%', 0.01), 'dv_M': ('Moon', r'\Delta v_M', 'Velocity change, each way', 'km/s', 1),
    'isp_M': ('Moon', r'I_{\mathrm{sp},M}', 'Lander, specific impulse', 's', 1), 'lander_f': ('Moon', 'f', 'Dry mass over start mass', '--', 1), 'lander_payload': ('Moon', 'P_M', 'Water per flight', 't', 1),
    'lander_flights': ('Moon', r'\nu', 'Round trips a year', '--', 1), 'lander_life': ('Moon', r'\Lambda_l', 'Lander life', 'flights', 1), 'lander_loss': ('Moon', r'\lambda_l', 'Landers lost per flight', r'\%', 0.01),
    'k_moon': ('Moon', r'k_M', 'Launch price to surface over SEL1', '--', 1),
    'tank': ('Earth', r'\tau', 'Tank per water', 't/t', 1), 'z_tank': ('Earth', r'z_\tau', 'Price of tanks', r'k\$/kg', 1e3), 'dev_E': ('Earth', r'D_E', 'Development', r'\$bn', 1e9),
    'ops_E': ('Earth', r'O_E', 'Operations', r'\$M/yr', 1e6), 'loss_E': ('Earth', r'\lambda_E', 'Launches lost', r'\%', 0.01),
}
KIND = {'tri': 'T', 'log': 'L', 'u': 'U', 'norm': 'N'}


def num(x):
    return f'{x:,.4g}' if x < 1e4 else f'{x:,.0f}'


def up(x):
    return int(x + 0.5)


def inputs():
    rows, group = [], None
    for g in dict.fromkeys(v[0] for v in NAMES.values()):
        rows.append(rf'\multicolumn{{5}}{{l}}{{\emph{{{g}}}}} \\')
        for k, (gg, sym, words, unit, by) in NAMES.items():
            if gg != g:
                continue
            kind, a, b, c, src = M.INPUTS[k]
            mid = '--' if kind == 'u' else num(b / by)
            span = f'{num(a / by)} / {mid} / {num(c / by)}' if kind != 'norm' else f'mean {num(a)}, s.d. {num(b)}'
            star = '' if src.startswith('assumed') or 'assumed' in src or src.startswith('as spread') else r'$^\dagger$'
            rows.append(rf'{words} & ${sym}$ & {unit} & {span}{star} & {KIND[kind]} \\')
    return '\n'.join(rows)


def demand(d):
    rows = []
    for q, v in d['by_demand'].items():
        u, c = v['usd_kg'], v['cheapest_pct']
        cell = lambda k: ' / '.join(f'{round(x, -2):,.0f}' for x in u[k])
        rows.append(rf"{int(q):,} & {cell('asteroid')} & {cell('moon')} & {cell('earth')} & {up(c['earth'])} & {up(v['asteroid_below_moon_pct'])} \\")
    return '\n'.join(rows)


WORDS = {'base': 'Base', 'launch at the plan price, 1,800-4,700 $/kg to SEL1': r'Launch \$1,800--4,700/kg', 'cheap launch, 200-900 $/kg to SEL1': r'Launch \$200--900/kg',
         'dear launch, 5,000-15,000 $/kg to SEL1': r'Launch \$5,000--15,000/kg', 'lunar ice as neutrons see it on average, 0.28-0.54%': r'Lunar ice 0.28--0.54\% (neutrons)',
         'lunar ice as at the LCROSS site, 2.7-8.5%': r'Lunar ice 2.7--8.5\% (LCROSS)', 'lunar ice in rich patches, 10-30%': r'Lunar ice 10--30\% (rich patches)',
         'light mining gear (0.6-3 kg per t/yr of rock)': 'Light mining gear', 'heavy mining gear (8-30 kg per t/yr of rock)': 'Heavy mining gear',
         'a target with 4 years per delivery, if one is found': 'A delivery every 4 years', 'tugs of Phase 0 come free': 'Tugs come free', 'development paid by others': 'Development paid by others'}


def readings(d):
    rows = []
    for k, w in WORDS.items():
        a, b = d['readings'][k]['500'], d['readings'][k]['10000']
        rows.append(rf"{w} & {up(a['asteroid_below_moon_pct'])} & {up(a['cheapest_pct']['earth'])} & {up(b['cheapest_pct']['earth'])} \\")
    return '\n'.join(rows)


def parts(d):
    rows = []
    for p, w in (('plant', 'Plant'), ('fleet', 'Tugs or landers'), ('propellant', 'Propellant from Earth, launch'), ('operations', 'Operations'), ('development', 'Development')):
        rows.append(w + ' & ' + ' & '.join('--' if d['parts_usd_kg'][f'{s} 500'][p][1] == 0 else f"{d['parts_usd_kg'][f'{s} 500'][p][1]:,.0f}" for s in ('asteroid', 'moon', 'earth')) + r' \\')
    return '\n'.join(rows)


def build():
    d = json.load(open(RESULTS))
    assert set(NAMES) == set(M.INPUTS), set(NAMES) ^ set(M.INPUTS)
    note = '% written by publications/scripts/build_paper05_tables.py; do not edit\n'
    return {k + '.tex': note + v + '\n' for k, v in dict(inputs=inputs(), demand=demand(d), readings=readings(d), parts=parts(d)).items()}


if __name__ == '__main__':
    os.makedirs(OUT, exist_ok=True)
    for name, text in build().items():
        open(os.path.join(OUT, name), 'w').write(text)
        print(name, text.count(r'\\'))
