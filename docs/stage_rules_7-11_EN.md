# Stages 7–11: hypotheses and decision rules

Verbatim copy of the markdown cells written into the notebook before each stage was run (8–12 December 2026). The same text is in `notebooks/GNN_kriging_benchmark_v28.ipynb`.

# Stage 7 — Equal-effort kriging and the anisotropy ablation (v18; added 2026-12-08, after the journal decision)

**Why this stage exists.** The reviewers of the first submission argued that the comparison favoured the networks. Their three points:
1. The kriging side had a single isotropic structure fitted automatically.
2. GNN-K receives the separation vector (dx, dy) as an edge feature, so it can learn anisotropy that the kriging model was denied.
3. KED with the context drift was never run, although the networks received the context features.

This stage answers all three on the same samples, folds and test sets as before. Every result before this stage stays as it was. The new results go to `ROOT/results_v18`.

**New methods.**

| Method | What it is |
|---|---|
| KED-cv | Drift (as in KED-sel) × covariance structure (nugget + sph \| exp \| sph+sph) × geometric anisotropy (θ in 22.5° steps, r ∈ {1, 1.5, 2.5, 4}). Chosen **jointly on the inner folds** by the same criterion the networks use: weighted MAE on Walker Lake, MAE on Jura/Meuse. |
| KED-reml | Drift as chosen by KED-sel. Covariance and anisotropy (θ, r continuous) by REML; structure and isotropy vs anisotropy by AIC. |
| KED-ctx-sel | Drift = spline of U + the **same grid context features GNN-K-ctx receives** (3 smoothed means, or all 9). v17 isotropic variogram. Walker Lake only. |
| KED-ctx-cv | KED-ctx-sel plus structure × anisotropy in the joint inner-fold selection. Walker Lake only. |
| GNN-K-iso, GNN-K-ctx-iso | GNN-K / GNN-K-ctx with the separation vector removed from the edge features; the distance d_ij is kept. |
| GNN-K-ctx on the proxy fields | Already run on the real field (Cell 45); here also on the reconstructed and rotated fields. |

**What had been seen before the rules below were written.**
- All v1–v17 results.
- While the code was being tested, the four new KED methods were run on the classic sample and on random sample 1. MAE, in the order KED-cv / KED-reml / KED-ctx-sel / KED-ctx-cv:
  - classic sample: 53.1 / 55.0 / 48.8 / 47.5;
  - sample 1: 55.9 / 53.8 / 44.8 / 44.2.
- A 50-epoch, single-configuration GNN-K-iso pipeline test on the classic sample (MAE 66.1). It is not a valid result and is not used.
- No valid network run of this stage had been seen.

All Stage 7 comparisons are **exploratory**, but the thresholds below were fixed before the network runs.

**Decision rules (Walker Lake: the classic sample + 5 random samples = 6; proxy fields: 5 samples per condition).** Ratios are MAE ratios; < 1 means the first method has the lower MAE.
- **R7a — does the network's advantage come from learned anisotropy?** Report GNN-K-iso/GNN-K (geometric mean). The advantage *does not* depend on the separation vector if GNN-K-iso/KED-cv < 0.90 in ≥ 5/6 samples. It *depends* on it if GNN-K-iso/KED-cv has a geometric mean ≥ 0.95.
- **R7b — does the advantage survive equal-effort kriging?** It **persists** if GNN-K/KED-cv < 0.90 **and** GNN-K/KED-reml < 0.90 in ≥ 5/6 samples. It **disappears** if either geometric mean is ≥ 0.95. Otherwise it is **reduced**.
- **R7c — does it survive equal information?** The same thresholds, applied to GNN-K-ctx/KED-ctx-cv.
- **R7d — does the coupling pattern survive the stronger kriging?** On the proxy fields, it persists if GNN-K/KED-cv < 0.90 on the reconstructed field in ≥ 4/5 samples **and** ≥ 0.95 on the fully rotated field in ≥ 4/5. The same is reported with context (GNN-K-ctx/KED-ctx-cv).
- **R7e — Jura and Meuse.** One Holm family per data set: KED-cv and KED-reml vs KED-sel, and GNN-K, NN-GLS, GNN-sel and Avg (`Ort`) vs KED-cv/KED-reml. Exploratory; no confirmatory claim.

**What the outcomes mean for the paper.**
- R7b "disappears" → the Walker Lake GNN advantage is withdrawn.
- R7b "persists" with R7a "does not depend" → neither tuning asymmetry nor learned anisotropy explains it.
- R7c decides the same question for equal information.

