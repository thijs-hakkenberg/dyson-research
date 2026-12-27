"""Runs A-061, A-062 and A-063; writes results.json in the data folders. Under a minute. A-064: tug_station_legs.py."""
import json, sys
from functools import lru_cache
from pathlib import Path
import numpy as np
import refinery_model as R
import site_model as S
import small_swarm_model as W

OUT = Path(__file__).parent.parent / "data"
q = lambda x: [float(f"{v:.3g}") for v in np.percentile(x, [10, 50, 90])]


def save(folder, r):
    (OUT / folder / "results.json").write_text(json.dumps(r, indent=1)); print("==", folder); print(json.dumps(r, indent=1))


def site():
    pole = S.factory("lunar pole")
    res = {"gz": dict(rock_t_a_year=S.gz_rock(), rock_part_share=S.GZ["rock"] / 6.776, kg_per_t_rock=1e3 * S.GZ["rock"] / S.gz_rock(), GJ_per_t_alloy=311.34 * .75 * S.YEAR_S / 1e6 / 25), "sites": {}}
    for k in S.SITES:
        p, kw, dug = S.SITES[k]()
        f = S.factory(k)
        res["sites"][k] = dict(rock_t_per_t=q(dug), refinery_t_per_t=q(p), refinery_kW_per_t=q(kw), factory=q(f), against_pole=q(f / pole), a_third_faster=float((f > 4 / 3 * pole).mean()), below_half=float((f < .5).mean()))
    res["mare, ways through the night"] = {k: q(v) for k, v in S.factory("mare", "all").items()}
    res["cable_kg_per_kW"] = {str(v): round(float(S.cable(v)), 1) for v in S.CABLE_KV}
    res["mare without night"] = q(S.factory("lunar pole", ore=S.moon("mare")))
    res["tug_t_per_t"] = S.tug()
    res["parts from Earth by tug, 6%"] = {k: q(S.with_haul(S.factory(k), 0.06, S.tug())) for k in ("metal asteroid", *S.METAL)}
    res["metal carried by tug to a factory elsewhere"] = {k: q(S.with_haul(S.factory(k), 1.0, S.tug())) for k in ("metal asteroid", *S.METAL)}
    p, kw, dug = S.solid()
    res["cutting five times"] = q(S.factory("metal asteroid", ore=(p + 4 * R.asteroid(S.N, S.SEED + 2)[1]["cutting"], kw, dug)))
    g = S.grains("stony, much metal (H)")
    res["H, sorting plant three times as heavy"] = q(S.factory("stony, much metal (H)", ore=(3 * g[0], g[1], g[2])))
    keep = S.METAL["stony, little metal (LL)"]
    S.METAL["stony, little metal (LL)"] = (0.0199, 0.02, 0.0201)
    res["LL with 2% metal"] = q(S.factory("stony, little metal (LL)")); S.METAL["stony, little metal (LL)"] = keep
    plant_kw = np.median(S.moon("highland")[1]) + 2.5
    res["pole, arrays for one factory"] = dict(MW=round(float(plant_kw * 2400 * np.median(pole) / 1e3), 1), m2_at_25_percent=round(float(plant_kw * 2400 * np.median(pole) / 0.34)), m2_at_35_MW=round(35e3 / 0.34))
    return res


def size():
    sizes = (2400, 12_000, 20_000, 100_000, 768_000)
    row = lambda s, **k: (lambda a, b, _: dict(factory=q(b), faster=q(b / a), over_a_fifth=float((b > 1.2 * a).mean())))(*S.by_size(s, **k))
    f0, _, shares = S.by_size(2400)
    res = {"shares": {k: round(float(np.median(v)), 3) for k, v in shares.items()}, "pole": {str(s): row(s) for s in sizes}, **{k: {str(s): row(s, site=k) for s in sizes} for k in ("metal asteroid", "stony, much metal (H)")},
           "refinery gains as A-058 (0.9)": {str(s): row(s, refinery=0.9) for s in sizes}}
    @lru_cache(None)
    def med(k):
        return float(np.median(S.by_size(2400 * 1.25**k)[1]))
    f = lambda s: med(round(np.log(s / 2400) / np.log(1.25)))
    T = 320 * 2400.0
    way = lambda **k: round(S.years_to(T, f=f, **k), 1)
    res["years from 5 factories to the mass of 320"] = {"factories that copy whole": way(sites=None, copies=True), "small factories that grow in parts": way(sites=None), "five sites that grow in parts": way(sites=5),
                                                        "one site that grows in parts": way(sites=1), "five sites, whole copies": way(sites=5, copies=True)}
    res["chance to lose a site a year"] = {str(p): dict(years_five_sites=way(sites=5, loss=p), one_site_still_there_after_20=round((1 - p) ** 20, 2), all_five_lost_in_20=float(f"{(1 - (1 - p) ** 20) ** 5:.2g}")) for p in (0.005, 0.01, 0.02, 0.05)}
    return res


if __name__ == "__main__":
    save("factory-site", site()); save("site-size", size())
    r = W.results(q)
    A, km = 0.045, W.rope(1e-3, 0.045)["distance_km"]
    r["spacing in km that gives these days, any size of swarm"] = {k: {str(d): round(km * (d / W.days(1e-3, A, l)) ** (1 / 3)) for d in (30, 100, 365)} for k, l in {"aged 1% more": .01, "aged 2% more": .02, "all push gone": 1.0}.items()}
    save("small-swarm", r)
