# Figures for "The second-largest denominator in an Egyptian fraction for 1".
import pathlib
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
INK="#103449"; TEAL="#006862"; AMBER="#c2780a"; SOFT="#6b7f8e"; PALE="#B8CFD3"
plt.rcParams.update({"font.family":"DejaVu Sans","text.color":INK,"axes.edgecolor":INK,"xtick.color":INK,"ytick.color":INK})
out=pathlib.Path(__file__).parent

# Figure 1: 1 = 1/2 + 1/4 + 1/5 + 1/20, second-largest denominator 5
fig,ax=plt.subplots(figsize=(8.5,2.2),dpi=160); ax.axis("off")
parts=[(2,PALE),(4,PALE),(5,TEAL),(20,AMBER)]; x=0
for d,c in parts:
    w=1/d; ax.add_patch(plt.Rectangle((x,0),w,1,fc=c,ec="white",lw=2))
    ax.text(x+w/2,0.5,f"1/{d}",ha="center",va="center",fontsize=13 if d<20 else 10,color=INK if c==PALE else "white",fontweight="bold")
    x+=w
ax.set_xlim(-0.01,1.01); ax.set_ylim(-0.55,1.35)
ax.text(0,1.12,"1 = 1/2 + 1/4 + 1/5 + 1/20",fontsize=12,fontweight="bold")
ax.text(0,-0.35,"Largest denominator 20 (amber); second-largest 5 (teal). The question: which numbers can play the teal role?",fontsize=9,color=SOFT)
fig.tight_layout(); fig.savefig(out/"fig1_example.png"); plt.close(fig)

# Figure 2: how each range of d is covered
fig,ax=plt.subplots(figsize=(9,3.3),dpi=160)
ax.set_xscale("log"); ax.set_xlim(2,1e21); ax.set_ylim(0,3); ax.set_yticks([])
for s in ("left","right","top"): ax.spines[s].set_visible(False)
segs=[(5,6000,TEAL,"witness table\n5 ≤ d ≤ 6000"),(6000,3e9,INK,"K = 75"),(3e9,6e10,"#2f5f7a","K = 85"),(6e10,4e13,"#4c7d96","K = 150"),(4e13,1e21,SOFT,"K ≥ 400, growing with d")]
for a,b,c,t in segs:
    ax.add_patch(plt.Rectangle((a,1.0),b-a,0.6,fc=c,ec="white"))
    ax.text((a*b)**0.5,1.3,t,ha="center",va="center",fontsize=8.5,color="white",fontweight="bold")
ax.text(6000*1.6,2.0,"odd d > 6000: explicit construction (parameters change by range); even d: double the row for d/2",fontsize=9)
ax.plot([2,4],[0.55,0.55],"x",color=AMBER,ms=9,mew=2); ax.text(2.3,0.2,"2 and 4 impossible",fontsize=9,color=AMBER)
ax.annotate("",(1e21,2.6),(1e8,2.6),arrowprops=dict(arrowstyle="->",color=SOFT,lw=1.2))
ax.text(1e8,2.75,"Martin (2000): all sufficiently large d, no explicit threshold",fontsize=9,color=SOFT); ax.text(4e7,2.6,"?",fontsize=12,color=SOFT,va="center",ha="right")
ax.set_xlabel("d (log scale)")
ax.set_title("Every d ≥ 5 is a second-largest denominator: how each range is covered",loc="left",fontsize=11,fontweight="bold")
fig.tight_layout(); fig.savefig(out/"fig2_ranges.png"); plt.close(fig)
print("ok")
