# Stage 12 — Back-transform check, locally adaptive intervals and a noise dose on the real Walker Lake field (v29; added 2026-12-13)

Stage 12 answers three questions that a reading of the full manuscript (v6) raised. Rule S12 below was written before any run of this stage.

**Stage 12a: back-transform check (post hoc).** On the log scale the three families use different back-transforms:

| Family | Back-transform |
|---|---|
| KED | plain exponentiation (a median-type estimate) |
| networks (GNN-K) | Duan's smearing on the outer predictions only; the inner-fold selection used plain exponentiation |
| OK | lognormal correction |

Cell 104 refits GNN-K in every outer fold whose selected scale was log, with the selected configuration and epochs and the same five seeds. It returns the predictions with and without the smearing factor and checks that the smeared ones reproduce the saved predictions. The same is done for GNN-K and GNN-K-ctx on Walker Lake (Cell 105). Labelled post hoc (PH).

**Stage 12b: locally adaptive conformal intervals (post hoc).** The Stage 11 comparison gave the networks only their ensemble spread as a local scale. This spread holds seed variation only. Kriging, in contrast, had its own variance. Here both families receive the same locally adaptive scale:
- the mean absolute calibration residual of the K = 12 nearest calibration points (K fixed before the run; 6 and 24 as sensitivity);
- for a calibration point, the K nearest *other* calibration points are used.

The score is |residual| / scale, and the interval is the prediction ± q · scale, with the same calibration sets as Stage 11:
- Jura and Meuse: the other folds of the same repeat;
- Walker Lake: out-of-fold predictions on the inner folds, with declustering weights for the classic sample.

Labelled post hoc (PH).

**Stage 12c: noise dose on the real Walker Lake field (rule S12).**

*Hypothesis.* The context networks' advantage on Walker Lake arises because V carries no measurement noise. Eq. (1) makes V a deterministic function of U and a smooth surface, and the synthetic noise dose of Stage 4e closed the gap.

*Design.*
- **Noise:** Gaussian noise is added to V at the 470 sample points only. The noise variance is a share p ∈ {0.1, 0.2, 0.4} of the total variance of the noisy sample: σ² = p/(1 − p) · Var(V at the sample).
- **Clipping:** negative values are set to 0, and the clipped share is reported.
- **Test set and samples:** the test set keeps the true, noise-free V on the 77 530 other nodes. The six samples are those of Stages 7–11: classic, with its declustering weights unchanged, plus five random samples.
- **Methods:** the four KED variants (KED-best is chosen on the inner folds) and GNN-K-ctx with the full Walker Lake budget.
- **Baseline:** p = 0 is the existing Stage 7–8 result. GNN-K-ctx is run with the Stage 7 code where it is not yet stored.

*What had been seen before rule S12 was written:*
- all results of Stages 0–11, including the synthetic noise dose of Stage 4e (KED-sel had a lower MAE than GNN-K in 40 of 40 runs at every noise level);
- no result of noise added to the real Walker Lake V.

**Rule S12.** r(p) is the geometric mean over the six samples of GNN-K-ctx / KED-best at noise share p.

| Verdict | Condition |
|---|---|
| **Noise explains the advantage** | r(0) < r(0.1) < r(0.2) < r(0.4) **and** r(0.4) ≥ 0.95 |
| **Noise reduces the advantage** | not the above, but either the order holds or r(0.4) − r(0) ≥ 0.10 |
| **Noise does not explain the advantage** | otherwise |

The per-sample ratios and the count of samples below 0.90 are reported at each level.

**How to run.**
1. Run Cells 1–80, 86, 92 and 99–100 (definitions).
2. Run 104 → 107.

| Cell | Content | Approximate time (2 workers) |
|---|---|---|
| 104 | Jura and Meuse: refits of the log-scale GNN-K folds; locally adaptive intervals | ≈ 15–30 min |
| 105 | Walker Lake: out-of-fold and test predictions of six methods, stored as arrays; locally adaptive intervals; back-transform check | ≈ 1 h |
| 106 | noise dose: 18 noisy settings, plus GNN-K-ctx at p = 0 where missing | ≈ 2–3 h |
| 107 | report: back-transform, intervals, rule S12; Fig. S12 | ≈ 1 min |

Every run is checkpointed; an interrupted run continues where it stopped.
