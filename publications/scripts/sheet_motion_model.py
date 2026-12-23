"""How much do the 240 m collector and the 120 m emitter sheet move, and what of it reaches a tile? (rq-1-47, rq-2-36)

Low-order model. A round membrane with a fixed rim is split into its modes. Disturbances (sunlight noise, thruster
steps, steps of the turning joint, sudden slips in the rim) set each mode ringing; damping takes it out again. The
speed, slope and curvature that remain go into the error budget of one laser tile:
  - a pilot loop cancels movement along the beam, except what happens within one loop time
  - bending reaches a stiff tile only through its mounts and the pull of the sheet
  - the beam leads the relay, so a sideways error in tile position becomes a path error
  - tilt has to stay inside the steering stroke
Wrinkle slope follows from geometry: a sheet that is too long for its frame by a strain e must stand on edge by
sqrt(2 e) rms. Screening model, not finite elements. "assumed" in INPUT means judgement without a source.
"""
from __future__ import annotations
import numpy as np
from scipy.special import jn_zeros
import membrane_emitter_model as M
from power_link_model import C, UNIT_AU

SRP = M.SRP0 / UNIT_AU**2                       # N/m2 at 0.7 AU
BEND = 0.0373 * np.sqrt(2)                      # rms path error over a tile = BEND * curvature * side^2
SHEETS = {"collector": dict(R=120.0, kg=0.2), "emitter": dict(R=60.0, kg=1.5)}
DAY = 86400.0

# name: (low, mode, high, source). All drawn in log space.
INPUT = {
    "zeta": (0.002, 0.01, 0.03, "damping ratio. ROSA in orbit 0.005-0.061 (NTRS 20190000446), 20 m sail in vacuum 0.02-0.03 (NTRS 20050245054). Lower end added: friction damping fades at small amplitude (assumed)"),
    # disturbances
    "thrust": (0.02, 0.1, 0.5, "N per on/off step, electric thruster; assumed"),
    "firings": (2.0, 20.0, 200.0, "steps per day; assumed"),
    "arm": (5.0, 30.0, 120.0, "m, lever arm of a thruster step; assumed"),
    "inertia": (5e7, 1e8, 2.5e8, "kg m2, 9 t collector + 17 t emitter side by side; hand calculation"),
    "joint_step": (2e-6, 2e-5, 1.75e-4, "rad per step of the turning joint; high end 0.01 degree stepper; assumed"),
    "joint_rise": (0.5, 3.0, 10.0, "s, softness of the boom between joint and sheet; assumed"),
    "slip": (1e-6, 2e-5, 3e-4, "m, sudden slip in a rim joint; assumed. JWST tilt events are below 1e-7 m on a far stiffer frame (arXiv 2307.11179)"),
    "slips": (1.0, 10.0, 100.0, "slips per day; assumed"),
    "slip_rise": (0.001, 0.01, 0.1, "s; assumed"),
    "bay": (5.0, 15.0, 40.0, "m of rim that moves in one slip; assumed"),
    # shape
    "dT": (2.0, 8.0, 30.0, "K, uneven temperature across the sheet; assumed"),
    "dT_len": (3.0, 10.0, 30.0, "m, size of the warm and cold patches; assumed"),
    "make": (2e-5, 1e-4, 1e-3, "strain, length errors from making and seams; assumed"),
    "wrinkle_len": (0.3, 2.0, 10.0, "m, on a sheet of tiles: at least a few tiles; assumed"),
    "film_wrinkle_len": (0.02, 0.3, 2.0, "m, bare film; 0.014-0.045 m in 128 mm strips (Wong & Pellegrino 2006), longer in larger sheets (assumed)"),
    "off_axis": (0.0005, 0.002, 0.01, "rad, sheet normal against the beam; assumed"),
    "set_tilt": (0.0005, 0.002, 0.006, "rad, tiles set crooked on their feet, 0.1 mm over 5 cm is 0.002; assumed"),
    # tile and mount
    "D_tile": (0.3, 1.0, 10.0, "N m, bending stiffness of a tile; 0.43 mm solid silicon (1 kg/m2) gives 1.2, ribs more; hand calculation"),
    "D_link": (1e-5, 3e-4, 1e-2, "N m, bending stiffness of film and wiring under a tile; bare 25 um film 5e-6, 0.1 mm uncut copper 1e-2; hand calculation"),
    "k_mount": (10.0, 50.0, 1000.0, "N/m sideways, one tile foot; polymer blade ~30, steel blade ~2000; hand calculation"),
    "post": (0.002, 0.003, 0.006, "m, height of a tile foot; assumed"),
    "dT_oper": (20.0, 60.0, 100.0, "K, change from the temperature of assembly; assumed"),
    "tile_cte_k": (1.5e-8, 3e-8, 2.5e-7, "m/W, expansion / conductivity of the tile; silicon and SiC ~2e-8, alumina ~2.3e-7; material tables"),
    "tile_heat": (1000.0, 2000.0, 4000.0, "W/m2 of waste heat; 120 m sheet, half of the power lost"),
    # tile steering
    "stroke": (0.005, 0.010, 0.020, "rad each way; design choice, assumed"),
    "steer_time": (0.001, 0.01, 0.1, "s, steering loop; assumed"),
}
# the two ways to build the sheet: tension (N/m), stretch stiffness of film or links (N/m), thermal expansion (1/K)
BUILD = {
    "as specified": dict(tension=(0.3, 0.5, 2.0), stretch=(5e4, 9e4, 2e5), cte=(1.2e-5, 2e-5, 3e-5)),
    "built for it": dict(tension=(5.0, 10.0, 30.0), stretch=(2e3, 1e4, 5e4), cte=(5e-7, 2e-6, 5e-6)),
}
# polyimide: 20 ppm/K (DuPont Kapton HN data sheet), 3.5 GPa (Wong & Pellegrino) x 25 um = 9e4 N/m. "built for it" is assumed.


