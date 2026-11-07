#!/usr/bin/env python3
"""Event-by-event simulation of the v2 executable nets (results_v2/nets.json), independent of
phase-path lookup; checks every net against the Mercury reward in results_v2/solver_validation.csv
with the v1 criterion (|DES - Mercury| <= 6 SE + 2e-6). Same engine as des_validate.py."""
import csv, json, math, random, time
from pathlib import Path

HERE = Path(__file__).resolve().parent
OUT = HERE / 'results_v2'
N = 50000
SLA = 30.
rng = random.Random(20260912)
nets = json.loads((OUT / 'nets.json').read_text())
with (OUT / 'solver_validation.csv').open() as f:
    ref = {r['name']: float(r['mercury_icoa']) for r in csv.DictReader(f)}
rows = []
started = time.time()
for net in nets:
    names = list(net['places'])
    ix = {p: i for i, p in enumerate(names)}
    transitions = [(t['name'], t['kind'] == 'immediate', t.get('priority', 0), t.get('delay', 0),
                    [ix[p] for p in t['inputs']], [ix[p] for p in t['outputs']], [ix[p] for p in t.get('inhibitors', [])])
                   for t in net['transitions']]
    total = total2 = success = 0
    for trial in range(N):
        marking = list(net['places'].values())
        clock = 0.
        for step in range(20):
            if marking[ix['ready']]:
                reward = max(0, 1 - clock / SLA)
                success += 1
                break
            if marking[ix['blocked']] or clock >= SLA:
                reward = 0.
                break
            enabled = [t for t in transitions if all(marking[i] for i in t[4]) and not any(marking[i] for i in t[6])]
            immediate = [t for t in enabled if t[1]]
            if immediate:
                highest = max(t[2] for t in immediate)
                choices = [t for t in immediate if t[2] == highest]
                assert len(choices) == 1, 'Unexpected immediate conflict'
                chosen = choices[0]
            else:
                assert enabled, 'Unexpected deadlock'
                dt, _, chosen = min((rng.expovariate(1 / t[3]), j, t) for j, t in enumerate(enabled))
                clock += dt
                if clock >= SLA:
                    reward = 0.
                    break
            for i in chosen[4]:
                marking[i] -= 1
            for i in chosen[5]:
                marking[i] += 1
        else:
            raise AssertionError('Unbounded episode')
        total += reward
        total2 += reward * reward
    mean = total / N
    variance = max(0, (total2 - N * mean * mean) / (N - 1))
    se = math.sqrt(variance / N)
    exact = ref[net['name']]
    assert abs(mean - exact) <= 6 * se + 2e-6, (net['name'], mean, exact, se)
    rows.append(dict(name=net['name'], controller=net['controller'], variant=net['variant'], policy=f"P{net['policy']}",
                     scenario=net['scenario'], cf=net['cf'], trials=N, des_icoa=mean, standard_error=se,
                     ci95_low=max(0, mean - 1.96 * se), ci95_high=min(1, mean + 1.96 * se),
                     mercury_icoa=exact, absolute_error=abs(mean - exact), sla_success_rate=success / N))
    print(net['name'], f'DES={mean:.6f}, Mercury={exact:.6f}', flush=True)
with (OUT / 'des_comparison.csv').open('w', newline='') as f:
    w = csv.DictWriter(f, fieldnames=list(rows[0]))
    w.writeheader()
    w.writerows(rows)
(OUT / 'des_validation.json').write_text(json.dumps(dict(
    trials_per_case=N, cases=len(rows), seed=20260912,
    max_absolute_error=max(r['absolute_error'] for r in rows),
    max_standardized_error=max((r['absolute_error'] / r['standard_error'] if r['standard_error'] else 0) for r in rows),
    all_checks_passed=True, seconds=time.time() - started), indent=2) + '\n')
print((OUT / 'des_validation.json').read_text())
