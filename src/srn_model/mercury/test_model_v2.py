"""Model v2 checks: reachability, P_W/t_v on every successful path, v1 limit, calibration numbers."""
import csv
import unittest
from pathlib import Path

from test_model import explore
from run_mercury import NESTED, EXTRA, net as net_v1, reference_means as reference_means_v1, calibration as calibration_v1
from run_mercury_v2 import (CONTROLLERS, PREFIX, CAL_POLICIES, PULL_POLICIES, RAW, SLA, phase_rows, calibrate_cf1,
                            probe_by_scenario, raw_probe, net_v2, reference_means_v2, verify_net, reward, v1_view)

HERE = Path(__file__).resolve().parent
ROWS = phase_rows()
CAL = {ctrl: calibrate_cf1(ctrl, ROWS) for ctrl in CONTROLLERS}
SCENARIOS = {**{k: range(1, 6) for k in NESTED}, **{k: range(2, 6) for k in EXTRA}}


def replay(n, path):
    """Markings visited along a transition sequence, starting from the initial marking."""
    m = dict(n['places'])
    visited = [dict(m)]
    for t in path:
        for p in t['inputs']:
            m[p] -= 1
        for p in t['outputs']:
            m[p] += 1
        visited.append(dict(m))
    return visited


class ModelV2Test(unittest.TestCase):
    def test_reachability_both_controllers(self):
        for ctrl in CONTROLLERS:
            c = CAL[ctrl]
            for k, policies in SCENARIOS.items():
                for p in policies:
                    with self.subTest(controller=ctrl, policy=p, scenario=k):
                        n = net_v2(p, k, c, PREFIX[ctrl])
                        verify_net(n)
                        ends = explore(n)
                        self.assertEqual(len(ends), 1)
                        marking, path = ends[0]
                        means, _ = reference_means_v2(p, k, c)
                        self.assertEqual(marking['ready'], int(means is not None))
                        self.assertEqual(marking['blocked'], int(means is None))
                        self.assertEqual(marking['healthy'], 0)
                        if means:
                            self.assertEqual([t['delay'] for t in path if t['kind'] == 'timed'], means)

    def test_every_successful_path_traverses_healthy_and_failover(self):
        for ctrl in CONTROLLERS:
            c = CAL[ctrl]
            for k, policies in SCENARIOS.items():
                for p in policies:
                    n = net_v2(p, k, c, PREFIX[ctrl])
                    marking, path = explore(n)[0]
                    names = [t['name'] for t in path]
                    if marking['ready']:
                        # ... -> healthDone -> failoverDone is the tail of every successful firing sequence,
                        # and the marking between them holds the token in P_W = healthy.
                        self.assertEqual(names[-2:], ['healthDone', 'failoverDone'], (ctrl, p, k))
                        self.assertEqual(path[-1]['delay'], c['failover'])
                        before_failover = replay(n, path)[-2]
                        self.assertEqual(before_failover['healthy'], 1)
                        self.assertEqual(before_failover['ready'], 0)
                    else:
                        self.assertNotIn('failoverDone', names)
                        self.assertNotIn('healthDone', names)

    def test_routing_identical_to_v1(self):
        for ctrl in CONTROLLERS:
            c = CAL[ctrl]
            for k, policies in SCENARIOS.items():
                for p in policies:
                    v2 = net_v2(p, k, c, PREFIX[ctrl])
                    v1 = net_v1(p, k, v1_view(c))
                    imm = lambda n: [t for t in n['transitions'] if t['kind'] == 'immediate']
                    self.assertEqual(imm(v2), imm(v1))
                    places_v2 = {q: v for q, v in v2['places'].items() if q != 'healthy'}
                    self.assertEqual(places_v2, v1['places'])
                    self.assertEqual(len(v2['transitions']), len(v1['transitions']) + 1)
                    _, path_v2 = reference_means_v2(p, k, c)
                    _, path_v1 = reference_means_v1(p, k, v1_view(c))
                    self.assertEqual(path_v2, path_v1)

    def test_v1_reward_recovered_in_limit(self):
        """t_v -> 0 and t_c = 8.619935 (v1 residual) reproduce the v1 CTMC rewards."""
        v1 = calibration_v1('large', 0., 1.)
        self.assertAlmostEqual(v1['ctrl'], 8.619935, places=6)
        eps = 1e-4
        c = dict(controller='limit', variant='limit', probe=v1['ctrl'], pull=v1['pull'], start=v1['start'],
                 health=v1['health'], failover=eps, mirror_scale=1.)
        with (HERE / 'results/comparison.csv').open() as f:
            ref = {(r['policy'], r['scenario']): float(r['ctmc_icoa']) for r in csv.DictReader(f)}
        self.assertEqual(len(ref), 25 + 4 * len(EXTRA))
        for (pol, scen), v1_reward in ref.items():
            p = int(pol[1:])
            means_v2, path = reference_means_v2(p, scen, c)
            means_v1, _ = reference_means_v1(p, scen, v1)
            self.assertEqual(means_v2, None if means_v1 is None else means_v1 + [eps])
            # an extra exponential phase of mean eps shifts E[Y] by at most eps/S
            self.assertAlmostEqual(reward(means_v2), v1_reward, delta=eps / SLA + 1e-7, msg=(pol, scen))
            n = net_v2(p, scen, c, 'L')
            marking, fired = explore(n)[0]
            self.assertEqual(marking['ready'], int(means_v1 is not None))

    def test_calibration_numbers_from_cf1_cells_only(self):
        # Every number below is a CF1 row of data/srn_3090_e7/summary/phase_breakdown.csv.
        b, d = CAL['baseline'], CAL['domain-aware']
        self.assertAlmostEqual(b['probe'], (1.292 + 6.404 + 1.852 + 1.684) / 4, places=9)
        self.assertEqual(b['detect_probe_trials_per_cell']['P3'], 9)
        self.assertAlmostEqual(b['failover'], (10.102 + 10.101 + 10.102 + 10.108) / 4, places=9)
        self.assertAlmostEqual(b['start'], (0.491 + 0.355 + 0.487 + 0.421) / 4, places=9)
        self.assertAlmostEqual(b['health'], (0.117 + 0.114 + 0.117 + 0.117) / 4, places=9)
        self.assertAlmostEqual(b['pull'], (8.653 + 8.192) / 2, places=9)
        self.assertAlmostEqual(d['probe'], (3.515 + 1.327 + 1.284 + 1.341) / 4, places=9)
        self.assertAlmostEqual(d['failover'], (2.457 + 2.084 + 2.083 + 2.082) / 4, places=9)
        self.assertAlmostEqual(d['start'], (1.057 + 0.288 + 0.467 + 0.290) / 4, places=9)
        self.assertAlmostEqual(d['health'], (0.117 + 0.117 + 0.117 + 0.118) / 4, places=9)
        self.assertAlmostEqual(d['pull'], (9.202 + 8.674) / 2, places=9)
        for c in (b, d):
            self.assertEqual(sorted(c['cells']), sorted(CAL_POLICIES))
            self.assertEqual(c['pull_cells'], list(PULL_POLICIES))
            self.assertEqual(c['mirror_scale'], 1.0)
            # no CF3/CF5/S14/S15 row feeds the calibration
            for p in CAL_POLICIES:
                row = next(r for r in ROWS if r['controller'] == c['controller'] and r['policy'] == p and r['cf'] == '1')
                self.assertEqual(float(row['probe']), c['cells'][p]['probe'])

    def test_per_cf_probe_is_diagnostic_and_matches_raw_definition(self):
        pb = probe_by_scenario('baseline', ROWS)
        self.assertEqual(set(pb), {'CF3', 'CF5', 'S14', 'S15', 'S16', 'S156'})
        self.assertEqual(set(pb['S16']['per_cell']), {'P2', 'P3', 'P4', 'P5'})     # all four policies restored
        self.assertEqual(set(pb['S156']['per_cell']), {'P3', 'P5'})                # cached routes only
        self.assertAlmostEqual(pb['CF3']['probe'], (2.740 + 6.004 + 2.731 + 3.170) / 4, places=9)
        self.assertAlmostEqual(pb['CF5']['probe'], (5.615 + 5.677) / 2, places=9)
        # raw-JSON definition reproduces the CSV cells (3 decimals) for the CF5 experiment
        raw = raw_probe(RAW / 'E7_cf5_spare_miss')['per_cell']
        self.assertAlmostEqual(raw['P4'], 5.615, places=3)
        self.assertAlmostEqual(raw['P5'], 5.677, places=3)
        self.assertEqual(set(pb['S14']['per_cell']), {'P2', 'P4', 'P5'})
        self.assertEqual(set(pb['S15']['per_cell']), {'P3', 'P4', 'P5'})
        pd = probe_by_scenario('domain-aware', ROWS)
        self.assertEqual(set(pd), {'CF3', 'CF5'})
        self.assertEqual(set(pd['CF5']['per_cell']), {'P4', 'P5'})
        valid_p2 = next(float(r['probe']) for r in ROWS if r['controller'] == 'domain-aware' and r['cf'] == '3' and r['policy'] == 'P2')
        self.assertAlmostEqual(pd['CF3']['probe'], (valid_p2 + 2.783 + 2.723 + 2.762) / 4, places=9)

    def test_t_v_only_delays_ready_it_never_changes_the_path(self):
        c = dict(CAL['baseline'], failover=50.)       # longer than the SLA: reward collapses, path unchanged
        for k, policies in SCENARIOS.items():
            for p in policies:
                means, path = reference_means_v2(p, k, c)
                means_ref, path_ref = reference_means_v2(p, k, CAL['baseline'])
                self.assertEqual(path, path_ref)
                if means:
                    self.assertLess(reward(means), reward(means_ref))


if __name__ == '__main__':
    unittest.main()