def _tri(u, lo, mo, hi):
    a, b, c = np.log([lo, mo, hi]); f = (b - a) / (c - a)
    return np.exp(np.where(u < f, a + np.sqrt(u * (c - a) * (b - a)), c - np.sqrt((1 - u) * (c - a) * (c - b))))


def draw(n=20_000, seed=1, build="as specified", **fixed):
    """Same seed gives the same draw of every input in every build; fixing one input leaves the others alone."""
    rng = np.random.default_rng(seed)
    p = {k: _tri(rng.random(n), *v[:3]) for k, v in INPUT.items()}
    p.update({k: _tri(rng.random(n), *BUILD[build][k]) for k in ("tension", "stretch", "cte")})
    old = M.draw(n, seed + 7)
    p.update({k: old[k] for k in ("tile", "tilt_err", "ref_err", "metrology", "tile_flat")})
    o = M.orbit(720); i = rng.integers(0, 720, n)
    p["dist"], p["lead"] = o["dist"][i], o["lead"][i]
    p["turn"] = p["lead"] * C / 2 / p["dist"]                       # rad/s, how fast the relay's direction turns
    for k, v in fixed.items():
        if k not in p:
            raise KeyError(k)
        p[k] = np.full(n, float(v))
    return p


# ---------- modes ----------
def _nodes(m_max=20, exact=30, top=1200):
    """Bessel zeros: the first 30 of each family one by one, then blocks standing for many modes each."""
    e = np.unique(np.round(np.geomspace(exact, top, 19)).astype(int))
    m, lam, w = [], [], []
    for k in range(m_max + 1):
        m += [k] * (exact + len(e) - 1)
        b = (np.sqrt(e[:-1] * e[1:]) + k / 2 - 0.25) * np.pi
        lam += [*jn_zeros(k, exact), *(b - (4 * k * k - 1) / (8 * b))]
        w += [1.0] * exact + list(np.diff(e))
    return np.array(m), np.array(lam), np.array(w, float)


MODE_M, MODE_L, MODE_W = _nodes()


def shape_rms(m, lam):
    """Rms over the disc of one mode's part in (r/R)^m cos(m theta)."""
    return np.where(m == 0, 2.0, np.sqrt(2.0)) / lam


def frequencies(tension, kg, R, count=6):
    lam = np.sort(np.concatenate([jn_zeros(m, count) for m in range(count)]))[:count]
    return lam / (2 * np.pi * R) * np.sqrt(tension / kg)


