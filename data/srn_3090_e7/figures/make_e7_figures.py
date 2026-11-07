#!/usr/bin/env python3
"""E7 manuscript figures from data/srn_3090_e7/summary/E7_combined_summary.csv.

  fig_e7_decomposition.{pdf,png}
      Measured mean episode I-COA per policy (P2-P5) under six artifact-loss conditions
      (2x3 grid, double-column width): (a) no loss (CF1), (b) cached set lost (VM1-VM4),
      (c) primary registry lost (VM1, VM5), (d) mirror host lost (VM1, VM6), (e) both
      registries lost (VM1, VM5, VM6), (f) cached set and primary registry lost (CF5).
      Success fraction annotated per bar; Mercury SRN v1 value overlaid as a marker
      (CF1/CF5 from the nested nets, S14/S15/S16/S156 from the decomposition nets).
  fig4_correlated_failure_vs_icoa_v2.{pdf,png}
      E5v2 trend: mean episode I-COA vs correlated-failure size, one line per policy.

Run from the repo root:
  src/srn_model/mercury/.venv/bin/python data/srn_3090_e7/figures/make_e7_figures.py
The old data/srn_3090/figures/fig4_correlated_failure_vs_icoa.png is not touched.
"""
import csv
from pathlib import Path

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
from matplotlib.patches import Patch
import numpy as np

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
SUMMARY = ROOT / 'data/srn_3090_e7/summary/E7_combined_summary.csv'
MODEL = ROOT / 'src/srn_model/mercury/results/comparison.csv'
POLICIES = ['P2', 'P3', 'P4', 'P5']

# dataviz reference palette (validated with scripts/validate_palette.js, light mode):
# categorical slots 1-4 for P2-P5 in the trend figure; slot 1 = Mercury, slot 2 = measurement
# in the decomposition figure (same roles as src/srn_model/mercury/figures/model_measurement).
SLOT = ['#2a78d6', '#eb6834', '#1baf7a', '#eda100']
MERCURY, MEASURED = SLOT[0], SLOT[1]
INK, INK2, MUTED, GRID, AXIS = '#0b0b0b', '#52514e', '#898781', '#e1e0d9', '#c3c2b7'
plt.rcParams.update({
    'font.family': 'DejaVu Sans', 'font.size': 8, 'pdf.fonttype': 42,
    'axes.labelsize': 8, 'xtick.labelsize': 8, 'ytick.labelsize': 8, 'legend.fontsize': 7,
    'axes.edgecolor': AXIS, 'axes.linewidth': .8, 'xtick.color': INK2, 'ytick.color': INK2,
    'axes.labelcolor': INK2, 'text.color': INK, 'axes.titlecolor': INK,
})

# (title, measured table, cf, model scenario), laid out as a 2x3 grid in reading order:
# top row = single-artifact-class losses, bottom row = registry-side losses and the CF5 combination.
CONDITIONS = [
    ('(a) No artifact loss\nCF1: {VM1}', 'E5v2', 1, 'CF1'),
    ('(b) Cached set lost\n{VM1–VM4}', 'cache_only', 4, 'S14'),
    ('(c) Primary registry lost\n{VM1, VM5}', 'registry_only', 2, 'S15'),
    ('(d) Mirror host lost\n{VM1, VM6}', 'mirror_only', 2, 'S16'),
    ('(e) Both registries lost\n{VM1, VM5, VM6}', 'both_registries', 3, 'S156'),
    ('(f) Cached set + primary registry lost\nCF5: {VM1–VM5}', 'E5v2', 5, 'CF5'),
]


def load():
    measured = {(r['table'], r['policy'], int(r['cf'])): r for r in csv.DictReader(SUMMARY.open())}
    model = {(r['policy'], r['scenario']): float(r['mercury_icoa']) for r in csv.DictReader(MODEL.open())}
    return measured, model


def style(ax):
    ax.spines[['top', 'right']].set_visible(False)
    ax.tick_params(length=2.5, width=.8)
    ax.yaxis.grid(True, color=GRID, linewidth=.6)
    ax.set_axisbelow(True)


def succ(r):
    return f"{round(float(r['success']) * int(r['n']))}/{r['n']}"


def save(fig, stem):
    for ext in ('pdf', 'png'):
        fig.savefig(HERE / f'{stem}.{ext}', dpi=300)
    plt.close(fig)


