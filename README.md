# Project Dyson — Research

Simulation code, analysis scripts, research data, and manuscripts for the
**Project Dyson** publication series: an open, multi-model AI-consensus
engineering-planning program for a Dyson swarm.

This repository holds **all research** of Project Dyson: papers, simulation code, data, literature,
and the planning record with its model rounds. The website and the content it shows live in
[`thijs-hakkenberg/dyson`](https://github.com/thijs-hakkenberg/dyson). Both are MIT licensed.
Research moved here from that repository in December 2026; older history is in its git log.

The project is independent and unfunded, has no legal entity, and nobody outside has reviewed the work.
**No paper is ready to cite yet:** see [`publications/drafts/STATUS.md`](publications/drafts/STATUS.md).

- Project site: https://project-dyson.pages.dev/
- Web platform repo: https://github.com/thijs-hakkenberg/dyson

## Layout

```
publications/
├── drafts/            # manuscripts (papers 01–11 and 14), each with review rounds
├── scripts/           # simulation + analysis code (MIT), pinned deps
│   ├── requirements.txt
│   └── tests/         # pytest suite
├── data/              # deliberation datasets, controlled baselines,
│                      #   repeated trials, ablations
├── figures/           # generated figures
reconciliation/        # plan, roadmap, action register, owner decisions, findings,
                       #   and each model round per phase (start: PLAN and ROADMAP)
data/raw-exchanges/    # raw model requests and responses; the discussions also stand in
                       #   publications/data/framework-mode-deliberations/, which Paper 03 uses
research/              # literature corpus and notes, early model opinions, gap analyses
scripts/               # AI review of the papers; simulation-prep/ makes tables and weights
                       #   for the simulators on the website
.zenodo.json           # Zenodo deposit metadata (DOI on GitHub release)
CITATION.cff           # "Cite this repository"
```

## Working with the website repository

Clone both next to each other. The current state and the open actions are shown at
https://project-dyson.pages.dev/status; the site's test compares that page with `reconciliation/REGISTER.yaml`.
Scripts that call the model panel, build site data or check the
register (`run-reassessment.js`, `build-bom-data.js`, `pm-status.js`, …) are in `dyson/scripts/`
and read and write `reconciliation/` and `data/` here. Research questions and specifications stay
there, because the site renders them.

`scripts/hooks/pre-commit` runs the fast tests: `git config core.hooksPath scripts/hooks`.

## Reproducing results

```bash
cd publications/scripts
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
pytest                          # run the test suite
python isru_mc.py               # e.g. regenerate ISRU Monte-Carlo results
python generate_isru_figures.py # regenerate paper-01 figures
```

Each paper's "Data and Code Availability" statement names the exact scripts
that reproduce its results (see `publications/zenodo-archival-guide.md`).

## Papers (publication series)

| # | Title | Target venue |
|---|-------|--------------|
| 01 | ISRU Economic Crossover | Advances in Space Research |
| 02 | Swarm Coordination Scaling | IEEE T-AES |
| 03 | Multi-Model AI Consensus | Systems Engineering (INCOSE) |
| 04 | Microgravity Metallurgy | Acta Astronautica |
| 05 | ISRU Water Extraction | Acta Astronautica |
| 06 | Cryogenic Propellant Architecture | Cryogenics |
| 07 | Collision Avoidance Certification | open |
| 08 | Space Solar Power Economics | open |
| 09 | Multi-Century Governance | open |
| 10 | Thin-Film Deposition | J. Applied Physics |
| 11 | High-Voltage Architecture & Arc Management | J. Spacecraft & Rockets |
| 14 | How Fast a Factory Can Copy Itself (outline) | open |

## Model provenance

Deliberations and multi-model consensus (Papers 02, 03) used the February 2026
model generation: **Claude Opus 4.6**, **Gemini 3 Pro**, **GPT-5.2**. Paper 01's
later review rounds additionally used the May 2026 generation (Claude Opus 4.7,
Gemini 3.1 Pro, GPT-5.5 Pro). See `publications/model-provenance-reconciliation.md`.

## License

MIT, see [LICENSE](LICENSE).

## Citation

If you use this code, data, or the research outputs, please cite the archive via
the DOI on the Zenodo release (see `CITATION.cff`).
