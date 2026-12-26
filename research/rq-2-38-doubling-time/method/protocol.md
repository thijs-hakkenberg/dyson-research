# Protocol, fixed 2026-12-26 before data extraction

Scope: rapid first pass; sub-questions 1 and 2 first, then 3 to 6. One reviewer (AI). Not a full PRISMA review.
Databases: OpenAlex and arXiv and Crossref (open), web search. Scopus, Web of Science, Compendex and ecoinvent are not accessible.
Include / exclude: as in rq-2-38. Evidence classes M, D, S, A as defined there, never pooled except M with D.
Derived growth: T = ln2 * years / ln(end/start). A run qualifies for "sustained" if end/start >= 8 (three doublings).
Derived productivity: P = yearly output mass / installed equipment mass; Pe only where the product is production equipment.
Economic proxies (output per unit of capital in money) are kept apart from mass values and never entered as P.
Pooling: random effects on ln(P) or ln(T) per industry group, with prediction interval, only if >= 3 independent systems; otherwise ranges.
Sensitivity: buildings in/out, hours, before/after 1970, leave one out, where data allow.
Blank stays blank: no value is filled by guess. T from capacity growth includes outside money, parts and labour, and is
therefore NOT the self-funded T of the formula.