def ringing(p, R, kg, only=None, chunk=1000):
    """Mean squares over time and sheet of displacement, speed and acceleration, by cause.

    A step that starts a mode at amplitude A, r times a second, leaves r A^2 / (4 zeta omega) on average.
    """
    n = len(p["tension"]); c = np.sqrt(p["tension"] / kg)
    names = ("sunlight", "thrusters", "turning joint", "slips")
    out = {k: np.zeros((3, n)) for k in names}
    m0, m1 = MODE_M == 0, MODE_M == 1
    G2 = shape_rms(MODE_M, MODE_L) ** 2
    mass = SHEETS["collector"]["kg"] * M.UNIT_AREA + SHEETS["emitter"]["kg"] * np.pi * 60.0**2
    for s in range(0, n, chunk):
        q = {k: v[s:s + chunk, None] for k, v in p.items()}
        w = MODE_L * c[s:s + chunk, None] / R
        cut = w < 2 * c[s:s + chunk, None] / q["tile"]                # a sheet of tiles carries no shorter waves
        ring = 4 * q["zeta"] * w
        a0, a1 = q["thrust"] / mass, q["thrust"] * q["arm"] / q["inertia"] * R
        soft = lambda t: 1 / (1 + (w * t) ** 2)
        g = 2 * q["bay"] / (2 * np.pi * R) * np.sinc(MODE_M * q["bay"] / (2 * np.pi * R))
        g = np.where(m0, g / 2, g)
        x2 = {
            "sunlight": m0 * G2 * (SRP / kg) ** 2 * (1.3e-3 * (1e-3 * 2 * np.pi / w) ** (1 / 3)) ** 2 / (8 * q["zeta"] * w**3),
            "thrusters": (m0 * a0**2 + m1 * a1**2) * G2 / w**4 * q["firings"] / DAY / ring,
            "turning joint": m1 * G2 * (q["joint_step"] * R) ** 2 * soft(q["joint_rise"]) * q["turn"] / q["joint_step"] / ring,
            "slips": G2 * (g * q["slip"]) ** 2 * soft(q["slip_rise"]) * q["slips"] / DAY / ring,
        }
        for k in names:
            y = x2[k] * MODE_W * cut
            out[k][:, s:s + chunk] = [y.sum(1), (y * w**2).sum(1), (y * w**4).sum(1)]
    if only:
        out = {k: v for k, v in out.items() if k in only}
    x, v, a = np.sqrt(sum(out.values()))
    return dict(x=x, v=v, a=a, c=c, by_cause={k: np.sqrt(u) for k, u in out.items()})


# ---------- shape ----------
def wrinkle_slope(excess):
    """Rms slope of a sheet that is too long by the strain `excess`: strain = mean(slope^2) / 2."""
    return np.sqrt(2 * np.maximum(excess, 0.0))


def shape(p, R, kg, length="wrinkle_len"):
    excess = p["cte"] * p["dT"] + p["make"] - p["tension"] / p["stretch"]
    s = wrinkle_slope(excess)
    return dict(excess=excess, taut=excess <= 0, wrinkle=s, wrinkle_curv=s * 2 * np.pi / p[length],
                wrinkle_height=np.sqrt(2) * s * p[length] / (2 * np.pi), sag=SRP * R**2 / (4 * p["tension"]),
                sag_slope=SRP * R / (2 * p["tension"]) / np.sqrt(2), sag_curv=SRP / (2 * p["tension"]))


def mount_share(p):
    """Share of the sheet's curvature that a stiff tile takes over: wiring stiffness plus the pull of the bent sheet."""
    return (p["D_link"] + p["tension"] * p["tile"] ** 2 / 8) / p["D_tile"]


# ---------- one tile ----------
def _amp(sig):
    """Mean field a tile without steering still sends the right way; sig = slope per axis in tile beam widths."""
    g = np.linspace(-6, 6, 4001); w = np.exp(-g * g / 2); w /= w.sum()
    grid = np.geomspace(1e-3, 1e2, 200)
    y = np.array([(np.sinc(g * s) * w).sum() for s in grid])
    return np.interp(np.log(np.clip(sig, 1e-3, None)), np.log(grid), y) * np.minimum(1, 1e2 / np.maximum(sig, 1e-9))


def tile_errors(p, sheet="emitter", on_film=False, steer=True, measured=True, loop=None, only=None, gain=1.0):
    R, kg = SHEETS[sheet]["R"], SHEETS[sheet]["kg"]
    vib = ringing(p, R, kg, only)
    vib.update({k: vib[k] * gain for k in "xva"})                    # gain: what if the sheet shakes harder than modelled
    sh = shape(p, R, kg, "film_wrinkle_len" if on_film else "wrinkle_len")
    curv = np.sqrt(sh["wrinkle_curv"] ** 2 + sh["sag_curv"] ** 2 + (vib["a"] / vib["c"] ** 2) ** 2)
    slope = np.sqrt(sh["wrinkle"] ** 2 + sh["sag_slope"] ** 2 + (vib["v"] / vib["c"]) ** 2 + p["set_tilt"] ** 2)
    a, D = p["tile"], p["D_tile"]
    per_s = M.pilot_photons(p["dist"], a, 1.0)
    # best loop time for speed * t against photon noise ~ t^-1/2, inside the hardware's 10 us - 0.1 s
    t = np.clip((1 / (M.K * vib["v"] * np.sqrt(per_s) * 2)) ** (2 / 3), 1e-5, 0.1) if loop is None else np.full_like(a, loop)
    side = p["metrology"] if measured else np.hypot(p["cte"] * p["dT"] * p["dT_len"] / np.sqrt(2),
                                                    p["off_axis"] * np.hypot(sh["sag"] / np.sqrt(12), vib["x"]))
    share = np.ones_like(a) if on_film else mount_share(p)
    e = {
        "motion within a loop": vib["v"] * t,
        "sheet bending in tile": BEND * curv * share * a**2,
        "tile feet pushed sideways": np.zeros_like(a) if on_film else BEND * p["k_mount"] * p["cte"] * p["dT_oper"] * p["post"] / D * a**2,
        "heat through tile": BEND * p["tile_cte_k"] * p["tile_heat"] / 2 * a**2,
        "tile tilt": np.hypot(p["tilt_err"], vib["a"] / vib["c"] * p["steer_time"]) * a / np.sqrt(6),
        "sideways position": p["lead"] * side,
        "tile optics": p["tile_flat"],
        "pilot noise": 1 / np.sqrt(per_s * t) / M.K,
        "phase reference": 2 * p["ref_err"],
    }
    path = np.sqrt(sum(v**2 for v in e.values()))
    kept = 1 - np.exp(-(np.maximum(p["stroke"] - p["off_axis"], 0) / slope) ** 2) if steer else _amp(slope / np.sqrt(2) * a / M.LAM) ** 4
    return dict(by_cause=e, path=path, slope=slope, kept=kept, quality=M.strehl(path) * kept, loop=t, share=share, vib=vib, shape=sh)


