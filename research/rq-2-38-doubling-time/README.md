# rq-2-38: doubling time of self-expanding industry

First evidence pass, 26 December 2026. A rapid review by one AI reviewer, not a completed PRISMA review.
Start with `report/doubling-time-report.pdf`.

| File | Contents |
|---|---|
| `report/doubling-time-report.pdf`, `.md` | The report: answer, results, limits. Same text in both. |
| `data/doubling-time-dataset.csv` | 33 rows, one per system and period, with evidence class, source link and how far each source was read |
| `data/model-input-table.csv` | P, Pe, C, d and T per evidence class. Blank means no value was found. |
| `method/protocol.md` | Rules fixed before extraction. It names OpenAlex, which could not be used. |
| `method/search-log.csv` | 28 searches with dates and counts |
| `method/calculations.ipynb` | Code and output behind the numbers. A record: it will not run as is outside the original session. |
| `method/rq-2-38-brief.md` | The research question as handed over |

## Not included

- Gutowski et al. 2010, https://doi.org/10.1109/issst.2010.5507729 : licensed IEEE copy, left out because it may not be shared.
- Louwen et al. 2016, https://doi.org/10.1038/ncomms13728 : open access.

Archive note: a private link to a live copy, and notebook output with long extracts from papers, were left out here. Our check of this review is in `CHECK.md`.
