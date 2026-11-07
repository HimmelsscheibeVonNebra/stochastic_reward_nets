#!/usr/bin/env python3
"""E8 figures: recovery-time phase breakdown, baseline vs domain-aware controller.
Reads summary/e8_phase_breakdown.csv (audited by src/server/audit_e8_phases.py).
Writes fig_e8_phases.{pdf,png}. Palette: dataviz reference categorical slots (fixed order)."""
import csv, pathlib
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Patch
ROOT = pathlib.Path(__file__).resolve().parents[3]
HERE = pathlib.Path(__file__).resolve().parent
rows = list(csv.DictReader(open(ROOT / "data/srn_3090_e7/summary/e8_phase_breakdown.csv")))
PH = ["control", "image", "start", "health", "failover"]
LAB = {"control": "pre-action control", "image": "image acquisition", "start": "create/start",
       "health": "health check", "failover": "address failover"}
COL = {"control": "#2a78d6", "image": "#eb6834", "start": "#1baf7a", "health": "#eda100", "failover": "#e87ba4"}
INK, INK2, GRID = "#0b0b0b", "#52514e", "#e6e5e1"
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 7.5, "pdf.fonttype": 42, "axes.edgecolor": INK2, "axes.linewidth": 0.6})
def get(ctrl, p, cf):
    for r in rows:
        if r["controller"] == ctrl and r["policy"] == p and int(r["cf"]) == cf: return r
    return None
fig, axes = plt.subplots(1, 3, figsize=(7.1, 2.6), sharey=True)
pols = ["P2", "P3", "P4", "P5"]; w = 0.36
for ax, cf in zip(axes, (1, 3, 5)):
    ax.set_title(f"CF{cf}", fontsize=8.5, color=INK, pad=4)
    for i, p in enumerate(pols):
        for j, (ctrl, lab) in enumerate((("baseline", "B"), ("domain-aware", "D"))):
            x = i + (j - 0.5) * (w + 0.04); r = get(ctrl, p, cf); bottom = 0.0
            assert r is not None, (ctrl, p, cf)
            ax.text(x, -1.6, lab, ha="center", va="top", fontsize=6.3, color=INK2)
            if int(r['restored']) == 0:
                ax.text(x, 0.6, f"0/{r['n']}", ha="center", va="bottom", fontsize=6.5, color=INK2, rotation=90); continue
            for ph in PH:
                v = float(r[ph])
                assert v >= 0, (ctrl, p, cf, ph, v)
                if v <= 0: continue
                ax.bar(x, v, w, bottom=bottom, color=COL[ph], edgecolor="white", linewidth=0.6, zorder=3); bottom += v
            ax.text(x, bottom + 0.4, f"{bottom:.1f}", ha="center", va="bottom", fontsize=6.3, color=INK2)
            assert abs(bottom - float(r['recovery'])) < 1e-6
    ax.axhline(30, color="#e34948", lw=0.8, ls=(0, (3, 2)), zorder=2)
    ax.set_xticks(range(4)); ax.set_xticklabels(pols); ax.tick_params(axis="x", length=0, pad=12)
    ax.set_xlim(-0.6, 3.6); ax.set_ylim(0, 34)
    ax.yaxis.grid(True, color=GRID, lw=0.6, zorder=0); ax.set_axisbelow(True)
    for s in ("top", "right"): ax.spines[s].set_visible(False)
axes[0].set_ylabel("Mean recovery time (s)", color=INK)
axes[2].text(3.55, 30.6, "SLA 30 s", ha="right", va="bottom", fontsize=6.5, color="#e34948")
handles = [Patch(facecolor=COL[ph], edgecolor="white", label=LAB[ph]) for ph in PH]
fig.legend(handles=handles, ncol=5, loc="lower center", bbox_to_anchor=(0.5, -0.02), frameon=False, fontsize=6.8, handlelength=1.2, columnspacing=1.0)
fig.text(0.5, -0.1, "B = baseline, D = domain-aware; restored trials only; N = 30 for CF5 P4/P5, otherwise 10; 0/10 = no recovery",
         ha="center", fontsize=6.5, color=INK2)
fig.tight_layout(rect=(0, 0.06, 1, 1))
for ext in ("pdf", "png"): fig.savefig(HERE / f"fig_e8_phases.{ext}", dpi=300, bbox_inches="tight", pad_inches=0.04)
print("wrote", HERE / "fig_e8_phases.pdf")
