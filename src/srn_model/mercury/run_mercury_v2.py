#!/usr/bin/env python3
"""Model v2: probe phase t_c before routing + address-failover phase t_v after the health check.

v1 (run_mercury.py -> results/) is left untouched; this script writes results_v2/.

Net v2 (per controller):  P_C -t_c-> P_D -{j_*}-> (P_P -t_p-> | P_M -t_m-> | direct) P_I
                          -t_s-> P_R -t_h-> P_W -t_v-> P_H         (P_F = blocked, no path)
Routing, resources, inhibitors and priorities are taken verbatim from run_mercury.net().

Calibration protocol (out of sample): every timed mean is estimated ONLY from the CF1 cells
(policies P2-P5) of one controller in data/srn_3090_e7/summary/phase_breakdown.csv:
  t_v = mean failover, t_c = mean probe, t_s = mean start, t_h = mean health over the 4 CF1 cells;
  t_p = mean pull over the two CF1 cells that pulled (P2, P4); t_m = t_p (b = 1).
CF3, CF5, S14, S15, S16, S156 are then predicted with these CF1 means. The "per-CF probe" variant
(diagnostic, NOT out of sample for the probe) replaces t_c by the mean probe of the measured
cells of the scenario being predicted.

Every net is solved with Mercury 6.2 on its fixed 0.1 s grid and verified against an
independent CTMC (matrix exponential), a coarser quadrature and Monte Carlo with v1 tolerances.
"""
import argparse, copy, csv, hashlib, json, os, subprocess, sys
from pathlib import Path
import numpy as np
from scipy.integrate import quad, simpson

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from run_mercury import (NESTED, EXTRA, scenario, net as net_v1, reference_means as reference_means_v1,
                         serialize, cdf, calibration as calibration_v1)

ROOT = HERE.parents[2]
PHASES = ROOT / 'data/srn_3090_e7/summary/phase_breakdown.csv'
MEASURED = ROOT / 'data/srn_3090_e7/summary/E7_combined_summary.csv'
RAW = ROOT / 'data/srn_3090_e7/raw'
REDO = RAW / 'E8_domain_aware_cf5redo'
REDO_SOURCE = 'E8_domain_aware_cf5redo'
V1_RESULTS = HERE / 'results/comparison.csv'
SLA = 30.0
CONTROLLERS = ('baseline', 'domain-aware')
PREFIX = {'baseline': 'B', 'domain-aware': 'D'}
CAL_POLICIES = ('P2', 'P3', 'P4', 'P5')
PULL_POLICIES = ('P2', 'P4')          # CF1 cells whose controller pulled the image
MEASURED_TABLES = {'baseline': {'E5v2': None, 'cache_only': 'S14', 'registry_only': 'S15',
                                'mirror_only': 'S16', 'both_registries': 'S156'},
                   'domain-aware': {'E8': None}}
DECOMP = tuple(EXTRA)                                   # S14, S15, S16, S156 (run_mercury.EXTRA order)
MEASURED_SCENARIOS = {'baseline': ('CF1', 'CF3', 'CF5', *DECOMP), 'domain-aware': ('CF1', 'CF3', 'CF5')}
DECOMP_RAW = {'S14': 'E7_cache_loss_only', 'S15': 'E7_registry_loss_only',
              'S16': 'E7_mirror_loss_only', 'S156': 'E7_both_registries_loss'}
assert set(DECOMP_RAW) == set(DECOMP) == set(MEASURED_TABLES['baseline'].values()) - {None}
FLOW_V2 = ('control', 'decision', 'pullPrimary', 'pullMirror', 'imageReady', 'running', 'healthy', 'ready', 'blocked')
NOTATION_V2 = {'healthy': 'P_W', 'failoverDone': 't_v'}   # additions to paper_notation.json


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def phase_rows():
    return list(csv.DictReader(PHASES.open()))


def calibrate_cf1(controller, rows, mirror_scale=1.0):
    """CF1-only calibration of one controller. Every number used is kept in `cells`."""
    cf1 = {r['policy']: r for r in rows if r['controller'] == controller and r['cf'] == '1' and r['policy'] in CAL_POLICIES}
    assert sorted(cf1) == sorted(CAL_POLICIES), (controller, sorted(cf1))
    mean = lambda key, pols: float(np.mean([float(cf1[p][key]) for p in pols]))
    return dict(controller=controller, variant='cf1cal',
                probe=mean('probe', CAL_POLICIES), pull=mean('pull', PULL_POLICIES),
                start=mean('start', CAL_POLICIES), health=mean('health', CAL_POLICIES),
                failover=mean('failover', CAL_POLICIES), mirror_scale=mirror_scale,
                detect_not_modelled=mean('detect', CAL_POLICIES),
                cells={p: {k: float(cf1[p][k]) for k in ('detect', 'probe', 'pull', 'start', 'health', 'failover')} for p in CAL_POLICIES},
                pull_cells=list(PULL_POLICIES), trials_per_cell={p: int(cf1[p]['n']) for p in CAL_POLICIES},
                detect_probe_trials_per_cell={p: int(cf1[p]['n_detect_probe']) for p in CAL_POLICIES},
                source=str(PHASES.relative_to(ROOT)))


def raw_probe(exp_dir):
    """Mean probe (T_recovery_started - T_failure_detected, restored trials) per policy cell,
    then the unweighted mean over cells. Same definition as build_e7_summary.phases()."""
    cells = {}
    for f in sorted(Path(exp_dir).glob('*_r??.json')):
        r = json.loads(f.read_text())
        if r['outcome'] != 'restored':
            continue
        t = r['timestamps']
        if not t['T_failure_injected'] <= t['T_failure_detected'] <= t['T_recovery_started']:
            continue
        cells.setdefault(r['policy'], []).append(t['T_recovery_started'] - t['T_failure_detected'])
    per_cell = {p: float(np.mean(v)) for p, v in sorted(cells.items())}
    return dict(probe=float(np.mean(list(per_cell.values()))), cells=len(per_cell), per_cell=per_cell,
                source=str(Path(exp_dir).relative_to(ROOT)))


def probe_by_scenario(controller, rows):
    """Diagnostic 'per-CF probe' means for the measured non-CF1 scenarios of one controller."""
    out = {}
    for cf in ('3', '5'):
        cells = {r['policy']: float(r['probe']) for r in rows if r['controller'] == controller and r['cf'] == cf and r['probe'] != ''}
        if cells:
            out[f'CF{cf}'] = dict(probe=float(np.mean(list(cells.values()))), cells=len(cells), per_cell=cells,
                                  source=str(PHASES.relative_to(ROOT)))
    if controller == 'baseline':
        for scen, exp in DECOMP_RAW.items():
            out[scen] = raw_probe(RAW / exp)
    return out


