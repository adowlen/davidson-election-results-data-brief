import json, matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
stats=json.load(open("stats.json"))
els=[v for v in stats["elections"].values() if v["usable"]]
pg=[v for v in els if v["type"]=="Presidential general"]
pg=sorted(pg, key=lambda v: v["date"])
plt.rcParams.update({"font.size":9,"axes.edgecolor":"#444444"})
# 1 presidential generals stacked
fig,ax=plt.subplots(figsize=(7.2,4.2))
x=range(len(pg)); labels=[v["date"][:4] for v in pg]
ax.bar(x,[v["early_pct"] for v in pg],color="#0f766e",label="Early")
ax.bar(x,[v["absentee_pct"] for v in pg],bottom=[v["early_pct"] for v in pg],color="#d97706",label="Absentee")
bot=[v["early_pct"]+v["absentee_pct"] for v in pg]
ax.bar(x,[v["poll_pct"] for v in pg],bottom=bot,color="#374151",label="Poll (Election Day)")
for i,v in enumerate(pg): ax.text(i, v["early_pct"]/2, f"{v['early_pct']:.1f}%", ha="center", va="center", color="white", fontsize=9)
ax.set_xticks(list(x)); ax.set_xticklabels(labels); ax.set_ylabel("Share of candidate votes (%)")
ax.set_title("Presidential generals: early voting carries all three\nShares of recorded candidate votes, by mode (residual <0.3% not labeled)", fontsize=10)
ax.legend(fontsize=8); fig.tight_layout(); fig.savefig("charts/chart_presidential_generals_mode.png", dpi=200); plt.close(fig)
# 2 absentee spike across all usable elections
els_s=sorted(els, key=lambda v: v["date"])
fig,ax=plt.subplots(figsize=(7.6,4.2))
ax.plot([v["date"] for v in els_s],[v["absentee_pct"] for v in els_s],marker="o",color="#d97706",linewidth=1.4)
for v in els_s:
    if v["absentee_pct"]>=10: ax.annotate(f"{v['absentee_pct']:.2f}%\n{v['date']}", (v["date"], v["absentee_pct"]), fontsize=7.5, ha="center", va="bottom")
ax.set_ylabel("Absentee share of candidate votes (%)"); ax.set_title("The 2020 absentee spike, and the return to low single digits\nEach point is one usable election (28 of 30; two 2022 elections excluded)", fontsize=10)
plt.setp(ax.get_xticklabels(), rotation=45, ha="left", fontsize=7); fig.tight_layout(); fig.savefig("charts/chart_absentee_trend.png", dpi=200); plt.close(fig)
# 3 early share by election type (median)
tm=stats["type_medians"]; order=["Presidential general","State/federal general (non-presidential year)","Metro general","Metro runoff","Primary","Special / municipal"]
fig,ax=plt.subplots(figsize=(7.4,4.4))
vals=[tm[t]["early_pct_median"] for t in order]; labs=[t.replace(" (non-presidential year)","") for t in order]
bars=ax.barh(labs[::-1], vals[::-1], color="#0f766e")
for b,v in zip(bars, vals[::-1]): ax.text(v+1, b.get_y()+b.get_height()/2, f"{v:.2f}%", va="center", fontsize=9)
ax.set_xlabel("Median early-vote share of candidate votes (%) - one observation per election")
ax.set_title("Early voting leads in general elections; Election Day still leads\nin most primaries and specials (medians)", fontsize=10)
fig.tight_layout(); fig.savefig("charts/chart_early_by_type.png", dpi=200); plt.close(fig)
# 4 poll vs early scatter all elections
fig,ax=plt.subplots(figsize=(7.2,4.4))
ax.scatter([v["early_pct"] for v in els],[v["poll_pct"] for v in els],color="#374151")
ax.set_xlim(-4, 80)
for v in els:
    if v["early_pct"]>=68 or v["poll_pct"]>=90: ax.annotate(v["date"], (v["early_pct"], v["poll_pct"]), fontsize=7.5, xytext=(-52,4), textcoords="offset points")
ax.set_xlabel("Early share (%)"); ax.set_ylabel("Poll (Election Day) share (%)")
ax.set_title("Every usable election: early share against Election Day share\nShares of recorded candidate votes (2023 HD52 special primary at far left - see brief)", fontsize=10)
fig.tight_layout(); fig.savefig("charts/chart_early_vs_poll.png", dpi=200); plt.close(fig)
print("charts done")
