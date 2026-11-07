#!/usr/bin/env python3
"""Compare Mercury SRN predictions with stored six-VM measurements, without refitting.

Default measured source (authoritative since the 2026-10-07 E7 campaign):
  data/srn_3090_e7/summary/E7_combined_summary.csv
    table=E5v2             P2-P5 x CF1/CF3/CF5           <-> comparison.csv scenario CF1/CF3/CF5
    table=cache_only       failed set {VM1,VM2,VM3,VM4}   <-> scenario S14
    table=registry_only    failed set {VM1,VM5}           <-> scenario S15
    table=mirror_only      failed set {VM1,VM6}           <-> scenario S16   (2026-10-08)
    table=both_registries  failed set {VM1,VM5,VM6}       <-> scenario S156  (2026-10-08)
  (E4v2_mirror_available, E5v2_cf5_n30, E6v2_*, E8, E10_* have no v1 counterpart here and are skipped;
   E5v2_cf5_n30 is quoted as a note.)

Legacy source (history only, `--legacy`):
  data/srn_3090_rerun/summary/E5_correlated_failure_summary.csv
  Its 2026-07-16 "pull" trials were no-op pulls (image layers were still present on the
  target), so it is no longer the manuscript's measured reference; it has no decomposition
  cells. Legacy mode writes results/measured_comparison_legacy.csv, RESULTS_legacy.md and
  measured_comparison_legacy.{png,svg} so the default outputs are left untouched.

Outputs (default mode):
  results/measured_comparison.csv   12 nested + 16 decomposition cells
  RESULTS.md                        both tables, both MAEs, solver validation block
  measured_comparison.{png,svg}     diagnostic bars (publication figure: publication_figures.py)
"""
import argparse
import csv
import json
from pathlib import Path

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
E7_SUMMARY = ROOT / 'data/srn_3090_e7/summary/E7_combined_summary.csv'
LEGACY_SUMMARY = ROOT / 'data/srn_3090_rerun/summary/E5_correlated_failure_summary.csv'

# measured table -> model scenario; None means "nested, keyed by CF size".
TABLE_TO_SCENARIO = {'E5v2': None, 'cache_only': 'S14', 'registry_only': 'S15',
                     'mirror_only': 'S16', 'both_registries': 'S156'}
NESTED = ('CF1', 'CF3', 'CF5')
DECOMP = ('S14', 'S15', 'S16', 'S156')
DECOMP_DESC = {'S14': 'S14 = {VM1,VM2,VM3,VM4} 장애(cached 백업 전멸, primary 생존) ↔ 실측 `cache_only`',
               'S15': 'S15 = {VM1,VM5} 장애(primary registry 소실, 백업 생존) ↔ 실측 `registry_only`',
               'S16': 'S16 = {VM1,VM6} 장애(mirror registry와 spare가 함께 소실, primary·cached 백업 생존) ↔ 실측 `mirror_only`',
               'S156': 'S156 = {VM1,VM5,VM6} 장애(양 레지스트리와 spare 소실, cached 백업 생존) ↔ 실측 `both_registries`'}
FIELDS = ['policy', 'cf', 'mercury_icoa', 'measured_icoa', 'signed_error', 'absolute_error', 'trials',
          'scenario', 'failed_nodes', 'model_path', 'measured_path', 'measured_table', 'measured_source',
          'success_fraction', 'measured_icoa_std', 'measured_rec_mean_s']
# measured controller route prefix implied by each model path (for the route-agreement count)
ROUTE_PREFIX = {'pull_primary': 'primary@', 'pull_mirror': 'mirror@', 'cached': 'local@', 'none': 'none'}

# dataviz reference palette: slot 1 (blue) = Mercury, slot 2 (orange) = measurement; ink tokens.
MERCURY, MEASURED = '#2a78d6', '#eb6834'
INK, INK2, MUTED, GRID, AXIS = '#0b0b0b', '#52514e', '#898781', '#e1e0d9', '#c3c2b7'


def load_e7(path):
    """{scenario: {policy: measured cell}} from the E7 combined summary."""
    out = {}
    for r in csv.DictReader(path.open()):
        if r['table'] not in TABLE_TO_SCENARIO:
            continue
        scenario = TABLE_TO_SCENARIO[r['table']] or f"CF{int(r['cf'])}"
        path_ = 'none' if not r['target'] else f"{r['source_img']}@{r['target'].replace('edge-vm-', 'VM')}"
        out.setdefault(scenario, {})[r['policy']] = dict(
            icoa=float(r['icoa_mean']), icoa_std=float(r['icoa_std']), n=int(r['n']),
            success=float(r['success']), table=r['table'], source=r['source'], path=path_,
            rec_mean=float(r['rec_mean']) if r['rec_mean'] else None)
    return out


