import json,os
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
s=json.load(open(ROOT+"/results/summary.json"))
labels=["1-100\n(census)","101-1000","1001-5000","5001-15000"]
fig,ax=plt.subplots(figsize=(7,4.2))
# manual label offsets (points) per category/stratum to avoid crossed labels
offsets={("truly_unresolved",0):(0,8),("truly_unresolved",1):(0,8),("truly_unresolved",2):(0,8),("truly_unresolved",3):(0,8),
 ("mandate_covered",0):(0,8),("mandate_covered",1):(0,9),("mandate_covered",2):(0,-15),("mandate_covered",3):(0,-15),
 ("signal_true",0):(0,-15),("signal_true",1):(0,-15),("signal_true",2):(0,8),("signal_true",3):(0,8)}
for cat,color in [("truly_unresolved","#c0392b"),("mandate_covered","#e67e22"),("signal_true","#2471a3")]:
    ys=[p["pct"] for p in s["weighted"][cat]["per_stratum"]]
    ax.plot(labels,ys,marker="o",label=cat.replace("_"," "),color=color)
    for i,y in enumerate(ys):
        ax.annotate(f"{y:.1f}%",(i,y),textcoords="offset points",xytext=offsets[(cat,i)],ha="center",fontsize=8,color=color)
ax.set_ylabel("% of stratum"); ax.set_ylim(-12,112); ax.legend(fontsize=8,loc='upper center',bbox_to_anchor=(0.5,-0.14),ncol=3,frameon=False); ax.grid(alpha=.3)
ax.set_title("MFA-requirement public signal by download-rank stratum (n=550)")
fig.tight_layout(); fig.savefig(ROOT+"/paper/figures/fig1_strata.pdf",bbox_inches="tight",pad_inches=0.25); fig.savefig(ROOT+"/figures/fig1_strata.png",dpi=150,bbox_inches="tight",pad_inches=0.25)
comp=s["weighted_composition_truly_unresolved"]["by_download_band"]
order=["<=1M","1-10M","10-50M","50-180M"]
vals=[comp[k]["weighted_share_pct"] for k in order]
fig,ax=plt.subplots(figsize=(7,4.2))
bars=ax.bar(order,vals,color="#c0392b")
for b,k in zip(bars,order):
    v=comp[k]["weighted_share_pct"]
    ax.annotate(f"{v:.1f}%\n(n={comp[k]['sample_k']})",(b.get_x()+b.get_width()/2,v),xytext=(0,4),textcoords="offset points",ha="center",fontsize=8)
ax.set_ylim(0,max(vals)*1.22)
ax.set_ylabel("frame-weighted share of truly-unresolved (%)")
ax.set_xlabel("cumulative downloads band (sample n in labels; shares are frame-weighted)")
ax.set_title("Truly-unresolved composition by download band (frame-weighted)")
fig.tight_layout(); fig.savefig(ROOT+"/paper/figures/fig2_composition.pdf"); fig.savefig(ROOT+"/figures/fig2_composition.png",dpi=150)
print("figures done")
