#!/usr/bin/env python3
"""Generate guarded SPNs; execute supplied Mercury; independently verify rewards."""
import argparse, csv, hashlib, json, os, subprocess
from pathlib import Path
import numpy as np
from scipy.linalg import expm
from scipy.integrate import quad, simpson

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]

def calibration(image, search, mirror_scale):
    path = ROOT/'data/srn_3090/data/srn/srn_parameters.json'
    p = json.loads(path.read_text())
    e2 = ROOT/'data/srn_3090/data/summary/E2_single_failure_summary.csv'
    with e2.open() as f:
        row = next(r for r in csv.DictReader(f) if r['policy']=='P3')
    start = float(row['container_start_time_mean'])
    health = float(row['health_check_time_mean'])
    return dict(image=image, ctrl=float(row['recovery_time_mean'])-start-health,
                start=start, health=health, pull=p['by_image_class'][image]['mean_pull_time_s'],
                search_per_failure=search, mirror_scale=mirror_scale,
                sources={str(x.relative_to(ROOT)):hashlib.sha256(x.read_bytes()).hexdigest() for x in (path,e2)})

NESTED=tuple(f'CF{k}' for k in range(1,6))
# Non-nested decomposition scenarios: explicit failed sets and resource markings.
# S14 = cached set lost (primary alive); S15 = primary registry lost (backups alive);
# S16 = VM6 domain lost (mirror registry AND spare; primary alive, backups alive);
# S156 = both registries and the spare lost (cached backups alive).
EXTRA={'S14':dict(failed=[1,2,3,4],backups=0,primary=1,mirror=1,spare=1),
       'S15':dict(failed=[1,5],backups=3,primary=0,mirror=1,spare=1),
       'S16':dict(failed=[1,6],backups=3,primary=1,mirror=0,spare=0),
       'S156':dict(failed=[1,5,6],backups=3,primary=0,mirror=0,spare=0)}
POLICY_FLAGS={p:dict(allowCache=int(p in (3,5)),allowPrimary=int(p in (2,4,5)),allowMirror=int(p in (4,5))) for p in range(1,6)}

def scenario(label):
    """Resource marking after a correlated failure. int k or 'CFk' = nested {VM1..VMk}."""
    if isinstance(label,int):label=f'CF{label}'
    if label in EXTRA:return dict(label=label,**EXTRA[label])
    k=int(label[2:]);assert label==f'CF{k}' and 1<=k<=5,label
    return dict(label=label,failed=list(range(1,k+1)),backups=max(0,4-max(k,1)),
                primary=int(k<5),mirror=int(k<6),spare=int(k<6))

def net(policy, scen, c):
    sc=scenario(scen) if not isinstance(scen,dict) else scen
    k=len(sc['failed']);name=f"P{policy}{sc['label']}"
    places = {'control':1,'decision':0,'pullPrimary':0,'pullMirror':0,'imageReady':0,
              'running':0,'ready':0,'blocked':0,'backups':sc['backups'],
              'primary':sc['primary'],'spare':sc['spare'],'mirror':sc['mirror'],
              **POLICY_FLAGS[policy]}
    ts=[]
    def timed(n,src,dst,mean):
        ts.append(dict(name=n,kind='timed',inputs=[src],outputs=[dst],delay=mean))
    def immediate(n,dst,resources,priority,inhibitors=()):
        ts.append(dict(name=n,kind='immediate',inputs=['decision',*resources],
                       outputs=[dst,*resources],priority=priority,inhibitors=list(inhibitors)))
    timed('controlDone','control','decision',c['ctrl']+c['search_per_failure']*(k-1))
    immediate('cached','imageReady',['backups','allowCache'],4)
    immediate('primaryBackup','pullPrimary',['backups','primary','allowPrimary'],3)
    # Spare placement is a capacity question, not a mirror permission: the controller's
    # candidate set is every live node with free capacity for every policy (VM6 included).
    immediate('primarySpare','pullPrimary',['spare','primary','allowPrimary'],3,['backups'])
    immediate('mirrorBackup','pullMirror',['backups','mirror','allowMirror'],2,['primary'])
    immediate('mirrorSpare','pullMirror',['spare','mirror','allowMirror'],2,['primary','backups'])
    immediate('noPath','blocked',[],1)
    timed('pullPrimaryDone','pullPrimary','imageReady',c['pull'])
    timed('pullMirrorDone','pullMirror','imageReady',c['pull']*c['mirror_scale'])
    timed('startDone','imageReady','running',c['start'])
    timed('healthDone','running','ready',c['health'])
    return dict(name=name,policy=policy,scenario=sc['label'],cf=k,failed=sc['failed'],
                places=places,transitions=ts)