def v1_view(c):
    """Parameter dict in run_mercury's vocabulary (the probe is the only phase before routing)."""
    return dict(ctrl=c['probe'], search_per_failure=0., pull=c['pull'], mirror_scale=c['mirror_scale'],
                start=c['start'], health=c['health'])


def net_v2(policy, scen, c, prefix):
    """v1 net with healthDone redirected to the new place `healthy` and t_v appended."""
    base = net_v1(policy, scen, v1_view(c))
    places = {}
    for p, v in base['places'].items():
        places[p] = v
        if p == 'running':
            places['healthy'] = 0
    ts = copy.deepcopy(base['transitions'])
    for t in ts:
        if t['name'] == 'healthDone':
            assert t['outputs'] == ['ready']
            t['outputs'] = ['healthy']
    ts.append(dict(name='failoverDone', kind='timed', inputs=['healthy'], outputs=['ready'], delay=c['failover']))
    return dict(name=f"{prefix}P{policy}{base['scenario']}", controller=c['controller'], variant=c['variant'],
                policy=policy, scenario=base['scenario'], cf=base['cf'], failed=base['failed'],
                places=places, transitions=ts)


def reference_means_v2(policy, scen, c):
    means, path = reference_means_v1(policy, scen, v1_view(c))
    return (None if means is None else means + [c['failover']]), path


def verify_net(n):
    flow = set(FLOW_V2)
    for t in n['transitions']:
        assert all(p in n['places'] for p in t['inputs'] + t['outputs'] + t.get('inhibitors', []))
        assert sum(p in flow for p in t['inputs']) == sum(p in flow for p in t['outputs']) == 1
        for p in n['places'].keys() - flow:
            assert t['inputs'].count(p) == t['outputs'].count(p)
        if t['kind'] == 'timed':
            assert t['delay'] > 0
    assert n['places']['healthy'] == 0
    assert [t['name'] for t in n['transitions'] if t['name'] == 'failoverDone'] == ['failoverDone']


def reward(means):
    """E[Y] = (1/S) int_0^S F_Z(t) dt from the CTMC (independent of Mercury)."""
    if means is None:
        return 0.
    return quad(lambda t: cdf(t, means), 0, SLA, epsabs=1e-11)[0] / SLA


def load_measured(controller):
    """{(scenario, policy): cell} for one controller from the E7 combined summary."""
    tables = MEASURED_TABLES[controller]
    out = {}
    for r in csv.DictReader(MEASURED.open()):
        if r['table'] not in tables:
            continue
        scen = tables[r['table']] or f"CF{int(r['cf'])}"
        path = 'none' if not r['target'] else f"{r['source_img']}@{r['target'].replace('edge-vm-', 'VM')}"
        out[scen, r['policy']] = dict(icoa=float(r['icoa_mean']), icoa_std=float(r['icoa_std']), n=int(r['n']),
                                      success=float(r['success']), source=r['source'], table=r['table'], path=path,
                                      rec_mean=float(r['rec_mean']) if r['rec_mean'] else None)
    return out


def pending(controller, scen, policy, cell):
    """E8 CF5 survivor cells are invalid until the VM6 re-measurement is folded into the summary."""
    return controller == 'domain-aware' and scen == 'CF5' and policy in ('P4', 'P5') and cell['source'] != REDO_SOURCE


def group_of(controller, scen, policy, is_pending):
    if controller == 'baseline':
        return {'CF1': 'baseline_cf1_in_sample', 'CF3': 'baseline_nested_oos', 'CF5': 'baseline_nested_oos',
                **{s: 'baseline_decomposition' for s in DECOMP}}[scen]
    if scen == 'CF1':
        return 'domain_cf1_in_sample'
    if scen == 'CF3':
        return 'domain_cf3'
    if policy in ('P2', 'P3'):
        return 'domain_cf5_nopath'
    return 'domain_cf5_pending' if is_pending else 'domain_cf5'


GROUP_LABEL = {'baseline_cf1_in_sample': 'baseline CF1 (in-sample, 4셀)',
               'baseline_nested_oos': '(a) baseline 중첩 CF3/CF5 (out-of-sample, 8셀)',
               'baseline_decomposition': '(b) baseline 분해 S14/S15/S16/S156 (out-of-sample, 16셀)',
               'domain_cf1_in_sample': 'domain-aware CF1 (in-sample, 4셀)',
               'domain_cf3': '(c) domain-aware CF3 (out-of-sample, 4셀)',
               'domain_cf5': '(d) domain-aware CF5 P4/P5 (out-of-sample, 2셀, 재측정 N=30)',
               'domain_cf5_pending': 'domain-aware CF5 P4/P5 (재측정 대기, MAE 제외)',
               'domain_cf5_nopath': 'domain-aware CF5 P2/P3 (경로 없음, 정보용)'}


def mae(rows, key):
    return float(np.mean([r[key] for r in rows])) if rows else float('nan')


