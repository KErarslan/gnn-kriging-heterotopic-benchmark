import matplotlib as mpl, matplotlib.pyplot as plt
from pathlib import Path
OUT = Path(__file__).resolve().parents[1] / "figures"
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch
mpl.rcParams.update({"font.family":"DejaVu Sans","font.size":7,"pdf.fonttype":42,"savefig.dpi":600})
W,H=7.2,5.6
fig=plt.figure(figsize=(W,H)); ax=fig.add_axes([0,0,1,1]); ax.set_xlim(0,W); ax.set_ylim(0,H); ax.axis("off")
def box(x,y,w,h,ec="0.35",fc="white",lw=0.9):
    ax.add_patch(FancyBboxPatch((x,y),w,h,boxstyle="round,pad=0,rounding_size=0.06",ec=ec,fc=fc,lw=lw))
def txt(x,y,s,size=7,weight="normal",color="black",ha="left",va="top",ls=1.3):
    ax.text(x,y,s,fontsize=size,fontweight=weight,color=color,ha=ha,va=va,linespacing=ls)
def head(y,s): txt(0.08,y,s,size=8.5,weight="bold")
BLUE,ORANGE="#0072B2","#D55E00"
# ---- A
head(H-0.08,"A  Data and their role")
y0,h=H-1.58,1.30; xs=[0.08,2.46,4.84]; w=2.28
cards=[("Soil data (Jura, Meuse)",
        "Jura n = 359, Meuse n = 155; 4 metals\nauxiliaries: other metals; river distance,\nflooding class, soil type\nrepeated 5 × 5 CV, 4 inner folds",
        "Role: practical relevance (RQ1)"),
       ("Walker Lake",
        "exhaustive truth, 78 000 nodes\nV = x̄ · ln(U + 1)/10, noise-free\nclassic + 5 random samples (n = 470)\ncontext features of U (3 scales)",
        "Role: does an advantage survive\nequal-effort kriging? (RQ2)"),
       ("Synthetic and proxy fields",
        "proxy: x̄ reconstructed / rotated 180°\nGaussian fields, coupling w ∈ {0, 0.5, 1}\nsemi-synthetic fields on the real U\nnoise dose (Stage 4)",
        "Role: what reproduces the\nadvantage? (RQ3)")]
for x,(t,b,r) in zip(xs,cards):
    box(x,y0,w,h); txt(x+0.08,y0+h-0.07,t,size=7.5,weight="bold"); txt(x+0.08,y0+h-0.29,b); txt(x+0.08,y0+0.08,r,color="0.3",va="bottom")
# ---- B
yB=y0-0.22; head(yB,"B  Two method families with the same information and the same selection protocol")
yb,hb=yB-1.52,1.30
box(0.08,yb,2.28,hb,ec=BLUE,fc="#EAF3FA",lw=1.1); txt(0.16,yb+hb-0.07,"Kriging-based",size=7.5,weight="bold",color=BLUE)
txt(0.16,yb+hb-0.29,"OK, RK (references)\nKED-sel  inner-fold drift and scale\n→ KED-cv  + structure × anisotropy\n→ KED-reml  REML covariance\n→ KED-local  moving-window drift\n-ctx: same context features in the drift")
box(2.46,yb,2.28,hb,ec="0.2",fc="0.95",lw=1.1); txt(2.54,yb+hb-0.07,"Shared protocol",size=7.5,weight="bold")
txt(2.54,yb+hb-0.29,"same inputs at the target and at\ntraining points; no test targets\nall tuning on the same inner folds\nMAE; Wilcoxon + Holm; block bootstrap\n90% intervals: native and conformal;\ninterval score (RQ4)")
box(4.84,yb,2.28,hb,ec=ORANGE,fc="#FCEFE6",lw=1.1); txt(4.92,yb+hb-0.07,"Neural",size=7.5,weight="bold",color=ORANGE)
txt(4.92,yb+hb-0.29,"GNN-K (learned kriging), -iso, -ctx\nGNN-SAGE, GNN-GCN\nNN-GLS (GLS-trained hybrid)\nGNN-sel (seven candidates)\nAvg (GNN-sel + KED-sel)\nRK-MLP-v3-ctx (two-stage hybrid)")
for x0,x1 in ((2.46,2.36),(4.74,4.84)):
    ax.add_patch(FancyArrowPatch((x0,yb+hb/2),(x1,yb+hb/2),arrowstyle="-|>",mutation_scale=7,lw=0.9,color="0.2"))
# ---- C
yC=yb-0.22; head(yC,"C  Staged design and evidence layers")
ys,hs=yC-0.84,0.62
stages=[("Stages 0–2","Jura:\nconfirmatory test"),("Stage 3","Walker Lake\nvs truth"),("Stage 4","synthetic fields,\nproxies, Meuse"),("Stages 5–6","equal neural\neffort; figures"),
        ("Stage 7","equal-effort\nKED; anisotropy"),("Stage 8","local KED;\nmaps"),("Stages 9–10","coupled fields;\nGCN; budget"),("Stages 11–12","intervals; noise;\nsemi-synthetic")]
sw,gap=0.815,0.07
for i,(t,b) in enumerate(stages):
    x=0.08+i*(sw+gap); post=i>=4
    box(x,ys,sw,hs,ec=("0.1" if post else "0.45"),fc=("#FFF4CC" if post else "white"))
    txt(x+sw/2,ys+hs-0.06,t,weight="bold",ha="center"); txt(x+sw/2,ys+hs-0.25,b,ha="center",size=6.3)
    if i<7: ax.add_patch(FancyArrowPatch((x+sw,ys+hs/2),(x+sw+gap,ys+hs/2),arrowstyle="-|>",mutation_scale=5,lw=0.7,color="0.5"))
xpre=0.08+4*(sw+gap)-gap/2
txt(0.08,ys-0.06,"first phase",color="0.35",size=6.8); txt(xpre+gap/2,ys-0.06,"second phase (8–14 December 2026)",color="0.1",size=6.8)
ax.plot([xpre,xpre],[ys-0.18,ys+hs+0.05],color="0.3",lw=0.8,ls=(0,(3,2)))
# evidence layers
ye,he=0.08,0.62; lw_=(7.04-4*0.06)/5
layers=[("C  Confirmatory","Jura: GNN-K vs RK","0.42","white"),("R  Rule-based","H9-1; R7–R8; S9–S12","0.58","white"),
        ("D  Pre-declared,\n    pilots seen","H2–H8; M1–M3","0.74","black"),("E  Exploratory","error diagnostics,\ncost","0.84","black"),("PH  Post hoc","H9-4; Stage 12a–b","0.92","black")]
for i,(t,b,fc,tc) in enumerate(layers):
    x=0.08+i*(lw_+0.06); ax.add_patch(FancyBboxPatch((x,ye),lw_,he,boxstyle="round,pad=0,rounding_size=0.05",ec="none",fc=fc))
    txt(x+0.07,ye+he-0.07,t,weight="bold",color=tc); txt(x+0.07,ye+0.08,b,color=tc,va="bottom")
ax.add_patch(FancyArrowPatch((3.9,ye+he+0.11),(0.3,ye+he+0.11),arrowstyle="-|>",mutation_scale=7,lw=0.8,color="0.4"))
txt(4.0,ye+he+0.11,"stronger inference",color="0.35",va="center",size=6.8)
fig.savefig(OUT / "Fig1_study_design.pdf"); fig.savefig(OUT / "Fig1_study_design.png")
print("saved")