MOTION = ("motion within a loop", "sheet bending in tile", "tile feet pushed sideways", "tile tilt", "sideways position")
OPTIONS = {
    "1 lasers on the collector film": dict(build="as specified", sheet="collector", on_film=True, steer=False, measured=False),
    "2 stiff tiles, no steering": dict(build="as specified", steer=False, measured=False),
    "3 plus steering": dict(build="as specified", steer=True, measured=False),
    "4 plus measured positions": dict(build="as specified", steer=True, measured=True),
    "5 same, sheet built for it": dict(build="built for it", steer=True, measured=True),
}


def outage(p, sheet="emitter", v_lim=None, spare=8e-8, chunk=100):
    """Share of time after thruster steps and slips in which the sheet moves too fast for the loop (> `spare` metres)."""
    R, kg = SHEETS[sheet]["R"], SHEETS[sheet]["kg"]
    lim = spare / tile_errors(p, sheet)["loop"] if v_lim is None else np.full(len(p["tile"]), v_lim)
    mass = 0.2 * M.UNIT_AREA + 1.5 * np.pi * 3600
    c = np.sqrt(p["tension"] / kg); t = np.concatenate([[0], np.geomspace(1e-2, 1e6, 240)])
    m0, m1 = MODE_M == 0, MODE_M == 1; G2 = shape_rms(MODE_M, MODE_L) ** 2 * MODE_W
    res = {"thrusters": np.zeros(len(c)), "slips": np.zeros(len(c))}
    for i in range(len(c)):
        w = MODE_L * c[i] / R; k = w < 2 * c[i] / p["tile"][i]
        a1 = p["thrust"][i] * p["arm"][i] / p["inertia"][i] * R
        g = 2 * p["bay"][i] / (2 * np.pi * R) * np.sinc(MODE_M * p["bay"][i] / (2 * np.pi * R)) * np.where(m0, 0.5, 1)
        v0 = {"thrusters": (m0 * (p["thrust"][i] / mass) ** 2 + m1 * a1**2) * G2 / w**2 / 2,
              "slips": G2 * (g * p["slip"][i]) ** 2 / (1 + (w * p["slip_rise"][i]) ** 2) * w**2 / 2}
        decay = np.exp(-2 * p["zeta"][i] * np.outer(t, w[k]))
        for name, rate in (("thrusters", "firings"), ("slips", "slips")):
            bad = decay @ v0[name][k] > lim[i] ** 2
            res[name][i] = min(1.0, (t[bad].max() if bad.any() else 0.0) * p[rate][i] / DAY)
    return res


def wheel_jitter(imbalance=5e-6, hz=50.0, mass=26_000.0, q=100.0, loop=7e-5):
    """Reaction wheel with a static imbalance (kg m): rim movement (m), at a rim resonance, and what the loop leaves."""
    force = imbalance * (2 * np.pi * hz) ** 2
    rim = force / (mass * (2 * np.pi * hz) ** 2) * q
    return dict(force=force, rim=rim, after_loop=rim * min(1.0, 2 * np.pi * hz * loop))


def lattice_cutoff(tension, kg, tile):
    """Highest frequency (Hz) a sheet of tiles can carry; faster shaking dies out within a few tiles."""
    return np.sqrt(tension / kg) / (np.pi * tile)


def rim(tension, R=60.0, margin=3.0, radius=0.2, E=1e11, rho=1600.0):
    """Carbon tube ring that carries the tension without buckling (q = 3 E I / R^3): wall (m) and mass (kg)."""
    wall = margin * tension * R**3 / (3 * E * np.pi * radius**3)
    return dict(push=tension * R, wall=wall, mass=2 * np.pi * radius * wall * rho * 2 * np.pi * R)
