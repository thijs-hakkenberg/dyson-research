"""Cost of water at the SEL1 node from a hydrated asteroid, from lunar ice, or from Earth (A-042). Screening model.

One set of equations for the three routes. Units: t, years, kWh, dollars of 2022-2026 (not inflated). Written so that a paper can print it.

(1)  Levelised cost      c = PV(all spending) / PV(kg delivered)          both discounted at r to the first delivery
     Delay needs no term of its own: money is dated when spent, water when it arrives.
(2)  Water to mine       W = Q g / (1 - loss)                             Q = t delivered a year, g = t mined per t shipped
     asteroid, iodine tug   g = 1
     asteroid, water tug    g = 1 + p_in / P
     Moon                   g = 1 + (9/7) (m_prop / P) (1 + boil-off)     9/7: LOX/LH2 at 6:1 from water, spare oxygen is lost
(3)  Lander, both ways   m0 = P R / (1 - f R^2),  R = exp(dv / ve),  m_prop = m0 (1 - f) - P      f = dry mass / m0
(4)  Tug                 p_in = (D + P)(R_in - 1),  p_out = (D + p_in)(R_out - 1)    all propellant from the node
(5)  Rock                B = W / (grade x recovery)
(6)  Heat                e = [ (cp dT)(1 - reuse) / (grade x recovery) + h_release ] / efficiency / 3.6 + e_purify   kWh per kg
     Moon adds e_prop for each kg of water turned into liquid oxygen and hydrogen
(7)  Plant mass          M = max(M_min, a_rock B + a_water W + a_prop W_prop + s_power (kW))
(8)  Hardware price      z M u^(log2 L),  u = number of 20 t units ever bought (at least 1); vehicles the same with u = vehicles bought
(9)  Fleet               n = ceil( Q T (1 + reserve) / (P (1 - loss)) ),  T = years per delivery of one vehicle.
                         Paid once at the start, again after each life; the last life is charged pro rata.
                         Vehicles smaller than the reference when one is too many: mass and propellant ~ size, price ~ size^0.6
(10) Development         D = D0 (M / 25 t)^0.5 for the plant (0.3 to 3 times D0), D_vehicle for the vehicle; the same draw for both sources
(11) Launch              Earth to SEL1 at price l; to the asteroid l x R_out (goes with the empty tug); to the lunar surface l x k_moon
"""

from __future__ import annotations

import numpy as np

import water_trips as W

G0 = 9.80665
HOURS = 8766.0