def load_note_cells(path, table='E5v2_cf5_n30'):
    """Pooled-N cells quoted as a note only (not compared): {policy: (icoa, n)}."""
    return {r['policy']: (float(r['icoa_mean']), int(r['n'])) for r in csv.DictReader(path.open()) if r['table'] == table}


def load_legacy(path):
    out = {}
    for r in csv.DictReader(path.open()):
        scenario = f"CF{int(r['correlated_failure_size'])}"
        out.setdefault(scenario, {})[r['policy']] = dict(
            icoa=float(r['icoa_mean']), icoa_std=float(r['icoa_std']), n=int(r['trials']),
            success=float(r['success_rate']), table='E5_legacy_20260716', source='E5_rerun_20260716',
            path='', rec_mean=None)
    return out


def compare(pred, measured):
    rows = []
    for r in pred:
        cell = measured.get(r['scenario'], {}).get(r['policy'])
        if cell is None:
            continue
        v, obs = float(r['mercury_icoa']), cell['icoa']
        rows.append(dict(policy=r['policy'], cf=int(r['cf']), mercury_icoa=v, measured_icoa=obs,
                         signed_error=v - obs, absolute_error=abs(v - obs), trials=cell['n'],
                         scenario=r['scenario'], failed_nodes=r['failed_nodes'], model_path=r['path'],
                         measured_path=cell['path'], measured_table=cell['table'],
                         measured_source=cell['source'], success_fraction=cell['success'],
                         measured_icoa_std=cell['icoa_std'],
                         measured_rec_mean_s='' if cell['rec_mean'] is None else cell['rec_mean']))
    return rows


def mae(rows):
    return sum(r['absolute_error'] for r in rows) / len(rows) if rows else float('nan')


def succ(r):
    return f"{round(r['success_fraction'] * r['trials'])}/{r['trials']}"


def diagnostic_figure(rows, out_stem):
    panels = [s for s in (*NESTED, *DECOMP) if any(r['scenario'] == s for r in rows)]
    fig, axes = plt.subplots(1, len(panels), figsize=(2.1 * len(panels), 2.6), sharey=True)
    for ax, s in zip(np.atleast_1d(axes), panels):
        rs = [r for r in rows if r['scenario'] == s]
        x = np.arange(len(rs))
        ax.bar(x - .19, [r['mercury_icoa'] for r in rs], .36, color=MERCURY, label='Mercury SRN')
        ax.bar(x + .19, [r['measured_icoa'] for r in rs], .36, color=MEASURED, label='Six-VM measurement')
        for i, r in enumerate(rs):
            ax.text(i, max(r['mercury_icoa'], r['measured_icoa']) + .02, succ(r),
                    ha='center', va='bottom', fontsize=7, color=INK2)
        failed = rs[0]['failed_nodes'].replace('+', ',')
        ax.set_title(f"{s}\n{failed}", fontsize=8, color=INK2, linespacing=1.1)
        ax.set_xticks(x, [r['policy'] for r in rs])
        ax.set_ylim(0, .85)
        ax.spines[['top', 'right']].set_visible(False)
        ax.tick_params(labelsize=8, colors=INK2, length=2.5)
    np.atleast_1d(axes)[0].set_ylabel('Mean episode I-COA', fontsize=8, color=INK2)
    handles, labels = np.atleast_1d(axes)[0].get_legend_handles_labels()
    fig.legend(handles, labels, fontsize=7, frameon=False, loc='upper right', ncol=2, bbox_to_anchor=(.99, 1.0))
    fig.suptitle('Model vs stored measurement (no refitting); labels = restored/trials',
                 fontsize=8, color=INK2, x=.01, ha='left')
    fig.tight_layout(rect=(0, 0, 1, .93))
    for ext in ('png', 'svg'):
        fig.savefig(f'{out_stem}.{ext}', dpi=180)
    plt.close(fig)


