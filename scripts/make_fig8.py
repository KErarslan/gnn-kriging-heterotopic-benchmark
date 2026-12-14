"""Fig. 8 — Noise dose on the real Walker Lake field (Stage 12c).

Reads figures/data/Fig8_data.csv (per setting: inner-fold wMAE and test MAE of GNN-K-ctx and KED-best,
from Cell 108 of notebooks/GNN_kriging_benchmark_v30.ipynb) and writes figures/Fig8_noise_dose.{png,pdf}.
Run from anywhere: python scripts/make_fig8.py
"""
from pathlib import Path
import numpy as np, pandas as pd, matplotlib as mpl, matplotlib.pyplot as plt
from matplotlib.ticker import FixedLocator, FixedFormatter, NullLocator

ROOT = Path(__file__).resolve().parents[1]
D = pd.read_csv(ROOT / "figures" / "data" / "Fig8_data.csv")
D["test_ratio"] = D.nn_te / D.ked_te
D["inner_ratio"] = D.nn_in / D.ked_in
D["failed"] = D.nn_te > 2 * D.ked_te                       # the two failed network runs (Cell 108)
gm = lambda x: float(np.exp(np.mean(np.log(x))))
G = D.groupby("p").test_ratio.agg(gm)

mpl.rcParams.update({"font.family": "DejaVu Sans", "font.size": 8, "axes.labelsize": 8, "axes.titlesize": 8,
                     "xtick.labelsize": 7, "ytick.labelsize": 7, "legend.fontsize": 7, "legend.frameon": False,
                     "axes.spines.top": False, "axes.spines.right": False, "xtick.direction": "out",
                     "ytick.direction": "out", "axes.titlelocation": "left", "pdf.fonttype": 42})
YT, XT = [0.6, 0.8, 1, 1.5, 2, 3, 5], [0.7, 0.8, 0.9, 1.0, 1.1]
PCOL = {0.0: "#1a1a1a", 0.1: "#3b6fb6", 0.2: "#8c6bb1", 0.4: "#d95f02"}
PMRK = {0.0: "o", 0.1: "s", 0.2: "^", 0.4: "D"}

def log_axis(axis, ticks):
    axis.set_major_locator(FixedLocator(ticks)); axis.set_major_formatter(FixedFormatter([str(v) for v in ticks]))
    axis.set_minor_locator(NullLocator())

fig, (a, b) = plt.subplots(1, 2, figsize=(7.2, 2.9), gridspec_kw={"wspace": 0.32})
for smp, d in D.groupby("sample"):
    d = d.sort_values("p"); col = "#D55E00" if smp == "classic" else "#9a9a9a"
    a.plot(d.p, d.test_ratio, "-", color=col, lw=0.9 if smp == "classic" else 0.7, zorder=2)
    a.scatter(d.p[~d.failed], d.test_ratio[~d.failed], s=14, color=col, zorder=3)
    a.scatter(d.p[d.failed], d.test_ratio[d.failed], s=22, facecolor="white", edgecolor="#4d4d4d", lw=0.9, zorder=4)
a.plot(G.index, G.values, "-s", color="black", lw=1.8, ms=4.5, zorder=5)
a.axhline(1.0, color="#6B6B6B", lw=0.6, zorder=1)
a.set_yscale("log"); log_axis(a.yaxis, YT); a.set_ylim(0.58, 6.2)
a.set_xticks([0, 0.1, 0.2, 0.4]); a.set_xlim(-0.03, 0.53)
a.set_xlabel("Noise share p at the sample points"); a.set_ylabel("Test MAE ratio GNN-K-ctx / KED-best")
a.set_title("The advantage vanishes at 10% noise")
a.text(0.415, G[0.4], "geometric mean", fontsize=7, ha="left", va="center")
a.text(0.415, 0.86, "five random\nsamples", fontsize=7, color="#6B6B6B", ha="left", va="center")
a.text(0.012, 0.645, "classic sample", fontsize=7, color="#B04A00", ha="left", va="center")
a.text(0.188, 4.38, "network failure", fontsize=7, color="#4d4d4d", ha="right", va="center")

for p in PCOL:
    d = D[D.p == p]
    b.scatter(d.inner_ratio[~d.failed], d.test_ratio[~d.failed], s=18, marker=PMRK[p], color=PCOL[p], label=f"p = {p:g}", zorder=3)
    b.scatter(d.inner_ratio[d.failed], d.test_ratio[d.failed], s=24, marker=PMRK[p], facecolor="white", edgecolor=PCOL[p], lw=0.9, zorder=3)
b.plot((0.7, 1.12), (0.7, 1.12), color="#6B6B6B", lw=0.6, ls="--", zorder=1)
b.axhline(1.0, color="#6B6B6B", lw=0.6, zorder=1); b.axvline(1.0, color="#6B6B6B", lw=0.6, zorder=1)
b.set_yscale("log"); b.set_xscale("log"); b.set_ylim(0.58, 6.2); b.set_xlim(0.7, 1.12)
log_axis(b.yaxis, YT); log_axis(b.xaxis, XT)
b.set_xlabel("Inner-fold wMAE ratio (seen by the selection)"); b.set_ylabel("Test MAE ratio GNN-K-ctx / KED-best")
b.set_title("Inner folds did not reveal the test differences")
b.legend(loc="upper left", handletextpad=0.2, borderaxespad=0.2)
b.text(0.715, 0.655, "1:1", fontsize=7, color="#6B6B6B", ha="left", va="center")
for ax, letter in ((a, "a"), (b, "b")):
    ax.text(-0.18, 1.02, letter, transform=ax.transAxes, fontsize=9, fontweight="bold", ha="left", va="bottom")

out = ROOT / "figures" / "Fig8_noise_dose"
fig.savefig(f"{out}.png", dpi=600, bbox_inches="tight"); fig.savefig(f"{out}.pdf", bbox_inches="tight")
print("saved", out)
