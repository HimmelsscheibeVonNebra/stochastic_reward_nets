#!/usr/bin/env python3
"""Publication figure: measured vs model v1 vs model v2 (CF1-calibrated), both controllers.

Reads results_v2/comparison.csv (run_mercury_v2.py) and writes
figures/model_v2_measurement.{pdf,svg,png} in the style of figures/model_measurement.pdf
(figure* at 0.94\\textwidth ~ 6.7 in; two rows = controllers, three columns = CF1/CF3/CF5).
Colors: dataviz reference palette slots validated for this bar order (blue, aqua, orange).
Domain-aware CF5 survivor cells are drawn without a measured bar and labelled
"pending re-measurement" while comparison.csv flags them.
"""
import csv
from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np

HERE = Path(__file__).resolve().parent
OUT = HERE / 'figures'
OUT.mkdir(exist_ok=True)
plt.rcParams.update({'font.family': 'DejaVu Sans', 'font.size': 10, 'pdf.fonttype': 42, 'svg.fonttype': 'none'})
V1, V2, MEASURED = '#2a78d6', '#1baf7a', '#eb6834'
INK2, MUTED, GRID, AXIS, SURFACE = '#52514e', '#898781', '#e1e0d9', '#c3c2b7', '#fcfcfb'
CONTROLLERS = (('baseline', 'Baseline controller'), ('domain-aware', 'Domain-aware controller'))
POLICIES = ('P2', 'P3', 'P4', 'P5')


def main():
    rows = list(csv.DictReader((HERE / 'results_v2/comparison.csv').open()))
    cell = {(r['controller'], r['scenario'], r['policy']): r for r in rows}
    fig, axes = plt.subplots(2, 3, figsize=(7.2, 4.5), sharey=True)
    w = .27
    for i, (ctrl, title) in enumerate(CONTROLLERS):
        for j, k in enumerate((1, 3, 5)):
            ax = axes[i, j]
            rs = [cell[ctrl, f'CF{k}', p] for p in POLICIES]
            x = np.arange(len(rs))
            v1 = [float(r['model_v1']) for r in rs]
            v2 = [float(r['model_v2_cf1cal']) for r in rs]
            pend = [r['pending_remeasurement'] == 'True' for r in rs]
            meas = [0. if pd else float(r['measured']) for r, pd in zip(rs, pend)]
            ax.bar(x - w, v1, w * .9, color=V1, label='Model v1 (Mercury SRN)', zorder=2)
            ax.bar(x, v2, w * .9, color=V2, label='Model v2, CF1-calibrated (Mercury SRN)', zorder=2)
            ax.bar(x + w, meas, w * .9, color=MEASURED, label='Measurement: mean +/- SD', zorder=2,
                   yerr=[0. if pd else float(r['measured_std']) for r, pd in zip(rs, pend)],
                   capsize=2, error_kw={'elinewidth': .7, 'capthick': .7, 'ecolor': INK2})
            for n, r in enumerate(rs):
                if max(v1[n], v2[n], meas[n]) == 0 and not pend[n]:
                    ax.text(n, .012, 'no path', ha='center', va='bottom', fontsize=7, color=MUTED)
            if any(pend):
                xs = [n for n in range(len(rs)) if pend[n]]
                ax.text(np.mean(xs), max(v2) + .05, 'measured: pending\nre-measurement', ha='center', va='bottom',
                        fontsize=6.5, color=MUTED, linespacing=1.15)
            ax.set_xticks(x, POLICIES)
            ax.set_ylim(0, 1.0)
            ax.set_yticks([0, .2, .4, .6, .8, 1.0])
            label = f'CF{k}' + ('  (v2 calibration cells, in-sample)' if k == 1 else '  (out-of-sample)')
            ax.set_title(label, fontsize=8, color=INK2, loc='left')
            ax.tick_params(labelsize=8, colors=INK2, length=2.5)
            ax.yaxis.grid(True, color=GRID, linewidth=.6)
            ax.set_axisbelow(True)
            ax.spines[['right', 'top']].set_visible(False)
            for sp in ('left', 'bottom'):
                ax.spines[sp].set_color(AXIS)
                ax.spines[sp].set_linewidth(.8)
            ax.set_facecolor(SURFACE)
        axes[i, 0].set_ylabel(f'{title}\nMean episode I-COA', fontsize=8, color=INK2)
    handles, labels = axes[0, 0].get_legend_handles_labels()
    fig.legend(handles, labels, fontsize=7.5, frameon=False, loc='upper center', ncol=3, bbox_to_anchor=(.53, 1.0),
               handlelength=1.2, columnspacing=1.4)
    fig.tight_layout(w_pad=1.0, h_pad=1.4, rect=(0, 0, 1, .95))
    for ext in ('pdf', 'svg', 'png'):
        fig.savefig(OUT / f'model_v2_measurement.{ext}', dpi=300, bbox_inches='tight', pad_inches=.08)
    plt.close(fig)
    print('wrote', OUT / 'model_v2_measurement.{pdf,svg,png}')


if __name__ == '__main__':
    main()
