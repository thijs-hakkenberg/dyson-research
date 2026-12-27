"""Fourteenth batch: whole plants on Earth against our list of machines (A-080), a refinery test on Earth (A-081), a small first factory shipped line by line (A-082).
Ranges are low, middle, high; assumed unless a source is named."""
from __future__ import annotations
import numpy as np
import building_order_model as B
import first_step_model as F
import site_model as S
import supply_model as P

# ---------- A-080 ----------
OURS = 1500.0                                 # t of machinery a year of a factory of 2,400 t
SIZE_EXP = (0.60, 0.75, 0.90)                 # mass of a plant goes as output to this power; usual range for process plants, assumed
STEEL = dict(t=250_000.0, out=(2.9e6, 3.6e6, 4.3e6))          # Dortmund to Zhangjiagang: sinter plant, blast furnace, steel works, hot mill (Trends 2005, opened). Output: the lines it lists hold 2.9 to 4.3 million t a year
POT = dict(shell=44.0, busbar=47.0, out=540_000 / 424, waste=(0.022, 0.025), life=(4.0, 7.0), rest=(20.0, 40.0, 80.0))     # Alba line 6: shell opened, busbar and pots from search results; lining = waste per t of metal x life (search results); superstructure, bath assumed
ALUMINA = dict(t=142_000.0, out=(1.1e6, 2.5e6, 3.8e6), per_t=1.93)     # Gove, steel only (Recycling Today, opened); 1.1 million t in 1981 (search result), 3.8 from memory
CARS = dict(t=40_000.0, out=(400_000.0, 500_000.0, 700_000.0))         # Giga Texas, steel of the building; 250,000 cars a year (search results) of 1.6-2.8 t


def plants(n=20_000, seed=84):
    """t standing per t a year, at our size, per plant; and the list with its lines replaced."""
    rng = np.random.default_rng(seed)
    tri = lambda v: rng.triangular(*v, n)
    e = tri(SIZE_EXP)
    at = lambda mass, out, e: mass / out * (OURS / out) ** (e - 1)
    steel = at(STEEL["t"], tri(STEEL["out"]), e)
    lining = rng.uniform(*POT["waste"], n) * rng.uniform(*POT["life"], n) * POT["out"]
    pot = (POT["shell"] + POT["busbar"] + lining + tri(POT["rest"])) / POT["out"]              # one pot makes 1,270 t a year: our size, no rule needed
    o = tri(ALUMINA["out"])
    alumina = at(ALUMINA["t"], o, tri(SIZE_EXP)) * ALUMINA["per_t"]
    cars = at(CARS["t"], tri(CARS["out"]), tri(SIZE_EXP))
    w = B.lines(n, seed)
    rest = sum(w[k] for k in ("machining", "motors", "robots", "power"))
    tot = sum(w.values())
    mill = w["casting"] + w["rolling"]
    return dict(steel=steel, pot=pot, alumina=alumina, cars=cars, refining=w["refining"], ore_to_sheet=w["refining"] + mill, halls=w["halls"], list=tot, by_steel=steel + cars + rest, by_aluminium=pot + alumina + mill + cars + rest,
                raw_steel=STEEL["t"] / np.array(STEEL["out"]), raw_cars=CARS["t"] / np.array(CARS["out"]))


# ---------- A-081 ----------
UNIT = 7.0                                    # t, the unit of the refinery (Guerrero-Gonzalez and Zabel 2023)
ERR = dict(exponent=0.06, gravity=(0.10, 0.20, 0.35), wear=(0.10, 0.20, 0.35), weigh=0.05)   # standard deviations of the logarithm; wear: with three months of test, falls with the root of time
GROUND = (0.05, 0.15, 0.40)                   # price of a test rig over that of flight equipment
SOIL = (9_500.0, 15_000.0, 29_250.0)          # $ per t of imitation highland soil, bulk price of one maker (page opened: 9,500; others from search results)
CREW = (5e6, 15e6, 40e6)                      # $ a year for people, building and power


def refinery_test(size, months, n=20_000, seed=85):
    rng = np.random.default_rng(seed)
    p = F.money(n, seed)
    var = (ERR["exponent"] * np.log(max(UNIT / size, 1.0))) ** 2 + P.tri(rng, ERR["gravity"], n) ** 2 + P.tri(rng, ERR["wear"], n) ** 2 * 3.0 / months + ERR["weigh"] ** 2
    dev = p["dev"] * F.FIRST * (size / F.FIRST) ** p["exp"]
    rock = S.gz_rock() * size / 6.8 * months / 12                                          # 115 t of rock a year in a plant of 6.8 t
    cost = (dev + F.built(p, 0.0, size)) * P.tri(rng, GROUND, n) + rock * P.tri(rng, SOIL, n) + P.tri(rng, CREW, n) * (3.0 + months / 12)
    return np.sqrt(var), cost, rock