**How to run.**
1. Run Cells 1–73. They read from the checkpoints; nothing is retrained if `ROOT/results*` are present.
2. Skip 74–76.
3. Run 77 → 84.

Cells 81–83 run in parallel with `os.cpu_count()` workers and are checkpointed, so they can be interrupted and resumed. Serial time is about 40 min (Cell 81), 5.5 h (Cell 82) and 1.5 h (Cell 83); divide by the number of workers.


---

# Stage 8 — Local KED, maps and diagnostics (v20; added 2026-12-09, after Stage 7)

**Why this stage exists.** Stage 7 left a Walker Lake advantage of about 20 % for the learned-kriging network. That advantage held against equal-effort kriging, equal information and the removal of directional edge features. The relation in Walker Lake is V ≈ x̄(s)·ln(U+1)/10, and its level x̄ changes from place to place. Every KED so far estimated **one global** set of drift coefficients. A reviewer would ask whether kriging with **locally varying** drift coefficients closes the gap, since that is also what the network's local weighting can do. The reviewers also asked for maps, histograms, variograms and summary tables. This stage adds them, and none of them involves new training of a network.

**New method.**
- **KED-local:** moving-neighbourhood KED. The drift [1, u] or [1, u, u²], with u = standardised log1p U, is re-estimated inside each window of k nearest samples. The candidates are drift order × V scale (raw | log1p) × k (16, 32, 64, 128) × covariance (the v17 isotropic fit, or the structure and anisotropy that KED-cv chose in that setting). They are chosen jointly on the inner folds by declustering-weighted MAE.
- **KED-local-ctx:** the same, with the 3 context means in the drift. This is the information GNN-K-ctx receives.

**What had been seen before the rules below were written.**
- All Stage 7 results.
- While the code was being tested, the two local methods were run on the classic sample and on random sample 1. MAE, in the order KED-local / KED-local-ctx:
  - classic sample: 54.0 / 50.1;
  - sample 1: 47.4 / 45.4.
- An earlier version with a linear-only local drift was also run on those two samples: 67.1 / 56.7 and 51.0 / 48.5. The quadratic option was added after that.
- No other setting had been seen.

**Decision rules (exploratory; the 6 Walker Lake samples; thresholds as in Stage 7).**
- **R8a — does a spatially varying drift explain the network's advantage, on the same inputs (U only)?** It **persists** if GNN-K/KED-local < 0.90 in ≥ 5/6 samples. It **disappears** if the geometric mean is ≥ 0.95. Otherwise it is **reduced**.
- **R8b — the strictest comparison.** The network gets the context but no directional edge features; local KED gets the same context. The same thresholds apply to GNN-K-ctx-iso/KED-local-ctx.
- **R8c — proxy fields.** GNN-K/KED-local and GNN-K-ctx/KED-local-ctx are reported per condition. Descriptive only; no threshold.

**What the outcomes mean.**
- R8a/R8b "disappears" → the Walker Lake advantage is the advantage of a locally adaptive drift, which kriging also reaches once allowed to. That would be the mechanism.
- "Persists" → kriging with a local drift does not reach the network either, and the mechanism stays open.

**Outputs of this stage.**
- Figures S-WL1–S-WL3: maps, error maps, distributions, variograms and conditional bias for the classic sample.
- Figure S-Meuse: zinc maps on the 40 m grid, from models fitted to all 155 points.
- Diagnostics tables: Walker Lake over the 6 samples; Jura and Meuse from the repeated-CV predictions.
- Table of data summary statistics.
- Table of fitted covariance models (WLS and REML).

All figures go to `ROOT/figures/paper_v3`. All tables go to `ROOT/results_v18`.

**How to run.**
1. Run Cells 1–80. They read from the checkpoints.
2. Run 86 → 90. Cell 84 is optional.

Expected run times:

| Cell | Expected time |
|---|---|
| 87 | about 1–3 min per setting, so about 20–40 min with 2 workers |
| 89 | a few minutes (fits GNN-K and NN-GLS once on all Meuse data) |
| 90 | about 5 min (REML on the full data sets) |


---

# Stage 9 — A synthetic test of the mechanism, and a GCN baseline (v22; added 2026-12-11, after Stage 8)

**Why this stage exists.**
- Stages 7–8 left this reading. On Walker Lake, without context features, most of the network's advantage is a *locally varying drift*: local KED closes most of it (GNN-K/KED-local 0.918). With context features, a large advantage remains that no KED reaches, global or local (GNN-K-ctx-iso/KED-local-ctx 0.768).
- The candidate mechanism: the **level of the target–auxiliary relation is coupled to the auxiliary's neighbourhood (context)**. Neural models can represent that product; KED adds the context only linearly.
- This stage tests the mechanism on fields where it is switched on and off by design.
- It also adds the GCN that reviewer 1 asked for.