def serialize(n):
    s=[f"SPN {n['name']} {{"]
    s += [f' place {p}(tokens={v});' for p,v in n['places'].items()]
    for t in n['transitions']:
        args=[f"inputs=[{','.join(t['inputs'])}]",f"outputs=[{','.join(t['outputs'])}]"]
        if t.get('inhibitors'):args.append(f"inhibitors=[{','.join(t['inhibitors'])}]")
        args.append(f"delay={t['delay']:.15g}" if t['kind']=='timed' else f"priority={t['priority']}")
        s.append(f" {t['kind']}Transition {t['name']}({', '.join(args)});")
    s += [' metric restored = transientAnalysis(time=evalTime, expression="P{#ready=1}");','}']
    return '\n'.join(s)

def reference_means(policy,scen,c):
    # Independent specification of the controller rules, not used to select paths in the net.
    # Candidate = any live node with capacity (backup or VM6 spare) for every policy.
    # Cached route needs a cached backup (H_6=0: the spare daemon never holds the image).
    # Primary route needs a candidate, reachable primary, and A_p; mirror route needs a
    # candidate, reachable mirror, A_m, and an unreachable primary.
    sc=scenario(scen);f=POLICY_FLAGS[policy];k=len(sc['failed'])
    capacity=sc['backups']>0 or sc['spare']>0
    if f['allowCache'] and sc['backups']>0:path='cached'
    elif f['allowPrimary'] and sc['primary'] and capacity:path='pull_primary'
    elif f['allowMirror'] and sc['mirror'] and not sc['primary'] and capacity:path='pull_mirror'
    else:return None,'none'
    means=[c['ctrl']+c['search_per_failure']*(k-1)]
    if path!='cached':means.append(c['pull']*(c['mirror_scale'] if path=='pull_mirror' else 1))
    return means+[c['start'],c['health']],path

def cdf(t,means):
    if means is None:return 0.
    q=np.zeros((len(means)+1,len(means)+1))
    for i,m in enumerate(means):q[i,i]=-1/m;q[i,i+1]=1/m
    return float(expm(q*t)[0,-1])

def verify_net(n):
    flow={'control','decision','pullPrimary','pullMirror','imageReady','running','ready','blocked'}
    for t in n['transitions']:
        assert all(p in n['places'] for p in t['inputs']+t['outputs']+t.get('inhibitors',[]))
        assert sum(p in flow for p in t['inputs'])==sum(p in flow for p in t['outputs'])==1
        for p in n['places'].keys()-flow:assert t['inputs'].count(p)==t['outputs'].count(p)
        if t['kind']=='timed':assert t['delay']>0

