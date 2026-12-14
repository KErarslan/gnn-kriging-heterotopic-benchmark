import numpy as np, pandas as pd, matplotlib as mpl, matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch
from pathlib import Path
ROOTD = Path(__file__).resolve().parents[1]; R = str(ROOTD / "results" / "stage7-11") + "/"
mpl.rcParams.update({"font.family":"DejaVu Sans","font.size":7,"pdf.fonttype":42,"axes.spines.top":False,"axes.spines.right":False})
f3=pd.read_csv(R+"fig3_soil_ratios_v25.csv"); soil_mae=f3[f3.method=="GNN-K"].ratio.values
# intervals_per_target.csv: parsed from results/stage7-11/reports/cell101_stage11_intervals_semisynthetic.txt
ip=pd.read_csv(str(ROOTD / "results" / "stage7-11" / "intervals_per_target.csv"))
ref=ip[(ip.method=="KED-cv")&(ip.interval=="conformal-norm")].set_index(["data","target"]).IS
g=ip[(ip.method=="GNN-K")&(ip.interval=="conformal")&ip.data.isin(["Jura","Meuse"])]
soil_is=np.array([r.IS/ref[(r.data,r.target)] for r in g.itertuples()])
m=pd.read_csv(R+"fig4_walker_lake_mae_v25.csv"); wl_mae=(m["GNN-K-ctx"]/m["KED-local-ctx"]).values
u=pd.read_csv(R+"uq_walker_lake_per_sample_v25.csv"); p=u.pivot_table(index="sample",columns=["method","interval"],values="IS")
wl_is=(p[("GNN-K-ctx","conformal")]/p[("KED-local-ctx","conformal-norm")]).values
_n=pd.read_csv(str(ROOTD / "results" / "stage12" / "noise_dose_v29.csv")); wl_noise=_n[_n.p==0.1].ratio.values  # Stage 12c, p = 0.1
# Synthetic row: GNN-K-ctx/KED-best for the 32 Gaussian fields of Stage 9 (syn9_results_v22.csv) and the 12 semi-synthetic fields of Stage 11.
syn=np.r_[pd.read_csv(R+"syn9_results_v22.csv")["GNN-K-ctx/KED-best"].values, pd.read_csv(R+"semi_synthetic_v25.csv").ratio.values]
gm=lambda x: float(np.exp(np.mean(np.log(x))))
print("soil mae",soil_mae.round(2),"soil is",soil_is.round(2).min(),soil_is.round(2).max(),"wl",gm(wl_mae),gm(wl_is),"syn",syn.min(),syn.max())
W,H=13/2.54,5.4/2.54
fig=plt.figure(figsize=(W,H))
# left: design
ax0=fig.add_axes([0,0,1,1]); ax0.axis("off"); ax0.set_xlim(0,W); ax0.set_ylim(0,H)
ax0.add_patch(FancyBboxPatch((0.06,0.12),1.55,H-0.24,boxstyle="round,pad=0,rounding_size=0.06",ec="0.4",fc="0.96",lw=0.7))
ax0.text(0.14,H-0.2,"Equal effort",fontsize=8,fontweight="bold",va="top")
ax0.text(0.14,H-0.47,"GNNs vs kriging with\nexternal drift (KED)\n\n• same auxiliary data\n• same inner-fold tuning\n• rules fixed before runs\n• 90% intervals for both\n\nJura, Meuse soils\nWalker Lake (n = 470)\nsynthetic fields\nnoise added to Walker Lake",fontsize=6.6,va="top",linespacing=1.25)
ax=fig.add_axes([0.585,0.25,0.395,0.56])
rows=[("Soil: MAE",soil_mae,"#0072B2"),("Soil: interval score",soil_is,"#0072B2"),("Walker Lake: MAE",wl_mae,"#D55E00"),("Walker Lake: interval score",wl_is,"#D55E00"),("Walker Lake, 10% noise: MAE",wl_noise,"#E69F00"),("Synthetic fields: MAE",syn,"0.45")]
for i,(lab,v,c) in enumerate(rows):
    y=len(rows)-1-i; jit=np.linspace(-0.13,0.13,len(v))
    ax.scatter(v,y+jit,s=7,color=c,alpha=0.65,lw=0)
    ax.plot([gm(v)]*2,[y-0.25,y+0.25],color=c,lw=2)
    ax.text(-0.04,y,lab,ha="right",va="center",fontsize=6.8,transform=ax.get_yaxis_transform())
ax.axvline(1,color="0.3",lw=0.8); ax.set_xscale("log"); ax.set_xlim(0.65,1.7)
ax.set_xticks([0.7,0.8,1.0,1.2,1.5]); ax.set_xticklabels(["0.7","0.8","1.0","1.2","1.5"]); ax.xaxis.set_minor_locator(mpl.ticker.NullLocator())
ax.set_yticks([]); ax.spines["left"].set_visible(False); ax.set_ylim(-0.6,len(rows)-0.4)
ax.set_xlabel("GNN / KED  (< 1: GNN lower)",fontsize=6.8,labelpad=1)
fig.text(0.335,0.975,"GNN vs KED: comparable on soils;\nlower MAE on Walker Lake only without noise",fontsize=6.9,fontweight="bold",va="top")
fig.text(0.335,0.025,"bars: geometric means; synthetic: 32 Gaussian + 12 semi-synthetic fields",fontsize=6.2,color="0.35")
for ext,kw in (("png",{"dpi":600}),("pdf",{})): fig.savefig(str(ROOTD / "figures" / f"Graphical_abstract.{ext}"),**kw)