# name: (kind, low, mode, high, source or 'assumed').  tri = triangular, log = triangular in the logarithm, u = uniform
INPUTS = {
    # money
    'r': ('tri', 0.03, 0.05, 0.08, 'assumed; project uses 5%'),
    'launch': ('log', 600, 2500, 4700, 'plan bom-0-8: 1,800-4,700 $/kg to SEL1. Low end: $200/kg to low orbit times 3 (assumed); Aerospace Corp. 2026 has 67-1,400 to low orbit'),
    'z_plant': ('log', 20e3, 40e3, 60e3, 'Metzger 2023 Table A-1: fabrication 22,700-60,800 $/kg'),
    'z_vehicle': ('log', 5e3, 11e3, 21e3, 'plan bom-0-4: $0.3-0.8B for 38-70 t dry; same price used for the lander (assumed)'),
    'learning': ('tri', 0.80, 0.88, 0.95, 'assumed; literature in earth-power-prices/SOURCES.md 0.66-0.90'),
    'dev_plant': ('log', 0.5e9, 1.5e9, 5e9, 'Metzger Table A-1: 50,000-150,000 $/kg times 17-30 t = $0.9-3.1B; widened'),
    'dev_vehicle': ('log', 0.3e9, 1.0e9, 3e9, 'assumed, same draw for tug and lander'),
    'ops': ('log', 25e6, 60e6, 160e6, 'Metzger Table A-1: $10-158M a year'),
    # plant, same draw for both sources
    'a_rock': ('log', 0.6, 5.0, 20.0, 'kg per t/yr of rock. Low: tent of 30 t for 2,450 t of water at 5% (Metzger A-1, Aqua Factorem). High: strip mine of 215 t for 393 t of propellant (Metzger A-1)'),
    'a_water': ('log', 3.0, 8.0, 25.0, 'kg per t/yr of water, cleaning and storage; assumed'),
    'a_prop': ('log', 10.0, 40.0, 120.0, 'kg per t/yr of water split and liquefied. Paz 2023: 2.3 t of coolers for 10 t of oxygen in 183 days; low end from Metzger A-1'),
    's_power': ('log', 8.0, 18.0, 35.0, 'kg per kW installed, in sunlight at 1 AU; assumed'),
    'availability': ('u', 0.70, None, 0.92, 'assumed'),
    'spares': ('log', 0.025, 0.05, 0.12, 'share of plant mass a year. Metzger section 4.3: 2.6-3.9%, Jones et al. 10%, Yang et al. 28%'),
    'plant_life': ('u', 8.0, None, 15.0, 'Metzger A-1: 5-14 years; plan bom-0-3: 10-15'),
    'm_min': ('u', 2.0, None, 6.0, 'smallest plant, t; assumed. Gives the price of the pilot in bom-0-6'),
    'efficiency': ('u', 0.5, None, 0.9, 'heat into the rock; assumed'),
    'e_purify': ('u', 0.5, None, 1.5, 'kWh/kg; assumed'),
    # asteroid
    'grade_A': ('tri', 0.04, 0.07, 0.12, 'Ryugu 6.84% H2O (Yokoyama 2022); Bennu 0.90-0.93% H (Lauretta 2024), about 6.7% if 81% of it is water as in Ryugu; Ch asteroids 7% (Rivkin & DeMeo 2019); CM 5.5-13.9% (Garenne 2014 via Mahan 2017)'),
    'recovery_A': ('u', 0.55, None, 0.90, 'assumed; plan bom-0-6 about 0.71'),
    'dT_A': ('u', 500, None, 750, 'K, from about 250 K to 750-1000 K; release 400-770 C (King et al. 2021)'),
    'reuse_A': ('u', 0.0, None, 0.4, 'heat taken back from spent rock; assumed'),
    'spread_A': ('norm', 0.0, 0.4, None, 'log spread of a_rock at the asteroid against the shared draw; assumed'),
    'power_A': ('u', 1.2, None, 2.4, 'factor on power mass: distance from the Sun, turning into shadow; assumed'),
    'tug_payload': ('u', 150.0, None, 300.0, 'plan bom-0-4'),
    'tug_dry': ('u', 38.0, None, 70.0, 'plan bom-0-4'),
    'tug_isp': ('u', 2000.0, None, 3000.0, 'plan bom-0-4 and bom-0-16'),
    'tug_life': ('u', 10.0, None, 15.0, 'plan bom-0-4'),
    'tug_loss': ('u', 0.01, None, 0.04, 'per round trip, with its cargo; assumed'),
    'iodine': ('u', 35.0, None, 70.0, '$/kg, plan bom-0-16'),
    'moon_dv': ('u', 0.05, None, 0.30, "km/s per leg for the Moon's gravity, median 0.135 (rq-0-52)"),
    'setup_A': ('u', 0.5, None, 2.0, 'years from arrival of the plant to its first load; assumed'),
    # Moon
    'grade_M': ('log', 0.005, 0.03, 0.10, 'LCROSS 5.6 +- 2.9% at one place (Colaprete 2010); neutrons 0.28-0.54% on average in shadow (McClanahan 2024, Sanin 2017); no wide areas above 20-30% (ShadowCam 2026, press text)'),
    'recovery_M': ('u', 0.50, None, 0.85, 'assumed'),
    'overburden_M': ('u', 1.0, None, 1.5, 'rock moved per rock treated: dry layer up to 0.4 m (NASA fact sheet); assumed'),
    'dT_M': ('u', 100, None, 180, 'K, from about 60-100 K to 220-250 K'),
    'spread_M': ('norm', 0.0, 0.4, None, 'as spread_A'),
    'power_M': ('u', 1.2, None, 3.0, 'factor on power mass: power brought into permanent shadow; assumed'),
    'e_prop': ('u', 6.0, None, 9.0, 'kWh per kg of water split and liquefied; assumed (theory 4.4 for splitting alone)'),
    'boiloff': ('u', 0.03, None, 0.10, 'assumed'),
    'dv_M': ('u', 2.5, None, 2.75, 'km/s each way: 640 + 1,870 m/s (Jones et al. 2019) plus margin to SEL1'),
    'isp_M': ('u', 440.0, None, 465.0, 'Jones et al. 2019: 450 s'),
    'lander_f': ('tri', 0.08, 0.12, 0.20, 'dry mass over start mass; Metzger A-1: 0.10-0.26'),
    'lander_payload': ('u', 10.0, None, 40.0, 't of water; Metzger A-1: 9-45'),
    'lander_flights': ('u', 3.0, None, 6.0, 'round trips a year; assumed, about 30 days each way and care between flights'),
    'lander_life': ('log', 10.0, 25.0, 60.0, 'flights; assumed'),
    'lander_loss': ('u', 0.002, None, 0.01, 'per flight; assumed'),
    'k_moon': ('u', 1.8, None, 3.2, 'launch price to the lunar surface over price to SEL1. High end: lander of Jones et al. (26% dry, 450 s)'),
    # Earth
    'tank': ('tri', 0.04, 0.08, 0.15, 't of tank and docking gear per t of water; assumed'),
    'z_tank': ('log', 1e3, 3e3, 8e3, '$/kg; assumed'),
    'dev_E': ('log', 0.05e9, 0.12e9, 0.4e9, 'tanker development; assumed'),
    'ops_E': ('log', 8e6, 20e6, 50e6, '$ a year; assumed'),
    'loss_E': ('u', 0.01, None, 0.03, 'launch failures; assumed'),
    # shared
    'reserve': ('u', 0.05, None, 0.20, 'spare vehicles; assumed'),
}
LATENT_DEHYDRATION = 4.4  # MJ per kg of water set free from serpentine as vapour (standard enthalpies; computed, not from an opened source)
LATENT_ICE = 2.84         # MJ per kg, ice to vapour
CP_A, CP_M = 1.0e-3, 0.45e-3  # MJ per kg and K: warm rock, cold regolith (assumed)