def results_markdown(rows, measured_path, legacy, note_cells=None):
    nested = [r for r in rows if r['scenario'] in NESTED]
    decomp = [r for r in rows if r['scenario'] in DECOMP]
    worst = max(nested, key=lambda r: r['absolute_error'])
    rel = measured_path.relative_to(ROOT)
    params = json.loads((HERE / 'results/parameters.json').read_text())
    model_pull_s = params['ctrl'] + params['pull'] + params['start'] + params['health']
    model_cached_s = params['ctrl'] + params['start'] + params['health']
    text = ['# 실행 결과 및 실측 비교', '']
    if legacy:
        text += [f'실측 소스: `{rel}` (2026-07-16 재실행; "pull" trial이 no-op pull이었던 레거시 파일, 역사 기록용).']
    else:
        text += [f'실측 소스: `{rel}` (E7 캠페인, 2026-10-07/08; E5v2 = 수정된 E5 표, '
                 'cache_only/registry_only/mirror_only/both_registries = 분해 실험).']
    text += ['모델과 net은 변경하지 않았다(`results/parameters.json`, `results/comparison.csv` 그대로).',
             '이 비교는 저장된 측정 파일을 읽으며 물리 노드를 다시 실행하지 않는다. 재적합(refitting)도 하지 않았다.', '',
             '## 중첩 상관 장애 CF1/CF3/CF5 (P2–P5, 12셀)', '',
             f'MAE: **{mae(nested):.6f}** ({len(nested)}셀). '
             f'최대 절대 오차: {worst["policy"]} {worst["scenario"]} ({worst["signed_error"]:+.6f}).', '',
             '| 정책 | CF | 모델 경로 | Mercury | 실측 평균 | 실측 std | 복구/시행 | 오차(Model−실측) | 실측 소스 |',
             '|---|---:|---|---:|---:|---:|---:|---:|---|']
    text += [f"| {r['policy']} | {r['cf']} | {r['model_path']} | {r['mercury_icoa']:.6f} | {r['measured_icoa']:.6f} | "
             f"{r['measured_icoa_std']:.4f} | {succ(r)} | {r['signed_error']:+.6f} | {r['measured_source']} |"
             for r in nested]
    if note_cells:
        text += ['', '참고: baseline CF5 생존 정책을 N=30으로 합친 `E5v2_cf5_n30` 표는 '
                 + ', '.join(f'{p} {v:.3f} (n={n})' for p, (v, n) in sorted(note_cells.items()))
                 + '이다. 위 비교는 E5v2(셀당 10 trial) 그대로이며 N=30 값과의 차이는 '
                 + ', '.join(f"{p} {abs(v - next(r['measured_icoa'] for r in nested if r['policy'] == p and r['scenario'] == 'CF5')):.3f}"
                             for p, (v, n) in sorted(note_cells.items())) + '이다.']
    if decomp:
        worst_d = max(decomp, key=lambda r: r['absolute_error'])
        present = [s for s in DECOMP if any(r['scenario'] == s for r in decomp)]
        text += ['', f"## 비중첩 분해 시나리오 {'/'.join(present)} (P2–P5, {len(decomp)}셀)", '',
                 '; '.join(DECOMP_DESC[s] for s in present) + '.', '',
                 f'MAE: **{mae(decomp):.6f}** ({len(decomp)}셀). '
                 f'최대 절대 오차: {worst_d["policy"]} {worst_d["scenario"]} ({worst_d["signed_error"]:+.6f}).', '',
                 '| 정책 | 시나리오 | 장애 노드 | 모델 경로 | 실측 경로(source@target) | Mercury | 실측 평균 | 실측 std | 복구/시행 | 오차(Model−실측) |',
                 '|---|---|---|---|---|---:|---:|---:|---:|---:|']
        text += [f"| {r['policy']} | {r['scenario']} | {r['failed_nodes'].replace('+', ',')} | {r['model_path']} | "
                 f"{r['measured_path']} | {r['mercury_icoa']:.6f} | {r['measured_icoa']:.6f} | {r['measured_icoa_std']:.4f} | "
                 f"{succ(r)} | {r['signed_error']:+.6f} |" for r in decomp]
    if not legacy:
        zero = [r for r in rows if r['mercury_icoa'] == 0]
        pos = [r for r in rows if r['mercury_icoa'] > 0]
        names = lambda rs: ', '.join(f"{r['policy']} {r['scenario']}" for r in rs)
        zero_ok = all(r['success_fraction'] == 0 for r in zero)
        pos_ok = all(r['success_fraction'] == 1 for r in pos)
        route_mismatch = [r for r in pos if not r['measured_path'].startswith(ROUTE_PREFIX[r['model_path']])]
        mismatch_text = ', '.join(f"{r['policy']} {r['scenario']}: 모델 {r['model_path']}, 실측 {r['measured_path']}" for r in route_mismatch)
        pull_s = [r['measured_rec_mean_s'] for r in pos if r['model_path'] != 'cached' and r['measured_rec_mean_s'] != '']
        cached_s = [r['measured_rec_mean_s'] for r in pos if r['model_path'] == 'cached' and r['measured_rec_mean_s'] != '']
        worst_all = max(rows, key=lambda r: r['absolute_error'])
        big = sorted([r for r in rows if r['absolute_error'] >= 0.3], key=lambda r: -r['absolute_error'])
        text += ['', '## 해석', '',
                 f"- 경로 존재 여부는 {len(rows)}셀 모두 일치한다: 모델이 0인 {len(zero)}셀({names(zero)})은 "
                 f"{'모두 ' if zero_ok else '일부만 '}실측 0/10, 모델이 양수인 {len(pos)}셀은 {'모두 ' if pos_ok else '일부만 '}실측 복구 성공률 1.0이다.",
                 f"- 실측 컨트롤러의 경로도 모델 경로와 일치하며 예외는 {len(route_mismatch)}셀"
                 + (f"({mismatch_text})" if route_mismatch else '')
                 + '이다. b=1이므로 모델 수치는 primary/mirror 두 pull 경로에서 같다.',
                 f"- 양수 셀 {'전부' if all(r['signed_error'] > 0 for r in pos) else '대부분'}에서 모델이 실측보다 크다. "
                 f"pull 경로의 실측 평균 복구시간은 {min(pull_s):.1f}–{max(pull_s):.1f} s(모델 경로 평균 {model_pull_s:.1f} s)이고 "
                 f"cached 경로는 {min(cached_s):.1f}–{max(cached_s):.1f} s(모델 {model_cached_s:.1f} s)이다. "
                 '원시 타임스탬프(raw/*.json)에서 장애 감지→복구 시작 제어 시간은 CF1 primary 직행 1.3–1.9 s, CF3/S14 2.3–2.7 s, CF5 5.6–5.7 s, '
                 'primary registry 소실(S15) 6.7 s(cached 경로 포함), mirror 호스트 소실(S16) P2 3.9 s·P3–P5 6.1 s, '
                 '양 레지스트리 소실(S156) 9.4 s(cached 경로)로 장애 집합과 레지스트리 상태에 따라 증가하고, '
                 'health check 성공→service_restored 구간 10.1–10.5 s가 모든 복구 trial에 포함된다. '
                 '단일 제어 위상(8.62 s, a=0)과 b=1인 모델은 이 차이를 표현하지 않는다.',
                 f"- 최대 오차는 {worst_all['policy']} {worst_all['scenario']} ({worst_all['signed_error']:+.3f}, 모델 {worst_all['model_path']}, "
                 f"실측 {worst_all['measured_path']})이고, |오차| ≥ 0.3인 셀은 "
                 + ', '.join(f"{r['policy']} {r['scenario']} ({r['signed_error']:+.3f})" for r in big)
                 + '이다: mirror fallback 셀(P4/P5 CF5, P4 S15)과, 죽은 레지스트리 호스트 probe가 선행하는 셀(P4 S16의 primary pull, '
                 'S15·S156의 cached 경로)이다. 따라서 절대값 또는 실측 최상위 정책을 '
                 '정확하게 재현했다고 주장하지 않으며, 정책별 경로 유무와 그 순서 반전(P3↔P2가 S14/S15에서 서로 0, P4가 S156에서 0이 되는 것)을 검증 대상으로 둔다.',
                 '- CF1→CF3에서 실측 I-COA는 네 정책 모두 감소하지만(검색 지연 증가), 모델은 a=0이라 CF 크기에 따라 변하지 않는다.']
    text += ['', '## 솔버 구현 검증', '', '```json', (HERE / 'results/validation.json').read_text().strip(), '```', '']
    return '\n'.join(text)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('--legacy', action='store_true', help='use the 2026-07-16 rerun summary (history only)')
    ap.add_argument('--measured', type=Path, default=None, help='explicit E7-format summary CSV')
    a = ap.parse_args()
    pred = list(csv.DictReader((HERE / 'results/comparison.csv').open()))
    if a.legacy:
        measured_path, measured, suffix = LEGACY_SUMMARY, load_legacy(LEGACY_SUMMARY), '_legacy'
    else:
        measured_path = a.measured or E7_SUMMARY
        measured, suffix = load_e7(measured_path), ''
    rows = compare(pred, measured)
    with (HERE / f'results/measured_comparison{suffix}.csv').open('w', newline='') as f:
        w = csv.DictWriter(f, fieldnames=FIELDS)
        w.writeheader()
        w.writerows(rows)
    diagnostic_figure(rows, HERE / f'measured_comparison{suffix}')
    note_cells = None if a.legacy else load_note_cells(measured_path)
    (HERE / f'RESULTS{suffix}.md').write_text(results_markdown(rows, measured_path, a.legacy, note_cells))
    nested = [r for r in rows if r['scenario'] in NESTED]
    decomp = [r for r in rows if r['scenario'] in DECOMP]
    print(f'measured source: {measured_path.relative_to(ROOT)}')
    print(f'nested CF1/CF3/CF5: {len(nested)} cells, MAE={mae(nested):.6f}')
    if decomp:
        print(f"decomposition {'/'.join(DECOMP)}: {len(decomp)} cells, MAE={mae(decomp):.6f}")
    for r in rows:
        print(f"  {r['policy']} {r['scenario']:<4} model={r['mercury_icoa']:.4f} measured={r['measured_icoa']:.4f} "
              f"err={r['signed_error']:+.4f} restored={succ(r)}")


if __name__ == '__main__':
    main()
