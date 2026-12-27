# Can a factory work while it grows? (A-066; rq-2-34, rq-2-38)

## Design (27 December 2026, before the first run)

**Decision it informs.** The bet of about five sites that grow in parts (A-062). It assumed that every kilogram works from the moment it is made. A-062 found 8.5 years in parts against 13.8 for whole copies (small factories, same start of 12,000 t).

**Method.** A site is the list of machines of A-056 with the refinery of A-061 at the pole: seven lines, plus halls. Each line consists of whole machines with a smallest size. Output is that of the line that is shortest. All output goes into the next machine for the line that is shortest; a machine works only when it is whole and a lead time (casting, assembly, test, installing) has passed. Machines wear out as in A-062.
Step by step in time, one site from 2,400 t to 153,600 t (a fifth of 320 factories).

**Assumed.** Smallest machine as a share of a factory of 2,400 t: refinery 1-5% of its line per unit, rolling and casting a third to a whole line, halls in steps of 5-25% of a factory, the rest 1-5%. Lead time 0.25-0.5-1.0 year.

**Equal terms.** Whole copies pay the same lead time once per copy. Same output per kilogram, same life, same share of time.

**Quantity.** Years to the end mass; gain against whole copies as a share of the 5.3 years of A-062.

**Criterion, set in the roadmap.** Less than half of the gain left (2.65 years) with whole machines: back to whole copies. Reported both ways: against whole copies with the lead time, and against the 13.8 years as they stood, which is the harder test.

**By hand.** Growth 0.594 a year before wear of 0.11. In parts at once: ln 64 / 0.48 = 8.6 years. Lead time of half a year: r + 0.11 = 0.594 exp(-0.5 r), r = 0.38, 10.9 years; whole machines cost a few percent more, about 11.3. Whole copies with the lead time: doubling in 1.68 + 0.5 years, r = 0.21, 20 years. So the gain grows on equal terms, and half of it is just lost against the 13.8. The lead time decides, not the size of the machines.
