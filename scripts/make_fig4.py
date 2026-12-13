"""Redraws Fig. 4 (Walker Lake equal-effort ladder) from figures/data/Fig4_data.csv.
Same code and style as notebook CELL 102; runs without the notebook (numpy, pandas, matplotlib)."""
from pathlib import Path
import numpy as np, pandas as pd, matplotlib as mpl, matplotlib.pyplot as plt
from matplotlib.lines import Line2D
ROOTD = Path(__file__).resolve().parents[1]; DATA = ROOTD / "figures" / "data" / "Fig4_data.csv"; OUT = ROOTD / "figures"
W2 = 174 / 25.4
mpl.rcParams.update({"font.family": "DejaVu Sans", "font.size": 8, "axes.titlesize": 8, "axes.labelsize": 8, "legend.fontsize": 7, "xtick.labelsize": 7, "ytick.labelsize": 7,
                     "axes.spines.top": False, "axes.spines.right": False, "legend.frameon": False, "axes.titlelocation": "left",
                     "pdf.fonttype": 42, "ps.fonttype": 42, "savefig.dpi": 600, "savefig.bbox": "tight"})
def save3(fig, name):
    for ext in ("pdf", "png"): fig.savefig(OUT / f"{name}.{ext}")
    print("saved", name)
gm = lambda x: float(np.exp(np.mean(np.log(np.asarray(x, float)))))
def _logy(ax, ticks=(0.6, 0.7, 0.8, 0.9, 1.0, 1.2, 1.5)):
    ax.set_yscale("log"); ax.yaxis.set_major_locator(mpl.ticker.FixedLocator(ticks))
    ax.yaxis.set_major_formatter(mpl.ticker.FormatStrFormatter("%.1f")); ax.yaxis.set_minor_locator(mpl.ticker.NullLocator())
    ax.axhline(1, color="0.5", lw=0.8); ax.axhline(0.9, color="0.75", lw=0.8, ls=":")
def _letter(ax, L, dx=-0.10): ax.text(dx, 1.04, L, transform=ax.transAxes, fontweight="bold", fontsize=9)
# ---------- Fig. 4: Walker Lake — (a) MAE of each method in the 6 samples, (b) the equal-effort ladder
F4M = ["KED-sel", "KED-cv", "KED-reml", "KED-local", "KED-ctx-sel", "KED-ctx-cv", "KED-local-ctx", "RK-MLP-v3-ctx", "GNN-K", "GNN-K-iso", "GNN-K-ctx", "GNN-K-ctx-iso"]
T4 = pd.read_csv(DATA).set_index("sample")
fam = lambda m: "#D55E00" if m.startswith("GNN") else ("#009E73" if m.startswith("RK") else ("#0072B2" if "ctx" in m else "#56B4E9"))
fig, axs = plt.subplots(1, 2, figsize=(0.90 * W2, 0.44 * W2), gridspec_kw={"width_ratios": [1.15, 1]}, layout="constrained")
ax = axs[0]
for i, m in enumerate(F4M):
    v = T4[m].dropna().values; ax.scatter(np.full(len(v), i) + np.linspace(-0.15, 0.15, len(v)), v, s=8, color=fam(m), alpha=0.7, linewidths=0)
    if len(v): ax.plot([i - 0.3, i + 0.3], [np.median(v)] * 2, color=fam(m), lw=2)
ax.set_xticks(range(len(F4M))); ax.set_xticklabels(F4M, rotation=60, ha="right"); ax.set_ylabel("MAE on the unsampled points")
ax.set_title("Six samples of 470 points"); ax.axvline(6.5, color="0.85", lw=0.8); ax.axvline(7.5, color="0.85", lw=0.8)
RUNGS = [("KED-sel", "GNN-K", "GNN-K-iso"), ("KED-cv", "GNN-K", "GNN-K-iso"), ("KED-reml", "GNN-K", "GNN-K-iso"), ("KED-local", "GNN-K", "GNN-K-iso"),
         ("KED-ctx-sel", "GNN-K-ctx", "GNN-K-ctx-iso"), ("KED-ctx-cv", "GNN-K-ctx", "GNN-K-ctx-iso"), ("KED-local-ctx", "GNN-K-ctx", "GNN-K-ctx-iso")]
ax = axs[1]
for i, (k, n1, n2) in enumerate(RUNGS):
    for dx, n, face in ((-0.12, n1, "#D55E00"), (0.12, n2, "white")):
        r = (T4[n] / T4[k]).dropna(); ax.scatter(np.full(len(r), i + dx), r, s=9, color=face, edgecolor="#D55E00", linewidths=0.7, zorder=3)
        if len(r): ax.plot([i + dx - 0.1, i + dx + 0.1], [gm(r)] * 2, color="#D55E00", lw=2, zorder=4)
_logy(ax); ax.set_ylim(top=1.16); ax.set_xticks(range(len(RUNGS))); ax.set_xticklabels([k for k, _, _ in RUNGS], rotation=60, ha="right")
ax.axvline(3.5, color="0.85", lw=0.8); _bt = ax.get_xaxis_transform()
ax.text(1.5, 0.97, "auxiliary U only", ha="center", va="top", fontsize=7, transform=_bt); ax.text(5.0, 0.97, "U + context features", ha="center", va="top", fontsize=7, transform=_bt)
ax.set_ylabel("Network MAE / kriging MAE"); ax.set_title("Network vs. each kriging variant")
ax.legend(handles=[Line2D([], [], marker="o", ls="", ms=4, color="#D55E00", label="dx, dy"), Line2D([], [], marker="o", ls="", ms=4, mfc="white", mec="#D55E00", label="distance only")],
          loc="upper right", bbox_to_anchor=(1.0, 0.92), fontsize=6.5, handletextpad=0.3, borderaxespad=0.2)
_letter(axs[0], "a", -0.13); _letter(axs[1], "b", -0.15)
save3(fig, "Fig4_walker_lake_equal_effort"); 