def draws(n, seed=42, inputs=INPUTS):
    """Independent draws. Each input has its own stream, so changing one leaves the others the same."""
    out = {}
    for k, (kind, a, b, c, _src) in inputs.items():
        rng = np.random.default_rng([seed, *k.encode()])
        if kind == 'u':
            out[k] = rng.uniform(a, c, n)
        elif kind == 'tri':
            out[k] = rng.triangular(a, b, c, n)
        elif kind == 'log':
            out[k] = np.exp(rng.triangular(np.log(a), np.log(b), np.log(c), n))
        else:
            out[k] = rng.normal(a, b, n)
    out['pick'] = np.random.default_rng([seed, 999]).random(n)
    return out


def annuity(r, years):
    """Present value of 1 a year for `years` years, paid through the year."""
    return (1 - np.exp(-r * years)) / r


def purchases(life, years, r):
    """Present value of buying 1 at time 0 and again after each life; the last one is charged for the part used.
    Returns (present value, number bought)."""
    pv, count = np.zeros_like(r), np.zeros_like(r)
    for k in range(int(np.ceil(np.max(years / life))) + 1):
        t = k * life
        share = np.clip((years - t) / life, 0, 1)
        pv += share * np.exp(-r * t)
        count += share
    return pv, count


def learn(units, d):
    return np.maximum(units, 1.0) ** np.log2(d['learning'])


def plant(d, rock, water, water_prop, kw, power_factor, spread, fixed_life_years, years, to_site):
    """Present value at the plant's own start of plant hardware, launch and spares; and its mass."""
    m = np.maximum(d['m_min'], (d['a_rock'] * np.exp(d[spread]) * rock + d['a_water'] * water + d['a_prop'] * water_prop
                                + d['s_power'] * power_factor * kw) / 1000.0)
    rr = d['lr']
    pv, count = purchases(fixed_life_years, years, rr)
    bought = m * (count + d['spares'] * years)
    price = d['z_plant'] * learn(bought / 20.0, d)
    return m, m * 1000 * (price + to_site) * (pv + d['spares'] * annuity(rr, years))


def fleet(need, d, life, years):
    """Number of vehicles, their size against the reference, purchase factor (present value) and number bought."""
    n = np.ceil(np.maximum(need, 1e-9))
    size = need / n
    pv, count = purchases(life, years, d['lr'])
    return n, size, pv, n * count