**Generator.** The 64 × 64 torus of the earlier synthetic stages, with 250 samples. The relation is built after Walker Lake: V = L(s)·log(1 + U) + noise.

| Condition | Level L(s) | What it represents |
|---|---|---|
| `add` | — (V = log(1 + U) + independent field) | stationary, additive: global KED is the right model |
| `mult_w0` | varies, independent of U | non-stationary drift coefficient (what local KED handles) |
| `mult_w05` | half from U's context | partial coupling |
| `mult_w1` | entirely from U's context (smoothed log(1 + U)) | full coupling (the Walker Lake hypothesis) |

- **Design:** every condition × isotropic / anisotropic (A = 3; the direction is not given to any method) × 4 replicates = 32 fields. Conditions share U and the noise within a replicate, so the comparisons are paired.
- **Methods:** KED-cv, KED-ctx-cv, KED-local, KED-local-ctx, GNN-K, GNN-K-ctx, GNN-K-ctx-iso and GCN-ctx, with the nested protocol and the smaller network grid of Stages 4–5.
- **"KED-best":** per field, the KED variant with the lowest **inner-fold** error. No test information is used in choosing it.

**What had been seen before the rules below were written.**
- No result of this generator.
- The generator's unit tests had been run: corr(log L, context) = −0.16, 0.65 and 1.00 for w = 0, 0.5 and 1.
- A pipeline smoke test was run on two fields (`add` and `mult_w0`, A = 1, replicate 1). Their KED results were seen: KED-local/KED-cv was 1.00 and 1.01. The network numbers came from a single 25-epoch configuration; they are not valid and are not used.

**Decision rules (exploratory; GNN-K-ctx/KED-best; 8 fields per condition, A pooled).**
- **S9a** (`add`): geometric mean ≥ 0.95. No advantage where KED is the right model.
- **S9b** (`mult_w0`): geometric mean ≥ 0.90. A non-stationary level alone gives no large advantage.
- **S9c** (`mult_w1`): < 0.90 in ≥ 6/8 fields. Coupling gives the advantage.
- **S9d:** the geometric mean decreases w0 > w05 > w1. The advantage grows with coupling.

**Verdict.**
- The mechanism is **supported** if S9a, S9c and S9d hold.
- It is **not supported** if S9c fails.
- Otherwise it is **partly supported**.

S9b is reported but does not decide the verdict, because local KED can absorb part of a non-stationary level.

**GCN (`GNN-GCN`).** Graph convolution on the same k-NN graph: one shared weight matrix over a node and its neighbours, with no neighbour targets and no edge geometry. It runs on:
- Walker Lake (6 samples, with and without context);
- Jura and Meuse (25 repeated-CV folds × 4 targets, the GNN-K protocol);
- the synthetic fields (with context).

It is reported against GNN-SAGE, GNN-K, KED-sel and KED-cv in one exploratory Holm family per data set.

**How to run.**
1. Run Cells 1–80 and 86 (definitions and checkpoints; Cells 87–90 are not needed).
2. Run 92 → 95.

Expected run times, on 2 workers:

| Cell | Work | Expected time |
|---|---|---|
| 93 | 32 synthetic fields | about 1.5 h |
| 94 | GCN on Walker Lake, Jura and Meuse | about 3 h |

Both cells are checkpointed. Figures go to `figures/paper_v3`, tables to `results_v18`.


---

# Stage 10 — Sensitivity of Stage 9 to the network tuning budget (v23; added 2026-12-11, after Stage 9)

**Why this stage exists.**
- In Stage 9 the networks ran with the reduced budget of the earlier synthetic stages: 2 configurations, ≤ 400 epochs. On Walker Lake they had 8 configurations and ≤ 600 epochs.
- The kriging side had its full candidate set in both.
- A reviewer would ask whether the negative Stage 9 result (rule S9c failed; no network below KED-best in any of 32 fields) came from that asymmetry.

This stage reruns GNN-K-ctx with the **Walker Lake budget**: the same 8-configuration grid (dropout 0.1/0.3 × raw/log1p × k 8/16), epochs 25–600, 5-seed ensemble. Nothing else changes:
- the 16 fields of conditions `add` and `mult_w1` (A = 1 and 3, 4 replicates; the same fields, samples and folds as Stage 9);
- the comparator, KED-best, the inner-fold choice among the four KED variants of Stage 9.