def reload_comparison(path):
    """comparison.csv rows with the types main() produced (for --markdown-only)."""
    floats = ('model_v1', 'model_v2_cf1cal', 'model_v2_percf', 'measured', 'measured_std', 'success_fraction',
              'err_v1', 'err_v2_cf1cal', 'err_v2_percf', 'abs_err_v1', 'abs_err_v2_cf1cal', 'abs_err_v2_percf',
              'v2_percf_probe_s', 'v2_cf1cal_deterministic_icoa')
    optional = ('v2_cf1cal_mean_recovery_s', 'measured_mean_recovery_s')
    rows = []
    with Path(path).open() as f:
        for r in csv.DictReader(f):
            for k in floats:
                r[k] = float(r[k])
            for k in optional:
                r[k] = float(r[k]) if r[k] != '' else ''
            r['cf'], r['trials'] = int(r['cf']), int(r['trials'])
            r['in_sample'], r['pending_remeasurement'] = r['in_sample'] == 'True', r['pending_remeasurement'] == 'True'
            rows.append(r)
    return rows


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('--java', default=os.environ.get('MERCURY_JAVA'))
    ap.add_argument('--jar', type=Path, default=ROOT / 'src/srn_model/tools/extracted/environment/Mercury6.2.jar')
    ap.add_argument('--mirror-scale', type=float, default=1.)
    ap.add_argument('--output', type=Path, default=HERE / 'results_v2')
    ap.add_argument('--samples', type=int, default=200000)
    ap.add_argument('--timeout', type=int, default=3600)
    ap.add_argument('--markdown-only', action='store_true',
                    help='rewrite RESULTS_V2.md from the saved results_v2 files without re-running Mercury')
    a = ap.parse_args()
    if a.mirror_scale <= 0 or a.samples < 2:
        ap.error('invalid parameters')
    if a.markdown_only:
        out = a.output.resolve()
        params = json.loads((out / 'parameters.json').read_text())
        summary = json.loads((out / 'validation.json').read_text())
        comp = reload_comparison(out / 'comparison.csv')
        (HERE / 'RESULTS_V2.md').write_text(results_markdown(comp, params['calibration'], params['per_cf_probe_diagnostic'], summary, params))
        print('rewrote', HERE / 'RESULTS_V2.md', 'from', out)
        return
    if not a.java:
        candidates = list((ROOT / 'src/srn_model/tools/extracted/java8').glob('*/Contents/Home/bin/java'))
        if not candidates:
            ap.error('set --java to a Java 8 executable')
        a.java = str(candidates[0])
    out = a.output.resolve()
    out.mkdir(parents=True, exist_ok=True)

    # ---- calibration (CF1 only) and diagnostic per-scenario probes -------------------------
    rows = phase_rows()
    cal = {ctrl: calibrate_cf1(ctrl, rows, a.mirror_scale) for ctrl in CONTROLLERS}
    percf = {ctrl: probe_by_scenario(ctrl, rows) for ctrl in CONTROLLERS}
    # The raw-JSON probe definition must reproduce phase_breakdown.csv (checked on the CF5 cells).
    chk = raw_probe(RAW / 'E7_cf5_spare_miss')['per_cell']
    for p in ('P4', 'P5'):
        csv_probe = next(float(r['probe']) for r in rows if r['controller'] == 'baseline' and r['cf'] == '5' and r['policy'] == p)
        assert abs(chk[p] - csv_probe) < 5e-4, (p, chk[p], csv_probe)
    if REDO.exists() and not any(r['source'] == REDO_SOURCE for r in csv.DictReader(MEASURED.open())):
        print(f'WARNING: {REDO.relative_to(ROOT)} exists but {MEASURED.name} does not use it; '
              're-run python3 src/server/build_e7_summary.py', file=sys.stderr)

    # ---- nets ------------------------------------------------------------------------------
    nets = []
    for ctrl in CONTROLLERS:
        c = cal[ctrl]
        nets += [net_v2(p, k, c, PREFIX[ctrl]) for p in range(1, 6) for k in NESTED]
        nets += [net_v2(p, k, c, PREFIX[ctrl]) for p in range(2, 6) for k in EXTRA]
        for scen, info in percf[ctrl].items():           # diagnostic variant, measured non-CF1 scenarios
            cx = dict(c, variant='percf', probe=info['probe'])
            nets += [net_v2(p, scen, cx, PREFIX[ctrl] + 'X') for p in range(2, 6)]
    for n in nets:
        verify_net(n)
    assert len({n['name'] for n in nets}) == len(nets)
    (out / 'nets.json').write_text(json.dumps(nets, indent=2) + '\n')
    params = dict(sla_seconds=SLA, calibration=cal, per_cf_probe_diagnostic=percf, notation_additions=NOTATION_V2,
                  redo_present=REDO.exists(), v1_parameters=calibration_v1('large', 0., 1.),
                  sources={str(x.relative_to(ROOT)): sha(x) for x in (PHASES, MEASURED)})
    (out / 'parameters.json').write_text(json.dumps(params, indent=2) + '\n')

    def means_of(n):
        c = dict(cal[n['controller']], variant=n['variant'])
        if n['variant'] == 'percf':
            c['probe'] = percf[n['controller']][n['scenario']]['probe']
        return reference_means_v2(n['policy'], n['scenario'], c)

    # ---- Mercury script: fixed 0.1 s grid for each distinct phase sequence, S for every net ----
    times = np.arange(1, 301, dtype=float) / 10
    representatives = {}
    for n in nets:
        means, _ = means_of(n)
        if means is not None:
            representatives.setdefault(tuple(means), n)
    script = 'evalTime=1.0;\n' + '\n\n'.join(serialize(n) for n in nets) + '\nmain {\n'

    def emit(n):
        return f' result = solve({n["name"]},restored);\n println("RESULT,{n["name"]},"..evalTime..","..result);\n'
    script += ' for evalTime in [' + ','.join(f'{t:.1f}' for t in times) + '] {\n'
    for n in representatives.values():
        script += emit(n)
    script += ' }\n evalTime=30.0;\n'
    for n in nets:
        if n not in representatives.values():
            script += emit(n)
    script += '}\n'
    model = out / 'image_aware_v2.mry'
    model.write_text(script)
    cmd = [a.java, '-Djava.awt.headless=true', '-Dsun.net.client.defaultConnectTimeout=1000',
           '-Dsun.net.client.defaultReadTimeout=1000', '-Xmx2048m', '-jar', str(a.jar.resolve()), '-cli', str(model)]
    (out / 'execution.json').write_text(json.dumps(dict(
        command=cmd, jar_sha256=sha(a.jar),
        java_version=subprocess.run([a.java, '-version'], capture_output=True, text=True).stderr), indent=2) + '\n')
    print(f'Executing Mercury: {len(nets)} SPNs at SLA; {len(representatives)} distinct phase curves on 0.1 s grid', flush=True)
    proc = subprocess.run(cmd, capture_output=True, text=True, timeout=a.timeout, cwd=out)
    (out / 'mercury_stdout.txt').write_text(proc.stdout)
    (out / 'mercury_stderr.txt').write_text(proc.stderr)
    if proc.returncode or any(s in proc.stdout + proc.stderr for s in ['Exception', 'NaN', 'Sintax error']):
        raise RuntimeError('Mercury failed: inspect raw logs')
    values = {}
    for line in proc.stdout.splitlines():
        if not line.startswith('RESULT,'):
            continue
        _, name, t, v = line.split(',')
        values[name, round(float(t), 9)] = float(v)
    assert len(values) == len(representatives) * len(times) + len(nets) - len(representatives)

    # ---- independent verification (same tolerances as v1) -----------------------------------
    solver_rows = []
    rng = np.random.default_rng(20260912)
    ts = np.r_[0., times]
    for n in nets:
        means, path = means_of(n)
        endpoint = values[n['name'], round(SLA, 9)]
        assert abs(endpoint - cdf(SLA, means)) < 2e-6, (n['name'], endpoint)
        if means:
            rep = representatives[tuple(means)]
            curve = np.array([0., *[values[rep['name'], round(float(t), 9)] for t in times]])
        else:
            curve = np.zeros(301)
        assert np.all(np.diff(curve) >= -1e-8) and curve.min() >= 0 and curve.max() <= 1
        mercury = float(simpson(curve, x=ts) / SLA)
        coarse = float(simpson(curve[::2], x=ts[::2]) / SLA)
        exact = reward(means)
        error = max(abs(v - cdf(t, means)) for t, v in zip(ts, curve))
        assert error < 2e-6, (n['name'], error)
        assert abs(mercury - exact) < 2e-6
        assert abs(mercury - coarse) < 2e-6
        draws = (np.maximum(0, 1 - rng.exponential(means, size=(a.samples, len(means))).sum(axis=1) / SLA)
                 if means else np.zeros(a.samples))
        mc = float(draws.mean())
        se = float(draws.std(ddof=1) / np.sqrt(a.samples))
        assert abs(mc - exact) <= 6 * se + 1e-10, (n['name'], mc, exact, se)
        solver_rows.append(dict(
            name=n['name'], controller=n['controller'], variant=n['variant'], policy=f"P{n['policy']}",
            scenario=n['scenario'], cf=n['cf'], failed_nodes='+'.join(f'VM{i}' for i in n['failed']), path=path,
            phase_means=' '.join(f'{m:.6f}' for m in means) if means else '', mean_recovery_s=sum(means) if means else '',
            mercury_icoa=mercury, ctmc_icoa=exact, sla_success_probability=endpoint, sla_miss_probability=1 - endpoint,
            mc_icoa=mc, mc_se=se, max_cdf_error=error, quadrature_difference=abs(mercury - coarse)))
    with (out / 'solver_validation.csv').open('w', newline='') as f:
        w = csv.DictWriter(f, fieldnames=list(solver_rows[0]))
        w.writeheader()
        w.writerows(solver_rows)
    summary = dict(cases=len(solver_rows), max_cdf_error=max(r['max_cdf_error'] for r in solver_rows),
                   max_reward_error=max(abs(r['mercury_icoa'] - r['ctmc_icoa']) for r in solver_rows),
                   quadrature_max_difference=max(r['quadrature_difference'] for r in solver_rows),
                   monte_carlo_samples_per_case=a.samples, all_checks_passed=True)
    (out / 'validation.json').write_text(json.dumps(summary, indent=2) + '\n')
    print(json.dumps(summary, indent=2))

    # ---- comparison with stored measurements (no refitting) ----------------------------------
    v1 = {(r['policy'], r['scenario']): r for r in csv.DictReader(V1_RESULTS.open())}
    model = {(r['controller'], r['variant'], r['policy'], r['scenario']): r for r in solver_rows}
    comp = []
    for ctrl in CONTROLLERS:
        measured = load_measured(ctrl)
        for scen in MEASURED_SCENARIOS[ctrl]:
            for pol in CAL_POLICIES:
                cell = measured.get((scen, pol))
                if cell is None:
                    continue
                m2 = model[ctrl, 'cf1cal', pol, scen]
                mx = model.get((ctrl, 'percf', pol, scen), m2)      # CF1: per-CF probe == CF1 probe
                v1r = v1[pol, scen]
                is_pending = pending(ctrl, scen, pol, cell)
                vals = dict(model_v1=float(v1r['mercury_icoa']), model_v2_cf1cal=m2['mercury_icoa'],
                            model_v2_percf=mx['mercury_icoa'], measured=cell['icoa'])
                row = dict(controller=ctrl, policy=pol, scenario=scen, cf=int(m2['cf']), failed_nodes=m2['failed_nodes'],
                           model_path=m2['path'], measured_path=cell['path'], **vals,
                           measured_std=cell['icoa_std'], trials=cell['n'], success_fraction=cell['success'],
                           measured_table=cell['table'], measured_source=cell['source'],
                           err_v1=vals['model_v1'] - cell['icoa'], err_v2_cf1cal=vals['model_v2_cf1cal'] - cell['icoa'],
                           err_v2_percf=vals['model_v2_percf'] - cell['icoa'])
                for k in ('v1', 'v2_cf1cal', 'v2_percf'):
                    row[f'abs_err_{k}'] = abs(row[f'err_{k}'])
                row.update(group=group_of(ctrl, scen, pol, is_pending), in_sample=scen == 'CF1',
                           pending_remeasurement=is_pending,
                           v2_percf_probe_s=percf[ctrl][scen]['probe'] if scen in percf[ctrl] else cal[ctrl]['probe'],
                           v2_cf1cal_mean_recovery_s=m2['mean_recovery_s'],
                           v2_cf1cal_deterministic_icoa=max(0., 1 - m2['mean_recovery_s'] / SLA) if m2['mean_recovery_s'] != '' else 0.,
                           measured_mean_recovery_s='' if cell['rec_mean'] is None else cell['rec_mean'])
                comp.append(row)
    with (out / 'comparison.csv').open('w', newline='') as f:
        w = csv.DictWriter(f, fieldnames=list(comp[0]))
        w.writeheader()
        w.writerows(comp)
    (HERE / 'RESULTS_V2.md').write_text(results_markdown(comp, cal, percf, summary, params))
    for g in GROUP_LABEL:
        rs = [r for r in comp if r['group'] == g]
        if rs:
            print(f"{GROUP_LABEL[g]}: n={len(rs)} MAE v1={mae(rs, 'abs_err_v1'):.6f} "
                  f"v2-cf1cal={mae(rs, 'abs_err_v2_cf1cal'):.6f} v2-percf={mae(rs, 'abs_err_v2_percf'):.6f}")
    for r in comp:
        print(f"  {r['controller']:<12} {r['policy']} {r['scenario']:<4} v1={r['model_v1']:.4f} v2={r['model_v2_cf1cal']:.4f} "
              f"percf={r['model_v2_percf']:.4f} measured={r['measured']:.4f} err_v2={r['err_v2_cf1cal']:+.4f}"
              + ('  [pending re-measurement]' if r['pending_remeasurement'] else ''))