def development(d, m, vehicle=True):
    return d['dev_plant'] * np.clip((m / 25.0) ** 0.5, 0.3, 3.0) + (d['dev_vehicle'] if vehicle else 0)


def asteroid(d, q, years, trips, water_tug=False, dev=True, tug_free=False, payload=None):
    """trips: dict of arrays per draw: T (years per delivery), out_dv, in_dv (km/s), lead (years from leaving the asteroid to the node), out (years)."""
    r = d['lr']
    P, D = (d['tug_payload'] if payload is None else np.full_like(r, payload)), d['tug_dry']
    Rout = np.exp((trips['out_dv'] + d['moon_dv']) * 1e3 / (G0 * d['tug_isp']))
    if water_tug:
        Rin = np.exp((trips['in_dv'] + d['moon_dv']) * 1e3 / (G0 * d['water_isp']))
        p_in = (D + P) * (Rin - 1)
        p_out = D * (Rout - 1)
        iodine, g = p_out, 1 + p_in / P
    else:
        Rin = np.exp((trips['in_dv'] + d['moon_dv']) * 1e3 / (G0 * d['tug_isp']))
        p_in = (D + P) * (Rin - 1)
        p_out = (D + p_in) * (Rout - 1)
        iodine, g = p_in + p_out, np.ones_like(r)
    ship = q / (1 - d['tug_loss'])
    water = ship * g
    gr = d['grade_A'] * d['recovery_A']
    rock = water / gr
    e = (CP_A * d['dT_A'] * (1 - d['reuse_A']) / gr + LATENT_DEHYDRATION) / d['efficiency'] / 3.6 + d['e_purify']
    kw = water * 1000 * e / (HOURS * d['availability'])
    l = d['launch']
    m, plant_pv = plant(d, rock, water, 0.0, kw, d['power_A'], 'spread_A', d['plant_life'], years, l * Rout)
    n, size, pvf, bought = fleet(ship * trips['T'] * (1 + d['reserve']) / P, d, d['tug_life'], years)
    bought = bought * (1 + d['tug_loss'] * d['tug_life'] / trips['T'])
    unit = d['z_vehicle'] * D * 1000 * size ** 0.6 * learn(bought, d)
    lost = 1 + d['tug_loss'] * d['tug_life'] / trips['T']
    fleet_pv = n * pvf * lost * (unit + D * 1000 * size * l) * (0 if tug_free else 1)
    iodine_yr = ship / P * iodine * 1000 * (l * 1.08 + d['iodine'])
    # lead times: water waits half an interval on average between extraction and use (loads come in batches), then flies
    hold = trips['lead'] + trips['T'] / 4
    first = trips['out'] + d['setup_A'] + trips['lead']
    parts = {
        'plant': plant_pv * np.exp(r * first),
        'fleet': fleet_pv * np.exp(r * first),
        'propellant': iodine_yr * annuity(r, years) * np.exp(r * (trips['T'] - trips['lead'])),
        'operations': d['ops'] * annuity(r, years) * np.exp(r * hold) + d['ops'] * first,
        'development': development(d, m) * np.exp(r * (first + 3)) * (1 if dev else 0),
    }
    return finish(parts, q, years, r, {'plant_t': m, 'vehicles': n, 'rock_t': rock, 'kwh_kg': e, 'mw': kw / 1000, 'import_ratio': iodine / P, 'mined': g})


def lander(d):
    R = np.exp(d['dv_M'] * 1e3 / (G0 * d['isp_M']))
    m0 = R / (1 - d['lander_f'] * R ** 2)  # per t of payload
    return m0, m0 * (1 - d['lander_f']) - 1.0


