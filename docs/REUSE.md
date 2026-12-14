# Applying the equal-effort protocol to other data

The pipeline is one checkpointed notebook (`notebooks/GNN_kriging_benchmark_v30.ipynb`).
It was written for Jura and then reused, unchanged, for Meuse through a context manager
that swaps the data set. The same route works for any point data set with a target and
auxiliaries known at the prediction locations.

## 1. Prepare the data

One table (pandas `DataFrame`), one row per sample:

| column | content |
|---|---|
| `id` | integer 0, …, n − 1 |
| `X`, `Y` | coordinates (km, as for Jura and Meuse) |
| target columns | strictly positive if the log scale is to be offered |
| auxiliary columns | numeric; categorical classes as indicator columns |

## 2. Run the shared infrastructure

Run Cells 1–9 (setup, metrics, result store, variogram and kriging solvers), Cells 14–15
(neural networks and the nested selection of Algorithm 1) and Cell 77 (covariance engine:
nested structures, anisotropy, REML). Cell 67 defines `make_folds_repcv` and the context
manager `use_dataset`.

## 3. Swap in your data set

Follow Cell 67 (Meuse) as the template:

```python
MY_COV  = ["aux1", "aux2"]                       # auxiliary columns
MY_RES  = os.path.join(ROOT, "results_mydata")   # result store for this data set
MY_FOLD = make_folds_repcv(len(mydf))            # 5 repeats x 5 folds, 4 inner folds
json.dump(MY_FOLD, open(os.path.join(ROOT, "folds", "mydata_folds.json"), "w"))

def my_drift(tr_S, te_S, kind, n_knots=4):      # "lin" or "spline" drift basis
    ...                                          # see _ked_drift_meuse in Cell 67

with use_dataset(mydf, MY_FOLD, MY_RES, MY_COV, my_drift):
    ...                                          # steps 4-6
```

`use_dataset` redirects `jura`, `FOLDS`, `RES_DIR`, `secondaries` and `_ked_drift` to your
data and restores them on exit. Set `T_ALL` to your list of targets.

## 4. Kriging side (equal effort)

Inside the `with` block: KED-sel (Cell 62, `jura_ked_sel`), then `run_jm("MyData")`
(Cell 80), which runs KED-cv (drift × scale × structure × 25 anisotropy pairs, selected on
the inner folds) and KED-reml for every target and outer fold, in parallel and checkpointed.

## 5. Network side

`run_nn("GNN-K", target, "repcv")` (Cell 15) for each target; the grid is `HP_GRID`
(Cell 14) and the epoch grid is selected on the same inner folds. Further candidates and
GNN-sel: Cells 70–72.

## 6. Comparison and intervals

Paired tests with Holm adjustment: `paired_family` (Cell 69); block-bootstrap intervals of
the MAE ratio: `block_ratio_ci` (Cell 74). Native and conformal 90 % intervals and the
interval score: `uq_jm` (Cell 99), with `interval_scores` and `conf_q`.

All results are written per method, target and outer fold to the result store, so an
interrupted run resumes where it stopped. The fold files are written once and read by
every method, which keeps the two families on identical splits.