# ---------- A-082 ----------
PART = {"casting": (0.20, 0.30, 0.45), "rolling": (0.15, 0.25, 0.40), "machining": (0.30, 0.45, 0.60), "motors": (0.04, 0.06, 0.10)}     # share of a finished machine that comes finished from Earth while the line is missing; assumed


def ship(size, late=(), busy=0.5, dev_size=None, n=400, limit=40.0, full=2400.0, seed=77):
    """A first factory of `size` t. Lines in `late` stay on Earth until their smallest machine would be busy for the share `busy`.
    dev_size: development priced as for a first factory of this size, whatever is sent first.
    $ and t until every line is there and all make what a balanced factory of `full` t makes. late=() is A-069 with the prices of A-077."""
    p = F.money(n, seed)
    w, low, own, lead = P.smallest(n)
    rng = np.random.default_rng(seed + 5)
    part = {k: P.tri(rng, PART[k], n) for k in PART}
    names = [k for k in w if k != "halls"]
    N, L = np.array([w[k] for k in names]), np.array([low[k] for k in names])
    halls = w["halls"] / N.sum(0)
    goal = full / sum(w.values())
    here = np.array([np.full(n, k not in late) for k in names])
    room = size / (1 + halls)

    def share(o_room, here):
        lo, hi = np.zeros(n), np.full(n, full / N.sum(0).min())
        for _ in range(45):
            o = (lo + hi) / 2
            over = (np.maximum(N * o, L) * here).sum(0) > o_room
            lo, hi = np.where(over, lo, o), np.where(over, o, hi)
        return lo
    for _ in range(3):                                                                         # a line that is busy from the first day goes along
        o = share(room, here)
        here = here | ((N * o >= busy * np.maximum(L, 1e-9)) & (o > 0))
    o = share(room, here)
    ok0 = (L * here).sum(0) <= room
    have = np.maximum(N * o, L) * here
    plan = have.copy()
    kinds = lambda h: (L * h).sum(0) * (1 + halls) + 25.0                                         # t of design: development follows the kinds of machine that go, and the size of the first factory
    dev = lambda h, m: p["dev"] * F.FIRST * (m / F.FIRST) ** p["exp"] * (kinds(h) / kinds(np.ones_like(h)))
    spent, earth = dev(here, dev_size or size) + F.built(p, 0.0, float(size)) + p["land"] * size, np.full(n, float(size))
    paid_dev = dev(here, dev_size or size)
    dt, t, done = P.DT, 0.0, np.full(n, np.inf)
    lag, row = np.maximum(np.round(lead / dt).astype(int), 1), np.arange(n)
    pipe = np.zeros((lag.max() + 1, len(names), n))
    for s in range(int(limit / dt)):
        live = ~np.isfinite(done)
        out = np.where(here, have / N, np.inf).min(0)
        mass = have.sum(0) * (1 + halls)
        c = np.clip(own + (0.94 - own) * np.log(np.maximum(mass, 1) / 100) / np.log(full / 100), 0.4, 0.94)
        gone = sum(part[k] * ~here[names.index(k)] for k in PART)
        c = np.maximum(c * (1 - np.minimum(gone, 0.9)), 0.05)
        new = np.maximum(out * P.SHARE / c - P.WEAR * mass, 0.0) * dt
        bought = (new + P.WEAR * mass * dt) * (1 - c)
        come = ~here & (N * out >= busy * L)                                                      # these lines are sent now
        sent = (L * come).sum(0)
        disc = (1 + F.RATE) ** -t
        if come.any():
            here = here | come
            have, plan = have + L * come, plan + L * come
            d = dev(here, dev_size or size)
            spent = spent + np.where(live, (d - paid_dev) * disc, 0.0)
            paid_dev = d
        load = np.where(live, bought + sent, 0.0)
        spent = spent + (F.built(p, earth, earth + load) + p["land"] * load + p["ops"] * dt * live) * disc
        earth = earth + load
        lvl = np.where(here, plan / N, np.inf).min(0)
        a, b = lvl, lvl + new / N.min(0) + 1e-12
        for _ in range(22):
            x = (a + b) / 2
            over = (np.maximum(N * x - plan, 0) * here).sum(0) * (1 + halls) > new
            a, b = np.where(over, a, x), np.where(over, x, b)
        add = np.maximum(N * a - plan, 0) * here
        plan = plan + add
        for j in range(len(names)):
            pipe[(s + lag) % pipe.shape[0], j, row] += add[j]
        have = have + pipe[s % pipe.shape[0]]
        pipe[s % pipe.shape[0]] = 0.0
        t += dt
        full_now = here.all(0) & ((have / N).min(0) >= goal * 0.999)
        done = np.where(full_now & live, t, done)
        if np.isfinite(done).all():
            break
    bad = ~ok0 | ~np.isfinite(done)
    nan = lambda v: np.where(bad, np.nan, v)
    return dict(years=nan(done), dollars=nan(spent), earth=nan(earth), grows=float((~bad).mean()))
