#!/usr/bin/env python3
"""Complete executable net (P5, CF5 marking) drawn from results/nets.json.

Every input, output and inhibitor arc of the executed Mercury net is drawn; the script
asserts that the set of drawn arcs equals the set of arcs in the net. Resource read
pairs (input + output arc of the same place/transition) are drawn as one double-headed
arc. Hollow bars are timed transitions annotated with mean delay (s); filled bars are
immediate transitions annotated with [priority]. Inhibitor arcs end in a hollow circle.
"""
import json,sys
from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Circle,Rectangle,FancyArrowPatch
HERE=Path(__file__).resolve().parent
OUT=HERE/'figures';OUT.mkdir(exist_ok=True)
NET_NAME=sys.argv[1] if len(sys.argv)>1 else 'P5CF5'
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':8,'pdf.fonttype':42,'svg.fonttype':'none','mathtext.fontset':'dejavusans'})
INK='#172a3a';READ='#28638b';INH='#8a2d2d'
net=next(n for n in json.loads((HERE/'results/nets.json').read_text()) if n['name']==NET_NAME)
sym=json.loads((HERE/'paper_notation.json').read_text())
def tex(name):
    base,_,sub=sym[name].replace('(t)','').partition('_')
    return '$'+base+('_{'+sub+'}' if sub else '')+'$'
FLOW=['control','decision','pullPrimary','pullMirror','imageReady','running','ready','blocked']
# ---- hand layout (units; 1 unit ~ 0.5 in at full IEEE two-column width) ----
X_COL=3.9;ROW=3.55
pos={'control':(0,0),'controlDone':(.95,0),'decision':(1.9,0),
     'cached':(X_COL,2.5),'primaryBackup':(X_COL,1.5),'primarySpare':(X_COL,.5),
     'mirrorBackup':(X_COL,-.5),'mirrorSpare':(X_COL,-1.5),'noPath':(X_COL,-2.5),
     'pullPrimary':(6.1,1.0),'pullPrimaryDone':(7.2,1.0),
     'pullMirror':(6.1,-1.0),'pullMirrorDone':(7.2,-1.0),'blocked':(6.1,-2.5),
     'imageReady':(8.3,0),'startDone':(9.35,0),'running':(10.4,0),'healthDone':(11.45,0),'ready':(12.5,0),
     # resource and policy places: a row above and a row below the recovery flow. Places with
     # many connections sit far left so that their arcs reach the bars at shallow angles.
     'primary':(.9,ROW),'backups':(1.75,ROW),'allowPrimary':(2.6,ROW),'allowCache':(X_COL,ROW),
     'allowMirror':(.9,-ROW),'spare':(1.75,-ROW),'mirror':(2.6,-ROW)}
# label anchors for immediate transitions (dx,dy relative to bar centre), kept clear of output arcs
imm_label={'cached':(.15,-.27),'primaryBackup':(.15,.27),'primarySpare':(.15,-.27),
           'mirrorBackup':(.15,.27),'mirrorSpare':(.15,-.27),'noPath':(.15,.27)}
# ---- arc bookkeeping: everything drawn is removed from the net's arc multiset ----
arcs=[]
for t in net['transitions']:
    arcs+=[(p,t['name'],'in') for p in t['inputs']]+[(t['name'],p,'out') for p in t['outputs']]
    arcs+=[(p,t['name'],'inh') for p in t.get('inhibitors',[])]
assert len(arcs)==len(set(arcs)),'arc weights above one are not expected'
net_arcs=set(arcs);drawn=set()
fig,ax=plt.subplots(figsize=(7.2,4.35));ax.set(xlim=(-.45,13.4),ylim=(-4.15,4.15));ax.set_aspect('equal');ax.axis('off')
R=.2;SH_P=9.5;SH_T=3.5
def seg(a,b,style,color,rad=0.,lw=.9,ls='-',pb=None):
    """Arrow from node a to node b. pb overrides the end point on b (bar attachment)."""
    ax.add_patch(FancyArrowPatch(pos[a],pb or pos[b],arrowstyle=style,mutation_scale=7,shrinkA=SH_P if a in net['places'] else SH_T,
        shrinkB=(1.5 if pb else SH_P) if b in net['places'] or pb else SH_T,connectionstyle=f'arc3,rad={rad}',lw=lw,color=color,linestyle=ls,zorder=1))
def flow_arc(a,b,rad=0.):
    kind='in' if a in net['places'] else 'out';assert (a,b,kind) in net_arcs,(a,b,kind)
    seg(a,b,'-|>',INK,rad);drawn.add((a,b,kind))
# resource arcs of one bar are attached at distinct heights, ordered by the source place's y
attach={}
for t in net['transitions']:
    srcs=[p for p in t['inputs'] if p not in FLOW]+t.get('inhibitors',[])
    srcs=sorted(set(srcs),key=lambda p:-pos[p][1]);x,y=pos[t['name']]
    for i,p in enumerate(srcs):
        off=0. if len(srcs)==1 else .14-.28*i/(len(srcs)-1)
        attach[p,t['name']]=(x-.04,y+off)
