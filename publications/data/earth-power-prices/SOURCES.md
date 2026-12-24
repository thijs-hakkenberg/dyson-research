# Sources of the prices (A-023), opened 2026-12-24

Used by `publications/scripts/earth_power_prices.py`. Full text unless marked. Low / mode / high. **Every mode is our judgement.**
Pounds at 1.28 dollars, the rate the UK report itself implies. Older dollars are quoted as printed, not inflated.

## Made on Earth: hardware, $ per kg

| Source | Value | Conditions |
|---|---|---|
| [UK government, RAF036/2425, 2025](https://assets.publishing.service.gov.uk/media/698f167c7da91680ad7f43ad/SBSP-enabled-pathways-to-net-zero-final-report-raf036-2425.pdf) (Frazer-Nash, Space Solar, Imperial) | first of a kind £780, with 50-100% optimism added £1,170-1,560; times 0.378 by 2040 | 88 t satellites, a **developer's own figure**; learning 90% per doubling, 8,700 t built by 2040, plus four generations. So about $380-750 in 2040 |
| same report, citing SpaceNews analysts | Starlink V1 $200,000 (£600/kg), V2 mini $800,000 (£858/kg), V3 forecast $1.2M (£626/kg); a GEO communications satellite £46,800/kg | **analyst estimates**, no company figure found; thousands built. The original article refused our request |
| [NASA OTPS 2024](https://www.nasa.gov/wp-content/uploads/2024/01/otps-sbsp-report-final-tagged-approved-1-8-24-tagged-v2.pdf), Tables 2 and module table | $6.9B for 5,900 t and $8.3B for 10,000 t: **$1,170 and $830/kg** (our division) | FY22; first module $1M, 75% learning, 1.5-2 million modules |
| [Mankins 2012](https://nasa.gov/wp-content/uploads/2017/07/niac_2011_phasei_mankins_spsalpha_tagged.pdf) (NASA NIAC) | floor $200/kg by assumption; first unit $250,000/kg, 66% learning | 2012; 500 MW and 2 GW stations. "No CER below $200/kg" is a choice, not a result. |
| [NPS symposium paper 2023](https://dair.nps.edu/bitstream/123456789/4817/1/SYM-AM-23-047.pdf) | $13M for 500 kg: $26,000/kg | model input for a military constellation of 126 |
| [MMR-SPS 2025](https://arxiv.org/pdf/2512.15541), Tables II-IV | space segment $15.2B for 9,160 t over 30 years: $1,660/kg all in | 1 GW; design + development + transport + construction + upkeep |

**Learning per doubling:** 75% modules, 85% servicers (NASA); 90% (UK); 66% (Mankins). Used only to judge the ranges.

## Launch and transfer

| Source | Value |
|---|---|
| [Aerospace Corporation, June 2026](https://csps.aerospace.org/sites/default/files/2026-06/Jones_SuperHeavyLift_FINAL20260614.pdf), Table 1 | Falcon Heavy $1,400/kg to low orbit (partly reused, 64 t); Starship $67-900, from company statements of 2022; scenarios of $67, 133 and 233/kg after about ten reuses. All for a full rocket |
| [Trade press on the SpaceX share offer, June 2026](https://www.advanced-television.com/2026/06/09/spacex-forecasts-plummeting-launch-costs/) | Falcon 9 $2,700, Falcon Heavy $1,400/kg (second hand; the filing was not opened) |
| [Article on a 10-K filing](https://liveinthefuture.org/stories/starship-90-million-launch-cost.html) | one Starship launch in 2029 for $90M: $600/kg at 150 t, $900 at 100 t (second hand; not shown at that payload yet) |
| NASA OTPS 2024 | $1,000/kg baseline, $500 best case; 12 refuelling flights per flight to GEO: $65.2B for 5,900 t, about **$11,000/kg** in GEO. With electric transfer 17.2% more mass |
| UK 2025 | £770-1,100/kg to low orbit in 2030, £550-770 in 2040; 1.5 times that to a high elliptical orbit; insurance 15% of satellite value in 2030, 10% in 2040 |
| Mankins 2012 | $500/kg to low orbit and $500/kg on to GEO |
| [DOE/NASA 1978](https://nss.org/wp-content/uploads/2017/07/SSP-DOE-1978-space-solar-power-Reference-System-Report.pdf) | 0.25 kg of propellant per kg to GEO with electric transfer, 2.1 with chemical |

No published price for heavy cargo to GEO by electric tug was found; the factor 1.2 / 1.6 / 2.5 rests on the lines above.

## Assembly in orbit

MMR-SPS: construction $2.88B for 9,160 t, $314/kg. NASA: $78.9B for the assembly phase less $65.2B launch leaves about $2,300/kg,
with the first servicer at $1B; its best case takes $100M, hence about a tenth. **Nothing of this size has been assembled; all are paper figures.**

## Ground station

| Source | $ per W |
|---|---|
| UK 2025 | £6.4-8.0 per m2, and £0.15 per W for the grid link. Our 10 GW needs 220 km2 (hand calculation), so about 0.4 |
| MMR-SPS | $1.7B to develop and build for 1 GW: 1.7 |
| NASA OTPS | ground segment $3.12B (one site) and $8.27B (five sites) for 2 GW: 1.6 and 4.1 |

The project uses 2.0 / 3.2 / 5.0. The sourced middle is about half of that. This helps every space route.

## Laser emitter sheet, kg per m2 (about 1 kW of light per m2)

**No built or designed sheet with a stated mass was found.** [Lubin 2016](https://arxiv.org/pdf/1604.01356): amplifiers at 5 kg/kW, a roadmap to 1 kg/kW.
[Lubin 2014](https://www.deepspace.ucsb.edu/wp-content/uploads/2013/09/SPIE-Optical-Engineering-Towards-Directed-Energy-Planetary-Defense-Lubin-at-al-2014.pdf): optics below 1 kg/m2 are the goal and apart from thin film lenses "no current technology can meet this
goal". So 1.5 / **3.0** / 6.0, was 0.8 / 1.5 / 4.0. Lubin 2016 also uses 25 kg per kW of heat for radiators; we leave that out, in the swarm's favour.

## Made in space

**There is no price.** Nobody has sold or built anything from lunar or asteroid material. Found:

- [Metzger 2023](https://arxiv.org/pdf/2303.09011): model for lunar propellant. Its factory hardware costs $23,000-61,000/kg to build and $50,000-1,900,000/kg to develop
  (2022 dollars, from five studies). It argues lunar water can beat Earth water in GEO; it quotes earlier authors who find the opposite. Water, not structure.
- [NASA/SSI study of the 1970s](https://settlement.nss.org/spaceres/IV-2apa.html): raw material to a factory in space at 11-28 per kg, unit and year unclear in the text. Raw, not finished. Not used.
- [SSI 1985](https://nss.org/wp-content/uploads/2017/07/1985-SPS-Lunar-Materials-Study.pdf): assumes lunar material costs a fiftieth of Earth material in GEO. An assumption, not a cost.
- Our own Paper 05 (`water_extraction_model.py`): asteroid **water** at L4/L5 $3,333/kg median. That is ten times the $340/kg this project uses for **finished** relays.

## Ground solar and wind with storage

All from [IRENA, May 2026](https://www.irena.org/-/media/Files/IRENA/Agency/Publication/2026/May/IRENA_TEC_24-7_renewables_2026.pdf) (Figures 3, 4, 11, 16; annexes B-D), real 2025 dollars, 20 years, one year of building.
IRENA uses 7.5% for non-OECD countries and 5% for the others; we bring all to 5%. Reliability 95%: 5% of the hours are **not** covered.

| Site | 2025 as printed | at 5% | 2030 at 5% |
|---|---|---|---|
| Hebei, China | 54 | 54 | 37 |
| Bahia, Brazil | 65 | 55 | 38 |
| Central Oman | 69 | 59 | 40 |
| Rajasthan, India | 79 | 67 | 46 |
| North West, South Africa | 80 | 68 | 42 |
| Queensland, Australia | 82 | 82 | 58 |
| Tabernas, Spain | 91 | 91 | 58 |
| Schleswig-Holstein, Germany (wind) | 91 | 91 | 73 |
| Nevada, USA | 113 | 113 | 77 |

- 2035: solar $33-59/MWh as printed. Abu Dhabi, 1 GW round the clock: $70 at $5.94B, 5%, 20 years; our formula gives the same.
- From 95% to 99%: $34 to 46 at the best Chinese sites, times 1.35. For other places this factor is **assumed**.
- **Winter.** [IEA PVPS 2026](https://iea-pvps.org/wp-content/uploads/2026/02/IEA-PVPS-T16-07-2026-REPORT-Firm-Power-2026.pdf): 37 European countries, ten weather years, solar and wind. With batteries only firm power costs 3.72 times plain power;
  with hydrogen turbines for 7.5% of the energy 1.32 times. We multiply by about $55, **assumed**. Solar and batteries alone in Italy: €414/MWh at 99% certainty. The report warns that typical-year data underestimate the cost.
- [Ember 2025](https://ember-energy.org/latest-insights/solar-electricity-every-hour-of-every-day-is-here-and-it-changes-everything/) (page only): Las Vegas 97% at $104/MWh; Birmingham reaches 62%. Consistent with IRENA's Nevada.

## Not opened

ESA SOLARIS reports of Arthur D. Little and Thales (server not reachable); the Caltech cost paper in *Joule* (refused; its abstract gives 9.4 cents/kWh);
the SpaceX filing; SpaceNews on Starlink; JAXA cost papers (a search listing only: a ceiling of 1.2 trillion yen for 1 GW, not an estimate).
[Frazer-Nash for ESA 2022](https://editor.fnc.co.uk/media/fi4pvbgv/space-based-solar-power-final-report.pdf) was opened: €4.8-9.8B to build 1.44 GW, launch at €454-3,301/kg; it gives no price per kg of hardware.