def results_markdown(comp, cal, percf, summary, params):
    rel = lambda p: str(Path(p).relative_to(ROOT)) if Path(p).is_absolute() else p
    redo = params['redo_present']
    L = ['# 모델 v2 실행 결과 및 실측 비교 (probe + address-failover 위상 분리, CF1 단독 보정)', '',
         f'실측 소스: `{rel(MEASURED)}` (E5v2/cache_only/registry_only = baseline 컨트롤러, E8 = domain-aware 컨트롤러), '
         f'위상 평균: `{rel(PHASES)}` (`src/server/build_e7_summary.py`가 raw JSON에서 생성).',
         'v1(`run_mercury.py`, `results/`)은 변경하지 않았다. v2는 `run_mercury_v2.py`가 `results_v2/`에 생성한다. '
         '이 비교는 저장된 측정 파일만 읽으며 물리 노드를 다시 실행하지 않는다.', '',
         '## 1. net 구조 변경', '',
         '- v1: `control →t_c→ decision → (routing) → … → running →t_h→ ready`. 단일 제어 위상 t_c(8.619935 s)는 '
         '옛 E2 P3 총복구시간에서 start·health를 뺀 잔차였다.',
         '- v2: `control →t_c(probe)→ decision → (routing 동일) → … → running →t_h→ healthy(P_W) →t_v(address failover)→ ready(P_H)`. '
         'routing·자원·inhibitor·우선순위·pull·start·health 전이는 `run_mercury.net()`을 그대로 호출해 재사용하므로 v1과 동일하다.',
         '- 새 place `healthy`=P_W(컨테이너는 건강하지만 서비스 주소가 아직 옮겨지지 않음), 새 timed 전이 `failoverDone`=t_v. '
         '흡수 상태는 여전히 `ready`, `blocked`뿐이다. 성공 경로는 모두 P_W와 t_v를 지난다(단위 테스트 `test_model_v2.py`).',
         '- 보상은 v1과 같다: 에피소드 I-COA = (1/S)∫₀^S F_Z(t)dt, S=30 s, F_Z = `ready` 도달 CDF.', '',
         '## 2. 보정 프로토콜 (CF1 셀만 사용, out-of-sample 예측)', '',
         '각 컨트롤러의 모든 timed 평균은 그 컨트롤러의 **CF1 셀(P2–P5, 셀당 10 trial)** 위상 평균만으로 정한다. '
         '단, baseline P3의 비단조 감지 기록 1회는 detect/probe에서만 제외하여 이 두 평균은 9회 기준이다. '
         't_v = CF1 failover 평균, t_c = CF1 probe 평균, t_s = CF1 start 평균, t_h = CF1 health 평균(4셀 비가중 평균), '
         't_p = CF1에서 pull이 발생한 P2·P4 두 셀의 pull 평균, t_m = t_p (b = 1). '
         'CF3/CF5/S14/S15/S16/S156은 이 값으로 **예측**한다(재적합 없음). '
         f"실측 detect 구간(장애 주입→감지, CF1 평균 baseline {cal['baseline']['detect_not_modelled']:.3f} s / "
         f"domain-aware {cal['domain-aware']['detect_not_modelled']:.3f} s)은 모델 위상에 포함하지 않았다(아래 표의 참고열).", '']
    for ctrl in CONTROLLERS:
        c = cal[ctrl]
        L += [f'### {ctrl} 컨트롤러 CF1 셀 (`phase_breakdown.csv`, 단위 s)', '',
              '| CF1 셀 | detect(미모델) | probe → t_c | pull → t_p | start → t_s | health → t_h | failover → t_v |',
              '|---|---:|---:|---:|---:|---:|---:|']
        for p in CAL_POLICIES:
            k = c['cells'][p]
            pull = f"{k['pull']:.3f}" if p in PULL_POLICIES else f"({k['pull']:.3f}, cached: 제외)"
            L.append(f"| {p} CF1 | {k['detect']:.3f} | {k['probe']:.3f} | {pull} | {k['start']:.3f} | {k['health']:.3f} | {k['failover']:.3f} |")
        L += [f"| **모델 평균** | ({c['detect_not_modelled']:.4f}) | **{c['probe']:.4f}** | **{c['pull']:.4f}** (P2,P4) | "
              f"**{c['start']:.4f}** | **{c['health']:.4f}** | **{c['failover']:.4f}** |", '']
        cached = c['probe'] + c['start'] + c['health'] + c['failover']
        L += [f"경로별 평균 복구시간(모델, detect 제외): cached {cached:.3f} s, pull {cached + c['pull']:.3f} s "
              f"(primary·mirror 동일, b=1). CTMC rate = 1/평균.", '']
    L += ['### 진단용 "per-CF probe" 변형 (out-of-sample 아님)', '',
          '예측 대상 시나리오의 실측 셀에서 probe 평균을 가져와 t_c만 바꾼 변형이다. probe 외의 위상은 CF1 보정값 그대로다. '
          '중첩 CF3/CF5는 `phase_breakdown.csv`의 해당 CF 행(복구된 정책만) 평균, S14/S15/S16/S156은 raw JSON('
          + ', '.join(f'`{DECOMP_RAW[s]}`' for s in DECOMP) +
          ')에서 같은 정의(T_recovery_started − T_failure_detected, restored trial)로 계산한 정책별 평균의 평균이다. '
          '감지 시각이 injection–recovery_started 구간 밖이면 detect/probe 평균에서만 제외한다. '
          'Baseline CF1 P3와 domain-aware CF3 P2는 각각 10회 중 1회가 제외되어 9회이다. '
          'Figure 9는 별도 e8_phase_breakdown.csv에서 감지+probe+dispatch를 묶어 모든 복구 trial을 사용한다.', '',
          '| 컨트롤러 | 시나리오 | probe 평균 t_c (s) | 사용 셀 | 셀별 probe |', '|---|---|---:|---:|---|']
    for ctrl in CONTROLLERS:
        L.append(f"| {ctrl} | CF1 (보정값) | {cal[ctrl]['probe']:.4f} | 4 | "
                 + ', '.join(f"{p} {cal[ctrl]['cells'][p]['probe']:.3f}" for p in CAL_POLICIES) + ' |')
        for scen, info in percf[ctrl].items():
            note = ' (재측정 대기: VM6 Docker daemon 저하 run)' if ctrl == 'domain-aware' and scen == 'CF5' and not redo else ''
            L.append(f"| {ctrl} | {scen}{note} | {info['probe']:.4f} | {info['cells']} | "
                     + ', '.join(f'{p} {v:.3f}' for p, v in info['per_cell'].items()) + ' |')
    L += ['', '## 3. MAE 표 (Model − 실측, 절대오차 평균)', '',
          '| 셀 그룹 | n | v1 | v2 CF1 보정 | v2 per-CF probe (진단) |', '|---|---:|---:|---:|---:|']
    for g, label in GROUP_LABEL.items():
        rs = [r for r in comp if r['group'] == g]
        if not rs:
            continue
        if g == 'domain_cf5_pending':
            L.append(f'| {label} | {len(rs)} | — | — | — |')
        else:
            L.append(f"| {label} | {len(rs)} | {mae(rs, 'abs_err_v1'):.6f} | {mae(rs, 'abs_err_v2_cf1cal'):.6f} | {mae(rs, 'abs_err_v2_percf'):.6f} |")
    oos_b = [r for r in comp if r['group'] in ('baseline_nested_oos', 'baseline_decomposition')]
    oos_d = [r for r in comp if r['group'] in ('domain_cf3', 'domain_cf5')]
    oos = oos_b + oos_d
    L += [f"| baseline out-of-sample 합계 (a)+(b) | {len(oos_b)} | {mae(oos_b, 'abs_err_v1'):.6f} | {mae(oos_b, 'abs_err_v2_cf1cal'):.6f} | {mae(oos_b, 'abs_err_v2_percf'):.6f} |",
          f"| 전체 out-of-sample (a)+(b)+(c)+(d) | {len(oos)} | {mae(oos, 'abs_err_v1'):.6f} | {mae(oos, 'abs_err_v2_cf1cal'):.6f} | {mae(oos, 'abs_err_v2_percf'):.6f} |", '']
    if not redo:
        L += ['**domain-aware CF5 P4/P5는 MAE에서 제외했다.** 현재 `E7_combined_summary.csv`의 E8 CF5 P4/P5 셀은 VM6 Docker daemon이 저하된 run에서 '
              '나왔고(P5 CF5: 7/10 복구, 평균 41 s), 재측정이 진행 중이다. `data/srn_3090_e7/raw/E8_domain_aware_cf5redo/`가 생기면 '
              '`python3 src/server/build_e7_summary.py` 후 `run_mercury_v2.py`를 다시 실행하면 자동으로 반영된다.', '']
    else:
        L += ['domain-aware CF5 P4/P5는 재측정(`E8_domain_aware_cf5redo`, 셀당 30 trial) 값을 사용했으며 (d)로 MAE에 포함했다. '
              'baseline 중첩 CF3/CF5 (a)는 E5v2 표(셀당 10 trial)와 비교한다; 참고로 baseline CF5 생존 정책을 N=30으로 합친 '
              '`E5v2_cf5_n30` 표(P4 0.106, P5 0.082)는 E5v2 값(P4 0.078, P5 0.076)과 0.03 이내다.', '']
    L += ['### 셀 그룹별 부호 오차 (Model − 실측)', '',
          '| 셀 그룹 | v1 평균 부호오차 | v2 CF1 보정 평균 부호오차 | v2 per-CF 평균 부호오차 |', '|---|---:|---:|---:|']
    for g, label in GROUP_LABEL.items():
        rs = [r for r in comp if r['group'] == g and g != 'domain_cf5_pending']
        if rs:
            L.append(f"| {label} | {mae(rs, 'err_v1'):+.6f} | {mae(rs, 'err_v2_cf1cal'):+.6f} | {mae(rs, 'err_v2_percf'):+.6f} |")
    L += ['', '## 4. 셀별 비교', '',
          '| 컨트롤러 | 정책 | 시나리오 | 장애 노드 | 모델 경로 | 실측 경로 | v1 | v2 CF1보정 | v2 per-CF | 실측 평균 | 실측 std | 복구/시행 | 오차 v1 | 오차 v2 CF1보정 | 오차 v2 per-CF | v2 평균복구(s) | 실측 평균복구(s) | 비고 |',
          '|---|---|---|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|']
    for r in comp:
        note = 'in-sample' if r['in_sample'] else ''
        if r['pending_remeasurement']:
            note = '재측정 대기, MAE 제외'
        elif r['group'] == 'domain_cf5_nopath':
            note = '경로 없음'
        mr = f"{r['v2_cf1cal_mean_recovery_s']:.3f}" if r['v2_cf1cal_mean_recovery_s'] != '' else '—'
        rec = f"{r['measured_mean_recovery_s']:.3f}" if r['measured_mean_recovery_s'] != '' else '—'
        L.append(f"| {r['controller']} | {r['policy']} | {r['scenario']} | {r['failed_nodes'].replace('+', ',')} | {r['model_path']} | {r['measured_path']} | "
                 f"{r['model_v1']:.6f} | {r['model_v2_cf1cal']:.6f} | {r['model_v2_percf']:.6f} | {r['measured']:.6f} | {r['measured_std']:.4f} | "
                 f"{round(r['success_fraction'] * r['trials'])}/{r['trials']} | {r['err_v1']:+.6f} | {r['err_v2_cf1cal']:+.6f} | {r['err_v2_percf']:+.6f} | "
                 f"{mr} | {rec} | {note} |")
    L += ['', '## 5. 해석', ''] + interpretation(comp, cal, percf, redo)
    L += ['', '## 6. 솔버 구현 검증 (Mercury vs 독립 CTMC/적분/Monte Carlo, v1과 같은 허용오차)', '',
          f"net 수 {summary['cases']} = 컨트롤러 2 × {5 * 5 + 4 * len(EXTRA)} (CF1–CF5 × P1–P5 + {'/'.join(EXTRA)} × P2–P5) + 진단용 per-CF net "
          f"{summary['cases'] - 2 * (5 * 5 + 4 * len(EXTRA))}. 각 net의 SLA 시각 확률을 Mercury로 직접 계산했고, 서로 다른 위상열마다 0.1 s 격자 CDF를 "
          'Simpson 적분해 행렬지수 CTMC 적분(quad)·0.2 s 격자·지수분포 Monte Carlo(200,000회)와 대조했다.', '',
          '```json', json.dumps(summary, indent=2), '```', '',
          '파일: `results_v2/image_aware_v2.mry`, `nets.json`, `parameters.json`(사용한 모든 보정 수치와 입력 파일 sha256), '
          '`solver_validation.csv`(net별 Mercury/CTMC/MC), `comparison.csv`(실측 비교), `mercury_stdout.txt`, `execution.json`. '
          '그림: `figures/model_v2_measurement.{pdf,svg,png}` (`publication_figure_v2.py`).', '']
    return '\n'.join(L)


