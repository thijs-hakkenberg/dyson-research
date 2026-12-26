# Sources: computing in orbit against the ground (A-048), opened 2026-12-26

**Kind:** *proposal* = a design or plan on paper; *seller* = claim by a company that sells it; *estimate* = outside model or forecast; *measured* = data from working hardware.
**Read:** *full* = text downloaded and searched; *part* = only the free part of a paid article; *page* = read through a summarising tool; *search summary* = not opened, never carries a result.
Prices of flight hardware and firm ground power: `../earth-power-prices/SOURCES.md`.

## For and against computing in orbit

| Source | Kind, tone | Read | Used |
|---|---|---|---|
| [Forethought, May 2026](https://www.forethought.org/research/will-we-really-put-data-centers-in-space) | estimate, favourable with doubts | full | parity near $100/kg. 1 GW over five years: ground $36.8-42.5B, space 48.2 / 35.0 / 30.3B at $250 / 100 / 50 per kg, computers $25.6B of each. Arrays 17.6 kg and $1,198 per kW, or 8.4 kg and $752: **$68-89 per kg**. Radiator 2.4-3.6 kg/m2 at 25-45 C. Array fades 8% a year. Lost computers ~9% a year. Starship by reuse: $475, 228, 93, 51, 32, 19 per kg; floor ~$13 |
| [Turyshev, JPL, arXiv 2604.27197](https://arxiv.org/pdf/2604.27197) | estimate, critical | full | 34-59 kg/kW; array 16.9 (100 W/kg), radiator 12.5 (350 K, 5 kg/m2, 2,500 m2/MW), fixed mass 5-30; overhead 1.25; launch **and** building together $250-1,000 per kg against $10-40/W on the ground |
| [NextBigFuture, Nov 2026](https://www.nextbigfuture.com/2026/11/where-jpls-turyshev-gets-orbital-ai-data-center-mass-and-costs-wrong.html) | favourable; repeats a **seller's** figures | full | SpaceX AI1: 75 kW per tonne = 13.3 kg/kW, 210 kW of array for 175 kW, 250 W/m2, 160 m2 radiator at ~365 K. Not flown; specification changed once already; prototype planned for early 2027. Quotes Mach33: 99.998% available |
| [SemiAnalysis, 2026](https://newsletter.semianalysis.com/p/to-boldly-go-the-case-for-space-datacenters) | estimate, critical now, open later | part (its forecast is paid) | 2026: $3.1M besides computers for 30.5 kW in orbit, 0.38M on the ground; cost of computing 4.4 times the ground; parity **about 2040** in its base case. Computers $32/W. 3-6% of GPUs a year need a hand. Space works 95% of the time, 20% spares. Money 15% and 10.3%. Ground building $10-20/W, power on site $110-170/MWh, no wait |
| [Google Suncatcher, arXiv 2511.19468](https://arxiv.org/pdf/2511.19468) | proposal, with **measured** beam tests | full | 750 rad in five years behind 10 mm of aluminium; memory errors from 2 krad, no hard failure to 15 krad; launch at or below $200/kg by the mid-2030s |
| [Gaalema and others, arXiv 2604.07760](https://arxiv.org/html/2604.07760) | proposal, favourable | full | one panel as array, computer and radiator: ~3.1 kg/m2 in all, >100 kW per tonne |
| [Epoch AI, May 2026](https://epoch.ai/data-insights/ai-datacenter-cost-breakdown) | estimate from US data | full | 1 GW on the ground: computers and network $26.1B, building 11.4B, land and substation 0.34B; a year: energy 594M at 8.34 cents and 71% load, tax 143M, upkeep 120M, labour 40M, land 13M, water 6M; overhead 1.14 |
| [KPMG, 2026](https://assets.kpmg.com/content/dam/kpmgsites/sg/pdf/2026/05/benchmarking-capex-and-opex-in-the-global-data-centre-market.pdf.coredownload.inline.pdf) | estimate | full | Europe: building 6.7-8.5, equipment 3.5-3.8 $/W |
| [Llama 3 paper, arXiv 2407.21783](https://arxiv.org/pdf/2407.21783) | **measured** | full | 419 unplanned stops in 54 days on 16,000 GPUs; 78% confirmed or suspected hardware |
| [LBNL, Queued Up 2026](https://eta-publications.lbl.gov/sites/default/files/2026-06/queued_up_2026_edition.pdf) | **measured** | full | power plants finished in 2025 took a median of 61 months from request to operation. For large *loads* we have a press figure only: about four years (JLL, search summary) |

## Launch price, $ per kg to low orbit

| Source | Value | Read |
|---|---|---|
| [PNAS Nexus 2026](https://academic.oup.com/pnasnexus/article/5/7/pgag217/8732400) | world average 3,868 in 2025, 1,600 in 2030, 300 in 2040; slowest case 75% below today in 2040 (~970, our sum). The 700 we use for 2035 is our interpolation | full |
| [Morgan Stanley, in the press](https://www.louisvelazquez.com/morgan-stanley-finds-bigger-story-in-spacexs-100-billion-bet/) | SpaceX's own cost 500 in 2030, below 200 in 2035, below 150 in 2040 | full, second hand |
| [Balerion](https://balerionspace.substack.com/p/bsv-insights-0015-spacex-and-a-new) | price 1,000 in 2030 and 200 in 2035; own cost 300-500, then ~100 | full; an investor in space |
| [Mach33](https://research.33fg.com/analysis/lower-launch-costs-expand-markets-spacex-captures-the-initial-economics) | 2040: own cost 18 (8-45), ticket 24 | page; sells space research |
| [First recovery of both stages, 21 Dec 2026](https://finance.biggo.com/news/26ae4a82-34fc-490f-a8d9-edeed5e8fa2d) and [a check of the $312 claim](https://shattered.io/starship-312-per-kg-estimate-15-million-flight-48-tonnes-dec-24/) | first time both stages came back; ~48 t aboard; no published price; the ship has not flown twice | full |

## Orbits

| Source | Value | Read |
|---|---|---|
| [Cooper and Nikas, arXiv 2611.19726](https://arxiv.org/pdf/2611.19726) | dawn-dusk orbits without shadow all year from about 1,400 km | full |
| [Debris preprint, Research Square 11500348](https://assets-eu.researchsquare.com/files/rs-11500348/v1_covered_cc5310f7-d232-4419-9317-e422c20d6b6f.pdf) | large glass arrays start a chain of fragments above 4.7-51 GW at 850 km and 1.5-16 GW at 1,000 km if both twilight planes are used; none if all share one plane. A fleet of 88,000 satellites: 11-26 break-ups in 15 years at 20 GW | full (the PDF); not reviewed |
| [RCR Wireless, June 2026](https://www.rcrwireless.com/20260617/analyst-angle/data-center-in-space-five-numbers-nandlall) | 600-850 km holds "single-digit gigawatts, perhaps ten" | full; one analyst |
| [Mach33, Dec 2025](https://research.33fg.com/analysis/where-should-space-data-centers-live-the-solar-radiation-and-capacity-benchmarking) | arrays fade <1% a year at dawn-dusk, ~3% in medium and high orbits with 0.7 mm of glass instead of 0.1; dawn-dusk band ~1% of the room in low orbit | full |
| [Secure World Foundation, July 2026](https://www.swfound.org/publications-and-reports/an-initial-conversation-orbital-data-centers-space-sustainability-implications) | dawn-dusk and dusk-dawn fleets meet head-on; a million craft could mean half a billion avoidance moves a year | full |

## Other loads

| Source | Value | Read |
|---|---|---|
| [NASA depot study, 2001](https://ntrs.nasa.gov/api/citations/20010039031/downloads/20010039031.pdf) | water split and cooled in low orbit: ~500 t of propellant a year, 706-708 kW while sunlit | full; *proposal* |
| [Commercial Lunar Propellant Architecture, 2018](https://isruinfo.com/public/docs/Commercial%20Lunar%20Propellant%20Architecture.pdf) | 2 MW electric and 0.8 MW of heat for 2,450 t of water a year, on the Moon | full; *proposal* |
| [DCD on chips made in space](https://www.datacenterdynamics.com/en/analysis/can-you-really-make-chips-in-space/) | no power or cost given; what comes back is "limited to kilograms" | page |

## Not opened, or not found

- SpaceX share filing (SEC refused our request) and the IEA pages (refused). Weight of a ground rack, ~1.47 t for ~120 kW: search summary of an HPE page that did not answer.
- Not found: a price paid for a computing satellite; its mass on a scale; loss of computers measured in orbit over a year; radiation dose in geostationary orbit behind 10 mm (our shield factor is assumed); a demand forecast beyond 2035 from a party without satellites to sell.