def moon(d, q, years, dev=True):
    r = d['lr']
    P = d['lander_payload']
    m0, prop = lander(d)
    ship = q / (1 - d['lander_loss'])
    w_prop = ship * prop * 9 / 7 * (1 + d['boiloff'])
    water = ship + w_prop
    gr = d['grade_M'] * d['recovery_M']
    rock = water / gr * d['overburden_M']
    e = (CP_M * d['dT_M'] / gr + LATENT_ICE) / d['efficiency'] / 3.6 + d['e_purify']
    kw = (water * e + w_prop * d['e_prop']) * 1000 / (HOURS * d['availability'])
    l = d['launch']
    m, plant_pv = plant(d, rock, water, w_prop, kw, d['power_M'], 'spread_M', d['plant_life'], years, l * d['k_moon'])
    n, size, pvf, bought = fleet(ship * (1 + d['reserve']) / (P * d['lander_flights']), d, d['lander_life'] / d['lander_flights'], years)
    dry = d['lander_f'] * m0 * P * 1000
    lost = 1 + d['lander_loss'] * d['lander_life']
    unit = d['z_vehicle'] * dry * size ** 0.6 * learn(bought * lost, d)
    fleet_pv = n * pvf * lost * (unit + dry * size * l * 1.5)
    first, hold = 1.2, 0.2
    parts = {
        'plant': plant_pv * np.exp(r * first),
        'fleet': fleet_pv * np.exp(r * first),
        'propellant': np.zeros_like(r),
        'operations': d['ops'] * annuity(r, years) * np.exp(r * hold) + d['ops'] * first,
        'development': development(d, m) * np.exp(r * (first + 3)) * (1 if dev else 0),
    }
    return finish(parts, q, years, r, {'plant_t': m, 'vehicles': n, 'rock_t': rock, 'kwh_kg': e, 'mw': kw / 1000, 'mined': water / ship})


def earth(d, q, years, dev=True):
    r = d['lr']
    up = q / (1 - d['loss_E'])
    tanks = up * d['tank']
    tank_price = d['z_tank'] * learn(tanks * years / 1.0, d)
    parts = {
        'plant': tanks * 1000 * tank_price * annuity(r, years),
        'fleet': np.zeros_like(r),
        'propellant': (up + tanks) * 1000 * d['launch'] * annuity(r, years),
        'operations': d['ops_E'] * annuity(r, years),
        'development': d['dev_E'] * np.exp(r * 3) * (1 if dev else 0),
    }
    return finish(parts, q, years, r, {})


def finish(parts, q, years, r, extra):
    kg = q * 1000 * annuity(r, years)
    parts = {k: v / kg for k, v in parts.items()}
    return {'cost': sum(parts.values()), 'parts': parts, **extra}


def prepare(d):
    d = dict(d)
    d['lr'] = np.log1p(d['r'])
    return d


# --------------------------------------------------------------------------- trips for the cost model

def trip_table(targets, repeats, legs, caps=(5.0, 5.75, 6.5), stay=100.0, turnaround=45.0, tug=W.Tug()):
    """{target: [per cap: (T, out_dv, in_dv, lead, out)]}. Velocity changes without the Moon's extra, which is drawn."""
    table = {}
    for t in targets:
        tiled = W.tile(legs[t], repeats[t], 12)
        rows = []
        for cap in caps:
            s = W.steady(W.flyable(tiled, tug, cap), repeats[t], stay, turnaround)
            if len(s):
                m = s.mean(0)
                rows.append((m[0], m[3] - 0.135, m[4] - 0.135, m[5], m[1] - m[5] - m[6]))
        if rows:
            table[t] = rows
    return table


def trips_for(table, targets, pick):
    """Per draw a target (equal chance); returns one dict per velocity cap (fewer caps repeat the last)."""
    idx = np.minimum((pick * len(targets)).astype(int), len(targets) - 1)
    width = max(len(table[t]) for t in targets)
    out = []
    for c in range(width):
        rows = np.array([table[t][min(c, len(table[t]) - 1)] for t in targets])[idx]
        out.append(dict(zip(('T', 'out_dv', 'in_dv', 'lead', 'out'), rows.T)))
    return out


def fixed_trip(T, n, dv=4.6):
    """A trip of T years between deliveries: 0.4 T outbound, 0.4 T homebound, the rest waiting and loading."""
    one = np.ones(n)
    return [{'T': T * one, 'out_dv': dv * one, 'in_dv': dv * one, 'lead': 0.4 * T * one, 'out': 0.4 * T * one}]


def asteroid_best(d, q, years, trip_options, **kw):
    """The asteroid route flies the velocity cap that is cheapest in that draw."""
    res = [asteroid(d, q, years, t, **kw) for t in trip_options]
    cost = np.stack([x['cost'] for x in res])
    pick = cost.argmin(0)
    take = lambda key: np.take_along_axis(np.stack([np.broadcast_to(x[key], cost.shape[1:]) for x in res]), pick[None], 0)[0]
    out = {k: take(k) for k in res[0] if k not in ('parts',)}
    out['parts'] = {p: np.take_along_axis(np.stack([x['parts'][p] for x in res]), pick[None], 0)[0] for p in res[0]['parts']}
    out['T'] = np.take_along_axis(np.stack([t['T'] for t in trip_options]), pick[None], 0)[0]
    return out


