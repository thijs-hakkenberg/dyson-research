"""The reference collector without its laser sheet, and a version of common elements only (A-051; rq-2-38, rq-2-34).
Same draws as factory_fleet_model.py, so every comparison is pairwise. "assumed" means judgement."""
from __future__ import annotations
import numpy as np
import factory_fleet_model as F
import material_demand_model as M

COMMON = {
    "si_um": (10.0, 20.0, 50.0, "silicon cell, assumed; 20 um cells exist in the laboratory, 130 um is usual on the ground"),
    "glass_um": (25.0, 50.0, 100.0, "glass cover against ultraviolet and protons; 50-100 um is usual on satellites, 25 assumed"),
    "steel_um": (8.0, 10.0, 25.0, "steel foil as back, assumed"),
    "rest_kg": (0.01, 0.03, 0.08, "kg/m2 of wires, joints and edges, assumed"),
}


def common_film(n, seed=21):
    """kg per m2 of a film of silicon, glass, steel and aluminium. No indium, silver, polymer."""
    rng = np.random.default_rng(seed)
    p = {k: M.tri(rng.random(n), *v[:3], True) for k, v in COMMON.items()}
    return p["si_um"] * 2.33e-3 + p["glass_um"] * 2.5e-3 + p["steel_um"] * 7.85e-3 + p["rest_kg"]


def compare(n=10_000, seed=3, **fixed):
    m = M.draw(n, seed + 200)                                          # the draws factory_fleet_model uses for mass
    p = F.draw(n, seed, **fixed)
    out = {}
    for name, beam in (("with sheet", True), ("plain", False)):
        t = M.unit(m, beam).sum(0)
        imp, _ = F.imports(p, beam)
        out[name] = dict(t=t, machine_years=sum(F.work(p, beam).values()), per_factory=F.per_factory(p, beam), import_t=imp,
                         first_1000_usd=1e3 * t * 1e3 * M.earth_finished(p))
    film = common_film(n)
    out["film_kg_m2"], out["common_kg_m2"] = m["film_kg"], film
    out["common"] = dict(t=film * M.AREA / 1e3 + m["bus_t"])
    return out