def decomposition(measured, model):
    # Double-column figure (~7.1 in). Every text element is >= 7 pt.
    fig, axes = plt.subplots(2, 3, figsize=(7.1, 3.9), sharex=True, sharey=True)
    x = np.arange(len(POLICIES))
    for ax, (title, table, cf, scen) in zip(axes.flat, CONDITIONS):
        rows = [measured[(table, p, cf)] for p in POLICIES]
        obs = [float(r['icoa_mean']) for r in rows]
        mod = [model[(p, scen)] for p in POLICIES]
        ax.bar(x, obs, .56, color=MEASURED, zorder=2,
               yerr=[float(r['icoa_std']) for r in rows], capsize=2,
               error_kw={'elinewidth': .7, 'capthick': .7, 'ecolor': INK2})
        ax.scatter(x, mod, marker='D', s=26, color=MERCURY, edgecolor='white', linewidth=.8, zorder=4)
        for i, r in enumerate(rows):
            ax.text(i, max(obs[i] + float(r['icoa_std']), mod[i]) + .035, succ(r), ha='center', va='bottom', fontsize=7, color=INK2)
        ax.set_title(title, fontsize=7.5, pad=3, linespacing=1.15, loc='left')
        ax.set_xticks(x, POLICIES)
        ax.set_xlim(-.6, len(POLICIES) - .4)
        ax.set_ylim(0, .88)
        ax.set_yticks([0, .2, .4, .6, .8])
        style(ax)
    for ax in axes[:, 0]:
        ax.set_ylabel('Mean episode I-COA')
    handles = [Patch(color=MEASURED, label='Six-VM measurement, baseline controller, mean +/- SD; N=10 (label = restored/10)'),
               Line2D([], [], marker='D', color=MERCURY, markeredgecolor='white', linestyle='none',
                      markersize=5.5, label='Mercury SRN model v1 (no refitting)')]
    fig.legend(handles=handles, loc='upper center', ncol=2, frameon=False, bbox_to_anchor=(.5, 1.0),
               fontsize=7, handlelength=1.2, handletextpad=.5, columnspacing=1.6)
    fig.tight_layout(rect=(0, 0, 1, .955), h_pad=1.0, w_pad=.9)
    save(fig, 'fig_e7_decomposition')


def trend(measured):
    cfs = [1, 3, 5]
    xpos = np.arange(len(cfs))
    dodge = np.array([-.09, -.03, .03, .09])   # categorical x: dodge so coincident P2/P4 stay visible
    markers = ['o', 's', '^', 'D']
    fig, ax = plt.subplots(figsize=(3.5, 2.8))
    for j, p in enumerate(POLICIES):
        y = [float(measured[('E5v2', p, k)]['icoa_mean']) for k in cfs]
        ax.plot(xpos + dodge[j], y, color=SLOT[j], linewidth=1.5, solid_capstyle='round', zorder=3)
        ax.errorbar(xpos + dodge[j], y,
                    yerr=[float(measured[('E5v2', p, k)]['icoa_std']) for k in cfs],
                    linestyle='none', marker=markers[j], markersize=5.5, color=SLOT[j],
                    markeredgecolor='white', markeredgewidth=.8, capsize=2, elinewidth=.8,
                    zorder=4, label=p)
    ax.axhline(0, color=AXIS, linewidth=.8, zorder=1)
    ax.set_xticks(xpos, [f'CF{k}\n({k} VM{"s" if k > 1 else ""})' for k in cfs])
    ax.set_xlabel('Correlated-failure size')
    ax.set_ylabel('Mean episode I-COA')
    ax.set_ylim(-.03, .68)
    ax.set_yticks([0, .2, .4, .6])
    ax.set_xlim(-.35, 2.35)
    style(ax)
    ax.legend(loc='upper right', ncol=2, frameon=False, handletextpad=.3, columnspacing=1.0, borderaxespad=.2)
    # Annotations live in empty regions; leaders stay clear of the series lines.
    leader = dict(arrowstyle='-', color=MUTED, linewidth=.7, shrinkB=5)
    ax.text(.45, .32, 'P2 ≈ P4 (primary pull)', fontsize=7, color=INK2, ha='left', va='bottom')
    ax.annotate('P2, P3 collapse at CF5\n(cache + primary registry gone)', xy=(xpos[2] - .09, .005),
                xytext=(.6, .06), fontsize=7, color=INK2, ha='center', va='center', linespacing=1.15,
                arrowprops=leader)
    ax.annotate('P4, P5: mirror pull\nvia the spare', xy=(xpos[2] + .09, .085), xytext=(1.82, .4),
                fontsize=7, color=INK2, ha='center', va='center', linespacing=1.15, arrowprops=leader)
    fig.tight_layout()
    save(fig, 'fig4_correlated_failure_vs_icoa_v2')


if __name__ == '__main__':
    m, mod = load()
    decomposition(m, mod)
    trend(m)
    print('wrote', sorted(p.name for p in HERE.glob('fig*')))
