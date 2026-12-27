# How heavy is a refinery per tonne of metal? (A-058; rq-2-34, rq-1-44)

> **Corrected 27 December 2026 by A-061 (`../factory-site/`).** The full text of the source was found. It denies a gain from size, and night, distance and hauling were missing here. Factory output is 0.64 kg per kg a year at a lunar pole, 0.71 on the mare, 0.97 on solid metal, 1.06 on a stony asteroid with much metal and 0.57 with little.

**Answer.** The refinery does not stop the factory bet, but **the kind of rock decides how fast a factory copies itself.** Per tonne of metal a year it weighs about 0.5 t on highland rock, 0.2 t on mare rock and 0.1 t with a metal asteroid.
The factory then makes 0.74, 1.13 or 1.34 kg of machinery per kg a year.

Screening study, one author, no outside reader. One published study carries all the lunar figures, and we could read only its abstract.

| Ore | Plant, t per t of metal a year | Factory, kg per kg a year | Below the stop rule of 0.5 |
|---|---|---|---|
| Highland rock, iron only | 0.31 / 0.49 / 0.78 | 0.53 / 0.74 / 1.02 | 6% |
| the same, no gain from a larger plant | 0.55 / 0.78 / 1.03 | 0.43 / 0.56 / 0.75 | **29%** |
| Highland rock, iron and aluminium | 0.31 / 0.47 / 0.72 | 0.55 / 0.76 / 1.03 | 5% |
| Mare rock, iron only | 0.13 / 0.21 / 0.32 | 0.85 / 1.13 / 1.48 | 0% |
| Mare rock, iron and aluminium | 0.28 / 0.42 / 0.65 | 0.59 / 0.81 / 1.09 | 2% |
| Metal asteroid | 0.08 / 0.12 / 0.19 | 1.0 / 1.3 / 1.8 | 0% |

**A trap in the published figure.** The study says 6.8 t of plant makes 25 t of "ferrosilicon" a year: 0.27 t per t. From the oxygen that comes off, that alloy is about **79% silicon and 21% iron**. Per tonne of iron the plant weighs 1.3 t.
Whoever takes 0.27 as the weight of a metal works is off by a factor of four or five.

**The design mines asteroids** (`bom-2-3`), while our factory studies (A-015, A-056) counted lunar rock. The last row of the table is therefore the one that fits the design, and it is also the one with the least source behind it.

**What follows**
- **The rock matters more than the process.** Iron is about 5% of highland rock and 13% of mare rock. The lunar poles, where the ice and the steady light are, are highland.
- **With good ore the refinery stops being the limit.** Even a refinery that weighs nothing gives 1.8 kg per kg (1.35-2.5). Then casting, rolling and motors decide, and those lines are assumed.
- **We do not raise the bet.** 1.1 kg per kg would be faster than all of Earth's industry could copy itself (rq-2-38). That says the list is probably still missing something, not that space is easy.

**Against the rule set beforehand:** over 1 t per t for both would stop the bet. Highland iron is over it in 1% of draws (13% without a gain from size), the asteroid never. The bet stays.

**Not worked out:** taking out iron alone and leaving silicon behind is assumed to work in the same plant; carrying ore or metal from mare or asteroid to the factory; copper, aluminium and glass, which a metal asteroid does not have.

## Design (written before the first run)

**Question.** Tonnes of plant per tonne a year of metal a machine can be made of, from lunar highland rock, from lunar mare rock, and from a metal asteroid.

**Method.** Guerrero-Gonzalez and Zabel (Acta Astronautica 203, 2023, abstract) size a plant with digging, power and radiators: 6,776 kg makes 25 t of ferrosilicon and 23.9 t of oxygen a year from highland rock.
Its mass is split between a part that follows the rock and a part that follows the oxygen (30-70%, assumed), and applied to other targets: iron alone, iron with aluminium, everything. Rock of 4-6% iron (highland) and 11-15% (mare), general knowledge.
Size: from 25 t a year to about 2,000 t a year with mass going as output to the power 0.8-1.0 (assumed; Schreiner's two points give 0.6).
Asteroid: melting energy, furnaces with a maker's weight, cutting up the body assumed.
Then the list of A-056 is run again with each case. Digging and the refinery's own power leave the list, because they are in the new figure.

**Criterion, set in the roadmap.** Over 1 t per t for both Moon and asteroid: the factory bet stops. Added here: a case in which the list gives less than 0.5 kg per kg is over the stop rule of the plan.

**By hand.** The ratio of oxygen to alloy says the alloy is about 22% iron: 19.5 t silicon and 5.5 t iron. Per tonne of iron that plant weighs 1.2 t, not 0.27. Mare iron alone: about 8.5 t of rock and 0.3 t of oxygen per tonne: 0.33. Asteroid: under 0.1.

The hand figures for the case without a gain from size: 1.2 for highland (run 0.78, because the plant is not made to free the silicon), 0.33 for mare (run 0.32), under 0.1 for the asteroid (run 0.12).

Asteroid: more than half of the 0.12 is cutting up the body, which has no source. At five times the weight the factory gives 0.66 (0.46-0.91).

## Sources

Guerrero-Gonzalez and Zabel 2023, [abstract opened](https://ui.adsabs.harvard.edu/abs/2023AcAau.203..187G/abstract), text not. ROXY pilot plant ([Aerospace 13, 86](https://doi.org/10.3390/aerospace13010086), opened): 1,172 kg for 1,155 kg of metal and as much oxygen a year, 1 t per t at a very small size. Vacuum furnace of 15.2 t for 500 kg: a catalogue page.

## Files

`publications/scripts/refinery_model.py`, `run_seventh_batch.py`, `tests/test_seventh_batch.py`; `results.json`.
