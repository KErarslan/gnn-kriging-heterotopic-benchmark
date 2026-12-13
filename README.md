# Graph neural networks and kriging with external drift for spatial interpolation

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25157209.svg)](https://doi.org/10.5281/zenodo.25157209)

Code, fold definitions, fold-level predictions, figures and tables for the manuscript

> Erarslan, K. *Graph neural networks and kriging with external drift for spatial interpolation: point accuracy and interval quality under equal effort.* (submitted)

Graph neural networks (GNNs) and kriging with external drift (KED) are compared under **equal information** (the same auxiliary
variables, known at the prediction location) and **equal effort** (every data-dependent choice, on both sides, made on the same
inner folds, with decision rules written before each stage was run). Kriging is strengthened step by step (KED-sel → KED-cv with
nested and anisotropic covariances → KED-reml → local KED, each also with the networks' context features), and both families are
compared by point error and by 90% prediction intervals (native and conformal, interval score).

**Main results.** On the Jura and Meuse soil data, GNN and KED errors were comparable (MAE ratios 0.88–1.14) and KED gave better
interval scores. On Walker Lake, GNNs with neighbourhood context had a 22–26% lower MAE than every KED variant given the same
context; Gaussian and semi-synthetic fields did not reproduce this advantage.

## Release history

| Version | Content |
|---|---|
| **v2.0.0** (December 2026) | Stages 7–11: equal-effort kriging, anisotropy ablation, local KED, maps and diagnostics, Gaussian and semi-synthetic fields, GCN, network budget, prediction intervals. Notebook v28; Figures 1–7 and graphical abstract of the revised manuscript. |
| v1.0.0 (October 2026) | Stages 0–6, notebook v17 and the figures of the first version (kept in `notebooks/archive/`, `figures/archive_v1/`, `tables/archive_v1/`, `scripts/archive_v1/`). |

The interpretation of the first version (an "auxiliary–latent coupling" mechanism behind the Walker Lake result) was withdrawn after
Stages 7–11; see Appendix A of the manuscript.

## Data

| Data set | Role | n | Source |
|---|---|---|---|
| Jura | soil data, repeated 5 × 5 CV | 359 | Goovaerts (1997); R package `gstat`, files as served by `geostats-datasets` v1.0.0 |
| Meuse | soil data, repeated 5 × 5 CV | 155 | Rikken & Van Rijn (1993); R package `sp` (Pebesma & Bivand 2005) |
| Walker Lake | exhaustive reference; classic + 5 random samples | 470 / 78 000 | Isaaks & Srivastava (1989); R package `gstat`, via `geostats-datasets` v1.0.0 |

The exact files used are in `data/` (GPL ≥ 2, see `data/LICENSE-DATA.md`; checksums in `data/SHA256SUMS`). `geostats-datasets`
can no longer be installed from PyPI, so the notebook reads Jura and Walker Lake from `ROOT/data/` and stops if a checksum differs.
Fold definitions are in `folds/`.

**Setup on Colab:** copy the `data/` folder to `MyDrive/GNN_Jura_Benchmark/data/datasets_v1/` (or zip it as `datasets_v1.zip`
with top-level folder `datasets_v1/`); CELL 1 unpacks and verifies it.

## Repository layout

```
notebooks/   GNN_kriging_benchmark_v28.ipynb – full pipeline (CELL 1–102), with saved outputs
             archive/GNN_kriging_benchmark_v17.ipynb – pipeline of v1.0.0 (CELL 1–76)
results/     Stages 0–6: fold-level predictions (*.csv.gz), selection metadata, summaries and tests
             stage7-11/: summary tables of Stages 7–11 and reports/ (printed output of CELLs 84–102)
figures/     Fig1–Fig7 and Graphical_abstract (PDF + PNG), numbered as in the manuscript
             data/ – data behind Figs 3, 4, 6c and 7; additional/ – further maps and diagnostics
tables/      Tables 1–5, A1, C1, C2 of the manuscript (CSV)
folds/       outer/inner fold indices (repeated 5 × 5 CV, 4 inner folds)
docs/        stage_rules_7-11_EN.md – hypotheses and decision rules of Stages 7–11, written before each stage
             H9_preregistration_*.md – dated record of the Stage 5 rule (Turkish original + English translation)
scripts/     make_fig1.py, make_fig4.py, make_graphical_abstract.py – redraw these figures from the files above
data/        raw data copies (GPL ≥ 2) + SHA256SUMS
manifest.json  SHA-256 of every file + package versions
```

Fold-level predictions of Stages 7–11 (Walker Lake: 77 530 nodes per sample and method) are too large for this repository and are
archived with the Zenodo release (`raw_results_v2.zip`).

## Reproducing

* **Figures 1, 4 and the graphical abstract (seconds):** `python scripts/make_fig1.py`, `python scripts/make_fig4.py`,
  `python scripts/make_graphical_abstract.py` (numpy, pandas, matplotlib).
* **All figures and tables of Stages 7–11 from saved results (minutes):** run CELL 1–80, 86 and 92 (definitions), then CELL 102.
* **Full re-run:** run all cells on a Colab CPU runtime. Stages 0–6 take about two days; Stages 7–11 about one further day with
  two workers. Every run is checkpointed, so an interrupted session resumes where it stopped.

Environment: Python 3.13 (Google Colab); package versions in `requirements.txt` and `manifest.json`. Seeds are fixed (`SEED = 42`);
neural predictions are 5-seed ensembles. Small numerical differences across hardware are expected for the neural models.

## Naming note

A few keys are kept as stored on disk so that the checkpoints remain valid: the Walker Lake proxy conditions `yeniden`
(reconstructed), `döndürülmüş` (fully rotated), `ayrıntı-döndürülmüş` (detail rotated), `düzey-döndürülmüş` (level rotated), and
the method name `Ort` (average of GNN-sel and KED-sel; **Avg** in the manuscript). Figures and tables use the English labels.

## Transparency

* Stages were added sequentially. Before each stage its hypotheses and decision rule were written into the notebook; what had been
  seen before each rule, and every withdrawn interpretation, is listed in Appendix A of the manuscript and in `docs/`.
* Stages 7–11 were added after the first peer review (8–12 December 2026).
* The Stage 5 rule (H9) was specified in a dated internal record before any H9 error was inspected. The record was not deposited
  with an external registry.

## Citation

See `CITATION.cff`. Archived releases on Zenodo: v2.0.0 [10.5281/zenodo.25157209](https://doi.org/10.5281/zenodo.25157209);
v1.0.0 [10.5281/zenodo.23437648](https://doi.org/10.5281/zenodo.23437648).
All versions (concept DOI, always resolves to the latest): [10.5281/zenodo.23437647](https://doi.org/10.5281/zenodo.23437647).

## Licence

Code: MIT (see `LICENSE`). Results, figures and tables: CC BY 4.0. Data in `data/`: GPL ≥ 2, under the terms of their original
sources (see `data/LICENSE-DATA.md`).