# --------------------------------------------------------------------------- water used at the asteroid itself

def local_use(d, q, years, trips, dev=True):
    """Water needed at the asteroid (tug fuel, make-up for a plant): made there, or sent from Earth with tugs that fly out empty.
    Returns (made there, sent from Earth). No tug is charged to either; Earth water pays the launch and the tug's outbound propellant."""
    a = asteroid(d, q, years, trips, dev=False, tug_free=True)['parts']
    r = d['lr']
    wait = np.exp(-r * (trips['lead'] + trips['T'] / 4))  # used where it is made
    made = {k: a[k] * wait for k in ('plant', 'operations')}
    m = asteroid(d, q, years, trips)['plant_t']
    if dev:
        kg = q * 1000 * annuity(r, years)
        made['development'] = development(d, m, vehicle=False) * np.exp(r * (trips['out'] + d['setup_A'] + 3)) / kg
    Rout = np.exp((trips['out_dv'] + d['moon_dv']) * 1e3 / (G0 * d['tug_isp']))
    e = earth(d, q, years, dev)
    sent = (e['cost'] + (1 + d['tank']) * (Rout - 1) * (d['launch'] * 1.08 + d['iodine'])) * np.exp(r * trips['out'])
    return sum(made.values()), sent


# --------------------------------------------------------------------------- second method: dated payments, one draw at a time

def asteroid_by_dates(d, i, q, years, trips):
    """The asteroid route for draw i as an explicit list of (year, dollars) and of deliveries, without the closed forms.
    Uses the same prices and masses, and its own bookkeeping of dates."""
    res = asteroid(d, q, years, trips)
    x = {k: float(v[i]) for k, v in d.items()}
    t = {k: float(v[i]) for k, v in trips.items()}
    m, n = float(res['plant_t'][i]), float(res['vehicles'][i])
    Rin, Rout = (np.exp((t[k] + x['moon_dv']) * 1e3 / (G0 * x['tug_isp'])) for k in ('in_dv', 'out_dv'))
    P, D = x['tug_payload'], x['tug_dry']
    p_in = (D + P) * (Rin - 1)
    p_out = (D + p_in) * (Rout - 1)
    ship = q / (1 - x['tug_loss'])
    size = ship * t['T'] * (1 + x['reserve']) / P / n
    first = t['out'] + x['setup_A'] + t['lead']
    lots = lambda life: [(k * life, min(1.0, (years - k * life) / life)) for k in range(int(np.ceil(years / life - 1e-9)))]
    pay = [(-first - 3, float(development(d, res['plant_t'])[i]))]
    count = sum(s for _, s in lots(x['plant_life']))
    price = x['z_plant'] * max(m * (count + x['spares'] * years) / 20, 1) ** np.log2(x['learning']) + x['launch'] * Rout
    pay += [(a - first, m * 1000 * price * s) for a, s in lots(x['plant_life'])]
    lost = 1 + x['tug_loss'] * x['tug_life'] / t['T']
    bought = n * sum(s for _, s in lots(x['tug_life'])) * lost
    unit = x['z_vehicle'] * D * 1000 * size ** 0.6 * max(bought, 1) ** np.log2(x['learning']) + D * 1000 * size * x['launch']
    pay += [(a - first, n * lost * unit * s) for a, s in lots(x['tug_life'])]
    kg = []
    step = 1 / 24
    for a in np.arange(step / 2, years, step):
        kg.append((a, q * 1000 * step))
        pay.append((a - first, m * 1000 * price * x['spares'] * step))
        pay.append((a - (t['T'] - t['lead']), ship / P * (p_in + p_out) * 1000 * (x['launch'] * 1.08 + x['iodine']) * step))
        pay.append((a - t['lead'] - t['T'] / 4, x['ops'] * step))
    pay.append((0, x['ops'] * first))
    pv = lambda rows: sum(v * (1 + x['r']) ** (-a) for a, v in rows)
    return pv(pay) / pv(kg)