def read_arc(p,t):
    assert (p,t,'in') in net_arcs and (t,p,'out') in net_arcs,(p,t)
    seg(p,t,'<|-|>',READ,lw=.8,pb=attach[p,t]);drawn.update({(p,t,'in'),(t,p,'out')})
def inhibitor_arc(p,t):
    assert (p,t,'inh') in net_arcs,(p,t)
    (x0,y0),(x1,y1)=pos[p],attach[p,t];dx,dy=x1-x0,y1-y0;L=(dx*dx+dy*dy)**.5;ux,uy=dx/L,dy/L
    r=.065;cx,cy=x1-ux*(.03+r),y1-uy*(.03+r)          # hollow circle head just before the bar
    ax.plot([x0+ux*R*1.05,cx-ux*r],[y0+uy*R*1.05,cy-uy*r],color=INH,lw=.9,zorder=1)
    ax.add_patch(Circle((cx,cy),r,facecolor='white',edgecolor=INH,lw=.9,zorder=2));drawn.add((p,t,'inh'))
# recovery flow
for t in net['transitions']:
    for p in t['inputs']:
        if p in FLOW:flow_arc(p,t['name'])
    for p in t['outputs']:
        if p in FLOW:flow_arc(t['name'],p,rad=-.42 if (t['name'],p)==('cached','imageReady') else 0.)
# resource read self-loops and inhibitors
for t in net['transitions']:
    for p in t['inputs']:
        if p not in FLOW:read_arc(p,t['name'])
    for p in t.get('inhibitors',[]):inhibitor_arc(p,t['name'])
assert drawn==net_arcs,('drawn arcs differ from the executed net',net_arcs^drawn)
# nodes
for p,m in net['places'].items():
    x,y=pos[p];ax.add_patch(Circle((x,y),R,facecolor='white',edgecolor=INK,lw=1.0,zorder=3))
    if m==1:ax.add_patch(Circle((x,y),.05,color=INK,zorder=4))
    elif m>1:ax.text(x,y,str(m),ha='center',va='center',fontsize=7,zorder=4)
    dy=.38 if y>2 else -.38
    if p in ('pullMirror',):dy=-.38
    ax.text(x,y+dy,tex(p),ha='center',va='center',fontsize=8.5,zorder=5)
for t in net['transitions']:
    x,y=pos[t['name']];timed=t['kind']=='timed'
    ax.add_patch(Rectangle((x-.04,y-.2),.08,.4,facecolor='white' if timed else INK,edgecolor=INK,lw=1.0,zorder=3))
    if timed:
        ax.text(x,y+.33,tex(t['name']),ha='center',va='center',fontsize=8.5,zorder=5)
        ddx={'pullPrimaryDone':-.32}.get(t['name'],0.)
        ax.text(x+ddx,y-.33,f"{t['delay']:.2f} s",ha='center',va='center',fontsize=6.8,color='#444',zorder=5)
    else:
        dx,dy=imm_label[t['name']]
        ax.text(x+dx,y+dy,f"{tex(t['name'])} [{t['priority']}]",ha='left',va='center',fontsize=8,zorder=5)
# legend / marking summary in the free space right of the fan
X0=7.7
up=[(f"{net['name'][:2]} net, {net['scenario']} initial marking (VM{net['failed'][0]} to VM{net['failed'][-1]} failed)",True),
    ("Dot: one token. $P_C$=1, $B_6$=1, $G_m$=1, $A_c$=$A_p$=$A_m$=1;",False),
    ("$B$=0 and $G_p$=0 (backups and primary registry lost).",False),
    ("Hollow bar: timed transition, mean delay in seconds.",False),
    ("Filled bar: immediate transition [priority]; 4 > 3 > 2 > 1.",False)]
for i,(l,b) in enumerate(up):ax.text(X0,3.85-i*.4,l,fontsize=7,va='center',weight='bold' if b else None,color=INK if b else '#222')
n_io=sum(1 for a in net_arcs if a[2]!='inh');n_inh=sum(1 for a in net_arcs if a[2]=='inh')
low=["Black arc: flow arc (place to transition, transition to place).",
     "Blue double-headed arc: resource read, one input arc plus",
     "one output arc on the same place; tokens are returned.",
     "Red arc with hollow circle head: inhibitor arc.",
     f"Mercury 6.2 transientAnalysis of P{{#ready=1}}: 15 places, 11",
     f"transitions, {n_io} input/output arcs, {n_inh} inhibitor arcs, all drawn."]
for i,l in enumerate(low):ax.text(X0,-1.75-i*.4,l,fontsize=7,va='center',color='#222')
for ext in ('pdf','svg','png'):fig.savefig(OUT/f'recovery_srn_full.{ext}',dpi=200,bbox_inches='tight',pad_inches=.05)
plt.close(fig)
print(f"drew {len(drawn)} arcs == {len(net_arcs)} net arcs for {net['name']}")