**What had been seen before this rule was written.** All Stage 9 results:
- GNN-K-ctx/KED-best had a geometric mean of 1.244 (`add`) and 1.136 (`mult_w1`);
- 0/8 fields were below 0.90 in either condition.

The code was tested on one field (`add`, A = 1, replicate 1) with the full budget. Only the status lines of that test were read; its MAE values were not looked at.

**Decision rule S10 (sensitivity, `mult_w1`, 8 fields).** The ratio is GNN-K-ctx-full/KED-best.
- **The tuning budget explains the Stage 9 result** if the ratio is < 0.90 in ≥ 6/8 fields, i.e. S9c then holds.
- **Partly** if S9c still fails but the geometric mean of GNN-K-ctx-full/GNN-K-ctx (full vs reduced budget) is ≤ 0.95.
- **Does not explain it** otherwise.

The `add` condition is reported alongside as a check. Whatever the outcome, Stage 9 and Stage 10 are both reported.

**How to run.**
1. Run Cells 1–80, 86 and 92 (definitions).
2. Run Cell 97.

It takes about 30–60 min with 2 workers and is checkpointed.


---

# Stage 11 — Uncertainty, a semi-synthetic test, the paper's figures and tables (v25; added 2026-12-12)

**Stage 11a: predictive uncertainty.** Environmental-modelling readers judge spatial predictors by their intervals as well as their errors. Every comparison so far used point errors only. Cell 99 computes 90 % intervals for Jura, Meuse and Walker Lake. No model is retrained, except the Walker Lake networks, whose 5 seeds have to be kept this time.

| Interval | Kriging | Networks |
|---|---|---|
| **native** | KED variance on the working scale | 5-seed ensemble SD |
| **conformal** | the same model-free rule for every method | the same model-free rule for every method |
| **conformal-norm** | scaled by the kriging SD | scaled by the ensemble SD, where it exists |

Calibration:
- **Jura and Meuse:** the other folds of the same CV repeat.
- **Walker Lake:** out-of-fold predictions on the sample.

These comparisons are descriptive; no rule is attached.

**Stage 11b: semi-synthetic fields (rule S11).** The Gaussian generators of Stages 4, 9 and 10 never gave the networks an advantage. The reconstructed proxy field of Stage 7, however, which uses the real U, did. So this stage keeps the **real Walker Lake U** (its zeros, skewness and edges) and generates V with the relations of Stage 9: `add`, `mult_w0` and `mult_w1`, with 4 replicates each and 470 random samples. The methods are the four KED variants, with KED-best chosen on the inner folds, and GNN-K-ctx with the full budget.

**What had been seen before rule S11 was written:**
- all results of Stages 7–10;
- no result of this generator.

**Rule S11** (ratio GNN-K-ctx/KED-best, 4 fields per condition):

| Verdict | Condition |
|---|---|
| **Coupling with the real auxiliary reproduces the advantage** | < 0.90 in ≥ 3/4 fields of `mult_w1`, and not in `mult_w0`, and geometric mean ≥ 0.95 for `add` |
| **The real auxiliary alone gives it** | `mult_w0` or `add` already shows it (≥ 3/4 fields below 0.90, or geometric mean < 0.95 for `add`) |
| **Not reproduced** | otherwise |

**Stage 11c: the paper's figures and tables (Cell 102).** The figures are journal-neutral: 174 mm wide, text 7–8 pt, PDF and 600 dpi PNG.

| Item | Content |
|---|---|
| Fig. 3 | soil data: MAE ratios to KED-cv with 95 % spatial block-bootstrap intervals |
| Fig. 4 | Walker Lake: method MAEs, and the "equal-effort ladder" |
| Fig. 5 | Walker Lake estimate maps |
| Fig. 6 | what reproduces the advantage: proxy fields, Gaussian synthetic and semi-synthetic fields, all against KED-best |
| Fig. 7 | diagnostics and intervals |
| Tables | main MAE table; interval table (CSV and LaTeX) |

**How to run.**
1. Run Cells 1–80, 86 and 92 (definitions).
2. Run 99 → 102.

Cell 101 takes about 2–3 h with 2 workers and is checkpointed: an interrupted run continues where it stopped.

| Part of Cell 101 | Approximate time |
|---|---|
| interval computations | ≈ 20 min |
| semi-synthetic fields, kriging | ≈ 3 min per field |
| semi-synthetic fields, network | ≈ 10 min per field |

Cell 102 needs only saved results (≈ 5 min, for the bootstrap).