def interpretation(comp, cal, percf, redo):
    pick = lambda ctrl, pol, scen: next(r for r in comp if r['controller'] == ctrl and r['policy'] == pol and r['scenario'] == scen)
    oos_b = [r for r in comp if r['group'] in ('baseline_nested_oos', 'baseline_decomposition')]
    oos_d = [r for r in comp if r['group'] in ('domain_cf3', 'domain_cf5')]
    pos_b = [r for r in oos_b if r['measured'] > 0]
    worst = max([r for r in comp if not r['pending_remeasurement']], key=lambda r: r['abs_err_v2_cf1cal'])
    worst_x = max([r for r in comp if not r['pending_remeasurement']], key=lambda r: r['abs_err_v2_percf'])
    cb, cd = cal['baseline'], cal['domain-aware']
    mirror_cells = [r for r in comp if r['controller'] == 'baseline' and r['model_path'] == 'pull_mirror']
    zero_cells = [r for r in comp if r['measured'] == 0 and not r['pending_remeasurement']]
    det_gap = [r['model_v2_cf1cal'] - r['v2_cf1cal_deterministic_icoa'] for r in pos_b]
    mirror_errs = ', '.join(f"{r['scenario']} {r['policy']} {r['err_v2_cf1cal']:+.3f}" for r in mirror_cells)
    mirror_names = ', '.join(f"{r['policy']} {r['scenario']}" for r in mirror_cells)
    zero_names = ', '.join(('domain-aware ' if r['controller'] == 'domain-aware' else '') + f"{r['policy']} {r['scenario']}" for r in zero_cells)
    decomp = [r for r in oos_b if r['group'] == 'baseline_decomposition']
    dcf5 = [r for r in comp if r['group'] == 'domain_cf5']
    dcf3 = [r for r in comp if r['group'] == 'domain_cf3']
    delta_meas_cf3 = ', '.join(f"{p} {pick('domain-aware', p, 'CF3')['measured'] - pick('baseline', p, 'CF3')['measured']:+.3f}" for p in CAL_POLICIES)
    d_pull = pick('domain-aware', 'P2', 'CF3')['model_v2_cf1cal'] - pick('baseline', 'P2', 'CF3')['model_v2_cf1cal']
    d_cached = pick('domain-aware', 'P3', 'CF3')['model_v2_cf1cal'] - pick('baseline', 'P3', 'CF3')['model_v2_cf1cal']
    b = [
        f"- **구조 분리의 효과(baseline, out-of-sample)**: 중첩 CF3/CF5 8셀 MAE는 v1 {mae([r for r in oos_b if r['group']=='baseline_nested_oos'],'abs_err_v1'):.3f} → "
        f"v2 {mae([r for r in oos_b if r['group']=='baseline_nested_oos'],'abs_err_v2_cf1cal'):.3f}, 분해 {'/'.join(DECOMP)} {len(decomp)}셀은 "
        f"{mae(decomp,'abs_err_v1'):.3f} → {mae(decomp,'abs_err_v2_cf1cal'):.3f}이다. "
        f"CF1 셀만으로 정한 위상 평균(t_c {cb['probe']:.2f} s, t_p {cb['pull']:.2f} s, t_v {cb['failover']:.2f} s)으로 다른 장애 집합을 예측한 결과이며 재적합이 아니다.",
        f"- **컨트롤러 간 차이가 모델에 들어온다(v1은 불가능)**: domain-aware는 failover t_v {cd['failover']:.2f} s(baseline {cb['failover']:.2f} s), "
        f"probe t_c {cd['probe']:.2f} s(baseline {cb['probe']:.2f} s)로 보정된다. 같은 셀의 실측 I-COA 차이(domain-aware − baseline)는 "
        f"CF3에서 {delta_meas_cf3}이고 v2는 pull 경로 {d_pull:+.3f}, cached 경로 {d_cached:+.3f}로 그 부호와 크기를 재현한다; v1은 두 컨트롤러에 같은 값을 주므로 차이가 0이다. "
        f"다만 domain-aware CF3 4셀의 MAE는 v1 {mae(dcf3,'abs_err_v1'):.3f}, v2 {mae(dcf3,'abs_err_v2_cf1cal'):.3f}로 v2가 더 크다. "
        f"v1의 이 수치는 우연한 상쇄다: 단일 모수 집합인 v1은 baseline CF3를 {mae([r for r in comp if r['controller']=='baseline' and r['scenario']=='CF3'],'err_v1'):+.3f} 과대평가하면서 "
        f"domain-aware CF3를 {mae(dcf3,'err_v1'):+.3f} 과소평가하고(부호 반전), v2는 두 컨트롤러 모두 같은 방향(+)의 잔차를 남긴다"
        f"(domain-aware CF1 in-sample MAE {mae([r for r in comp if r['group']=='domain_cf1_in_sample'],'abs_err_v2_cf1cal'):.3f} → CF3 {mae(dcf3,'abs_err_v2_cf1cal'):.3f}; "
        f"probe가 CF1 {cd['probe']:.2f} s → CF3 {percf['domain-aware']['CF3']['probe']:.2f} s로 늘어난 몫이 대부분이며 per-CF probe 변형에서는 {mae(dcf3,'abs_err_v2_percf'):.3f}).",
        f"- **경로 유무는 v1과 같이 모두 일치**: 실측 0/10인 {len(zero_cells)}셀({zero_names})은 모델도 0이고, "
        f"모델이 양수인 {len([r for r in comp if r['model_v2_cf1cal'] > 0])}셀은 모두 실측 복구 성공률 1.0이다. "
        "routing을 v1에서 그대로 재사용했으므로 정책 순서 반전(P3↔P2가 S14/S15에서 서로 0, P4가 S156에서 0)도 그대로 재현된다.",
        f"- **가장 큰 잔여 오차**: v2 CF1 보정에서 {worst['controller']} {worst['policy']} {worst['scenario']} ({worst['err_v2_cf1cal']:+.3f}; "
        f"모델 경로 {worst['model_path']}, 실측 {worst['measured_path']}). "
        + (f"mirror fallback 셀({mirror_names})의 오차는 {mirror_errs}로 v1(약 +0.34)보다 줄었지만 여전히 양수다. "
           if mirror_cells else '')
        + f"실측 CF5 probe는 {percf['baseline']['CF5']['probe']:.2f} s, S15 probe는 {percf['baseline']['S15']['probe']:.2f} s, "
          f"S156 probe는 {percf['baseline']['S156']['probe']:.2f} s로 CF1 평균 {cb['probe']:.2f} s보다 길고, "
          "이 장애 집합 의존 probe 증가(죽은 호스트의 레지스트리 probe·주소 해제 시도)는 CF1 보정 모델에 없다.",
        f"- **probe 증가가 설명하는 몫(진단)**: 예측 셀의 실측 probe를 t_c에 넣으면 baseline out-of-sample {len(oos_b)}셀 MAE는 "
        f"{mae(oos_b,'abs_err_v2_cf1cal'):.3f} → {mae(oos_b,'abs_err_v2_percf'):.3f}, domain-aware CF3는 "
        f"{mae([r for r in oos_d if r['group']=='domain_cf3'],'abs_err_v2_cf1cal'):.3f} → {mae([r for r in oos_d if r['group']=='domain_cf3'],'abs_err_v2_percf'):.3f}이다. "
        f"남는 최대 오차는 {worst_x['controller']} {worst_x['policy']} {worst_x['scenario']} ({worst_x['err_v2_percf']:+.3f})이다. 이 변형은 probe에 대해 out-of-sample이 아니므로 예측 정확도 주장에 쓰지 않는다.",
        f"- **잔여 편향의 방향과 원인**: baseline out-of-sample 양수 셀 {len(pos_b)}개 모두에서 v2가 실측보다 크다(평균 부호오차 {mae(pos_b,'err_v2_cf1cal'):+.3f}). "
        f"위상 평균이 같아도 지수분포 가정은 복구시간 분산을 크게 만들고 max(0, 1−Z/S)의 볼록성 때문에 E[Y]가 1−E[Z]/S보다 커진다: "
        f"이 셀들에서 모델 E[Y]와 1−Σm/S의 차이는 {min(det_gap):.3f}–{max(det_gap):.3f}이다. 실측 복구시간 std는 18셀 중 17셀에서 1.2 s 미만(P3 CF3만 3.35 s, CV 0.19)으로 결정적에 가깝다. "
        f"또한 모델이 생략한 detect 구간 약 {cb['detect_not_modelled']:.2f} s는 I-COA로 약 {cb['detect_not_modelled']/SLA:.3f}의 상향 편향을 만든다.",
        f"- **in-sample(CF1)도 완벽하지 않다**: baseline CF1 4셀 MAE {mae([r for r in comp if r['group']=='baseline_cf1_in_sample'],'abs_err_v2_cf1cal'):.3f}, "
        f"domain-aware CF1 {mae([r for r in comp if r['group']=='domain_cf1_in_sample'],'abs_err_v2_cf1cal'):.3f}. "
        f"보정이 정책 평균 위상(예: baseline CF1 probe는 P3 {cb['cells']['P3']['probe']:.2f} s와 나머지 1.3–1.9 s의 평균 {cb['probe']:.2f} s)을 쓰기 때문에 정책별 I-COA 차이(특히 P3 vs P5의 cached 경로)는 재현하지 못한다. "
        "정책별 probe를 따로 두면 맞겠지만 그만큼 자유 모수가 늘어 out-of-sample 성격이 약해진다.",
    ]
    if not redo:
        b.append("- **domain-aware CF5 P4/P5는 결론에서 제외**: 현재 저장된 E8 CF5 셀은 VM6 Docker daemon 저하 run이며 재측정이 끝나면 "
                 f"같은 CF1 보정값(모델 예측 P4/P5 CF5 = {pick('domain-aware','P4','CF5')['model_v2_cf1cal']:.3f})과 비교한다.")
    elif dcf5:
        cells = ', '.join(f"{r['policy']} 실측 {r['measured']:.3f} ({round(r['success_fraction'] * r['trials'])}/{r['trials']}), "
                          f"v1 {r['err_v1']:+.3f}, v2 {r['err_v2_cf1cal']:+.3f}, per-CF {r['err_v2_percf']:+.3f}" for r in dcf5)
        b.append(f"- **domain-aware CF5 P4/P5 (재측정 N=30, out-of-sample)**: 모델 경로 pull_mirror(spare VM6), 실측 mirror@VM6. "
                 f"v2 CF1 보정 예측 {dcf5[0]['model_v2_cf1cal']:.3f}에 대해 {cells}. MAE v1 {mae(dcf5,'abs_err_v1'):.3f}, "
                 f"v2 {mae(dcf5,'abs_err_v2_cf1cal'):.3f}, per-CF {mae(dcf5,'abs_err_v2_percf'):.3f}. "
                 f"domain-aware 컨트롤러는 CF5에서도 복구를 유지하고(baseline P4/P5 실측 I-COA "
                 f"{pick('baseline','P4','CF5')['measured']:.3f}/{pick('baseline','P5','CF5')['measured']:.3f}), v2는 두 컨트롤러의 CF5 차이"
                 f"(실측 P4 {pick('domain-aware','P4','CF5')['measured'] - pick('baseline','P4','CF5')['measured']:+.3f}, "
                 f"모델 {pick('domain-aware','P4','CF5')['model_v2_cf1cal'] - pick('baseline','P4','CF5')['model_v2_cf1cal']:+.3f})를 같은 부호로 재현한다; "
                 "v1은 두 컨트롤러에 같은 값을 준다.")
    new = [r for r in decomp if r['scenario'] in ('S16', 'S156')]
    if new:
        worst_new = max(new, key=lambda r: r['abs_err_v2_cf1cal'])
        b.append(f"- **S16/S156 (mirror 호스트 소실, 양 레지스트리 소실)**: S16 {{VM1,VM6}}에서는 primary pull(P2/P4)과 cached(P3/P5) 경로가 모두 남고 "
                 f"S156 {{VM1,VM5,VM6}}에서는 cached 경로만 남는다(P2/P4 = 0, 실측 0/10). 8셀 MAE v1 {mae(new,'abs_err_v1'):.3f}, v2 {mae(new,'abs_err_v2_cf1cal'):.3f}, "
                 f"per-CF {mae(new,'abs_err_v2_percf'):.3f}; 최대 오차 {worst_new['policy']} {worst_new['scenario']} ({worst_new['err_v2_cf1cal']:+.3f}, "
                 f"실측 평균복구 {worst_new['measured_mean_recovery_s']:.1f} s vs 모델 {worst_new['v2_cf1cal_mean_recovery_s']:.1f} s). "
                 f"S156의 cached 복구는 CF1보다 느리다(실측 probe {percf['baseline']['S156']['probe']:.2f} s, S16 {percf['baseline']['S16']['probe']:.2f} s: "
                 "죽은 레지스트리 호스트에 대한 probe가 cached 경로에도 선행한다).")
    return b


if __name__ == '__main__':
    main()
