"""Check reachability from actual arcs and priorities, independently of serialization."""
import unittest
from run_mercury import calibration, net, reference_means, verify_net, NESTED, EXTRA

C=calibration('large',0,1)
def explore(n):
    names=list(n['places']);start=tuple(n['places'].values());seen={start};todo=[(start,[])];ends=[]
    while todo:
        state,path=todo.pop();m=dict(zip(names,state))
        enabled=[t for t in n['transitions'] if all(m[p]>=t['inputs'].count(p) for p in t['inputs'])
                 and all(m[p]==0 for p in t.get('inhibitors',[]))]
        immediate=[t for t in enabled if t['kind']=='immediate']
        if immediate:
            priority=max(t['priority'] for t in immediate)
            enabled=[t for t in immediate if t['priority']==priority]
        if not enabled:ends.append((m,path))
        for t in enabled:
            after=m.copy()
            for p in t['inputs']:after[p]-=1
            for p in t['outputs']:after[p]+=1
            state2=tuple(after[p] for p in names)
            if state2 not in seen:seen.add(state2);todo.append((state2,path+[t]))
    return ends

class ModelTest(unittest.TestCase):
    def test_all_policies_and_failure_sets(self):
        for p in range(1,6):
            for k in (*NESTED,*EXTRA):
                with self.subTest(policy=p,scenario=k):
                    n=net(p,k,C);verify_net(n);ends=explore(n)
                    self.assertEqual(len(ends),1)
                    marking,path=ends[0];means,_=reference_means(p,k,C)
                    self.assertEqual(marking['ready'],int(means is not None))
                    self.assertEqual(marking['blocked'],int(means is None))
                    if means:self.assertEqual([t['delay'] for t in path if t['kind']=='timed'],means)
    def test_spare_is_a_candidate_for_every_relocating_policy(self):
        # Controller fact: candidate set = every live node with capacity, for all policies.
        # S14 (VM1-VM4 down): only the VM6 spare remains; a primary pull is allowed for P2/P4/P5.
        for p in (2,4,5):
            marking,path=explore(net(p,'S14',C))[0]
            self.assertEqual(marking['ready'],1)
            self.assertIn('primarySpare',[t['name'] for t in path])
        # P3 may only use a cached candidate and H_6=0, so the spare does not help.
        self.assertEqual(explore(net(3,'S14',C))[0][0]['blocked'],1)
    def test_primary_registry_loss_without_mirror_permission(self):
        # S15 (VM1, VM5 down): P2 keeps three candidates but no permitted registry.
        self.assertEqual(explore(net(2,'S15',C))[0][0]['blocked'],1)
        for p,route in ((3,'cached'),(4,'mirrorBackup'),(5,'cached')):
            marking,path=explore(net(p,'S15',C))[0]
            self.assertEqual(marking['ready'],1);self.assertIn(route,[t['name'] for t in path])
    def test_spare_pull_does_not_need_mirror_permission(self):
        n=net(2,'S14',C);n['places']['allowMirror']=0
        self.assertEqual(explore(n)[0][0]['ready'],1)
        n=net(4,'S14',C);n['places']['allowPrimary']=0
        self.assertEqual(explore(n)[0][0]['blocked'],1)
    def test_mirror_host_loss_keeps_primary_pull_and_cache(self):
        # S16 (VM1, VM6 down): mirror registry and spare are gone together (one failure domain);
        # the primary registry and the three cached backups are alive.
        for p,route in ((2,'primaryBackup'),(3,'cached'),(4,'primaryBackup'),(5,'cached')):
            marking,path=explore(net(p,'S16',C))[0];names=[t['name'] for t in path]
            self.assertEqual(marking['ready'],1);self.assertIn(route,names)
            self.assertFalse({'mirrorBackup','mirrorSpare','primarySpare'}&set(names))
        self.assertEqual(reference_means(2,'S16',C),reference_means(2,'CF1',C))
        self.assertEqual(reference_means(3,'S16',C),reference_means(3,'CF1',C))
    def test_both_registries_loss_leaves_only_cached_recovery(self):
        # S156 (VM1, VM5, VM6 down): no reachable registry -> every pull policy is blocked,
        # cached recovery on a surviving backup is unaffected (P3, P5).
        for p in (2,4):
            marking,path=explore(net(p,'S156',C))[0]
            self.assertEqual(marking['blocked'],1);self.assertIn('noPath',[t['name'] for t in path])
            self.assertEqual(reference_means(p,'S156',C),(None,'none'))
        for p in (3,5):
            marking,path=explore(net(p,'S156',C))[0]
            self.assertEqual(marking['ready'],1);self.assertIn('cached',[t['name'] for t in path])
            self.assertEqual(reference_means(p,'S156',C),reference_means(p,'CF1',C))
    def test_cf5_and_s14_resource_markings(self):
        self.assertEqual({k:net(5,'CF5',C)['places'][k] for k in ('backups','primary','mirror','spare')},dict(backups=0,primary=0,mirror=1,spare=1))
        self.assertEqual({k:net(5,'S14',C)['places'][k] for k in ('backups','primary','mirror','spare')},dict(backups=0,primary=1,mirror=1,spare=1))
        self.assertEqual({k:net(5,'S15',C)['places'][k] for k in ('backups','primary','mirror','spare')},dict(backups=3,primary=0,mirror=1,spare=1))
        self.assertEqual({k:net(5,'S16',C)['places'][k] for k in ('backups','primary','mirror','spare')},dict(backups=3,primary=1,mirror=0,spare=0))
        self.assertEqual({k:net(5,'S156',C)['places'][k] for k in ('backups','primary','mirror','spare')},dict(backups=3,primary=0,mirror=0,spare=0))
        self.assertEqual([net(2,s,C)['failed'] for s in ('S14','S15','S16','S156')],[[1,2,3,4],[1,5],[1,6],[1,5,6]])
    def test_mirror_failure_removes_cf5_recovery(self):
        n=net(5,5,C);n['places']['mirror']=0
        self.assertEqual(explore(n)[0][0]['blocked'],1)
    def test_cached_recovery_survives_registry_loss(self):
        n=net(5,1,C);n['places']['primary']=0;n['places']['mirror']=0
        self.assertEqual(explore(n)[0][0]['ready'],1)
    def test_primary_loss_triggers_mirror_on_backup(self):
        n=net(4,1,C);n['places']['primary']=0
        self.assertIn('mirrorBackup',[t['name'] for t in explore(n)[0][1]])
    def test_no_mirror_permission_for_p2(self):
        n=net(2,1,C);n['places']['primary']=0
        self.assertEqual(explore(n)[0][0]['blocked'],1)
if __name__=='__main__':unittest.main()