def main():
    ap=argparse.ArgumentParser()
    ap.add_argument('--java',default=os.environ.get('MERCURY_JAVA'))
    ap.add_argument('--jar',type=Path,default=ROOT/'src/srn_model/tools/extracted/environment/Mercury6.2.jar')
    ap.add_argument('--image',default='large',choices=['small','medium','large','xlarge'])
    ap.add_argument('--search-per-failure',type=float,default=0.)
    ap.add_argument('--mirror-scale',type=float,default=1.)
    ap.add_argument('--output',type=Path,default=HERE/'results')
    ap.add_argument('--samples',type=int,default=200000)
    a=ap.parse_args()
    if a.search_per_failure<0 or a.mirror_scale<=0 or a.samples<2:ap.error('invalid parameters')
    if not a.java:
        candidates=list((ROOT/'src/srn_model/tools/extracted/java8').glob('*/Contents/Home/bin/java'))
        if not candidates:ap.error('set --java to a Java 8 executable')
        a.java=str(candidates[0])
    out=a.output.resolve();out.mkdir(parents=True,exist_ok=True)
    c=calibration(a.image,a.search_per_failure,a.mirror_scale)
    nets=[net(p,k,c) for p in range(1,6) for k in NESTED]+[net(p,k,c) for p in range(2,6) for k in EXTRA]
    for n in nets:verify_net(n)
    (out/'nets.json').write_text(json.dumps(nets,indent=2)+'\n')
    (out/'parameters.json').write_text(json.dumps(c,indent=2)+'\n')
    # Mercury 6.2 SPNTransientAnalysisMetric uses a fixed internal 0.1 time step.
    # Request that exact grid. Solve every net at S; reuse full curves only for
    # identical independently specified phase sequences (verified at S per net).
    times=np.arange(1,301,dtype=float)/10
    representatives={}
    for n in nets:
        means,_=reference_means(n['policy'],n['scenario'],c)
        if means is not None:representatives.setdefault(tuple(means),n)
    script='evalTime=1.0;\n'+'\n\n'.join(serialize(n) for n in nets)+'\nmain {\n'
    def emit(n):
        return f' result = solve({n["name"]},restored);\n println("RESULT,{n["name"]},"..evalTime..","..result);\n'
    script+=' for evalTime in ['+','.join(f'{t:.1f}' for t in times)+'] {\n'
    for n in representatives.values():script+=emit(n)
    script+=' }\n evalTime=30.0;\n'
    for n in nets:
        if n not in representatives.values():script+=emit(n)
    script+='}\n'
    model=out/'image_aware.mry';model.write_text(script)
    cmd=[a.java,'-Djava.awt.headless=true','-Dsun.net.client.defaultConnectTimeout=1000',
         '-Dsun.net.client.defaultReadTimeout=1000','-Xmx2048m','-jar',str(a.jar.resolve()),'-cli',str(model)]
    (out/'execution.json').write_text(json.dumps(dict(command=cmd,jar_sha256=hashlib.sha256(a.jar.read_bytes()).hexdigest(),
       java_version=subprocess.run([a.java,'-version'],capture_output=True,text=True).stderr),indent=2)+'\n')
    print(f'Executing Mercury: {len(nets)} SPNs at SLA; {len(representatives)} distinct phase curves on 0.1 s grid',flush=True)
    proc=subprocess.run(cmd,capture_output=True,text=True,timeout=600,cwd=out)
    (out/'mercury_stdout.txt').write_text(proc.stdout);(out/'mercury_stderr.txt').write_text(proc.stderr)
    if proc.returncode or any(s in proc.stdout+proc.stderr for s in ['Exception','NaN','Sintax error']):
        raise RuntimeError('Mercury failed: inspect raw logs')
    values={}
    for line in proc.stdout.splitlines():
        if not line.startswith('RESULT,'):continue
        _,name,t,v=line.split(',');values[name,round(float(t),9)]=float(v)
    assert len(values)==len(representatives)*len(times)+len(nets)-len(representatives)
    rows=[];rng=np.random.default_rng(20260912)
    for n in nets:
        p,k=n['policy'],n['cf'];means,path=reference_means(p,n['scenario'],c)
        endpoint=values[n['name'],round(30.,9)]
        assert abs(endpoint-cdf(30,means))<2e-6,(p,k,endpoint)
        if means:
            rep=representatives[tuple(means)]
            curve=np.array([0.,*[values[rep['name'],round(float(t),9)] for t in times]])
        else:curve=np.zeros(301)
        assert np.all(np.diff(curve)>=-1e-8) and curve.min()>=0 and curve.max()<=1
        ts=np.r_[0.,times]
        reward=float(simpson(curve,x=ts)/30)
        coarse=float(simpson(curve[::2],x=ts[::2])/30)
        exact=quad(lambda t:cdf(t,means),0,30,epsabs=1e-11)[0]/30
        error=max(abs(v-cdf(t,means)) for t,v in zip(ts,curve))
        assert error<2e-6,(p,k,error)
        assert abs(reward-exact)<2e-6
        assert abs(reward-coarse)<2e-6
        draws=np.maximum(0,1-rng.exponential(means,size=(a.samples,len(means))).sum(axis=1)/30) if means else np.zeros(a.samples)
        mc=float(draws.mean());se=float(draws.std(ddof=1)/np.sqrt(a.samples))
        assert abs(mc-exact)<=6*se+1e-10,(p,k,mc,exact,se)
        rows.append(dict(policy=f'P{p}',scenario=n['scenario'],cf=k,failed_nodes='+'.join(f'VM{i}' for i in n['failed']),
          path=path,mercury_icoa=reward,ctmc_icoa=exact,
          sla_success_probability=endpoint,sla_miss_probability=1-endpoint,mc_icoa=mc,mc_se=se,
          max_cdf_error=error,quadrature_difference=abs(reward-coarse)))
    with (out/'comparison.csv').open('w') as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
    summary=dict(cases=len(rows),max_cdf_error=max(r['max_cdf_error'] for r in rows),
      max_reward_error=max(abs(r['mercury_icoa']-r['ctmc_icoa']) for r in rows),
      quadrature_max_difference=max(r['quadrature_difference'] for r in rows),
      monte_carlo_samples_per_case=a.samples,all_checks_passed=True)
    (out/'validation.json').write_text(json.dumps(summary,indent=2)+'\n')
    print(json.dumps(summary,indent=2))
    for r in rows:
        if r['scenario'] in ('CF1','CF3','CF5',*EXTRA):print(r['policy'],r['scenario'],r['path'],round(r['mercury_icoa'],6))
if __name__=='__main__':main()
