#!/usr/bin/env python3
"""Render the executable net's recovery-flow projection and separate read-arc legend."""
import json
from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Circle,Rectangle,FancyArrowPatch
HERE=Path(__file__).resolve().parent
n=next(n for n in json.loads((HERE/'results/nets.json').read_text()) if n['name']=='P5CF5')
fig,ax=plt.subplots(figsize=(18,9))
ax.set(xlim=(-.7,18.5),ylim=(-4.2,7.6));ax.axis('off');ax.set_aspect('equal')
positions={'control':(0,3),'controlDone':(1.4,3),'decision':(3,3),
 'cached':(5,5.5),'primaryBackup':(5,4.5),'primarySpare':(5,3.5),
 'mirrorBackup':(5,2),'mirrorSpare':(5,1),'noPath':(5,0),
 'pullPrimary':(7.3,4),'pullPrimaryDone':(9,4),
 'pullMirror':(7.3,1.5),'pullMirrorDone':(9,1.5),
 'imageReady':(11,3),'startDone':(12.4,3),'running':(14,3),
 'healthDone':(15.5,3),'ready':(17.2,3),'blocked':(7.3,0)}
flow=set(n['places'])&positions.keys()
for t in n['transitions']:
 for src,dst in [(p,t['name']) for p in t['inputs'] if p in flow]+[(t['name'],p) for p in t['outputs'] if p in flow]:
  rad=-.25 if t['name']=='cached' and dst=='imageReady' else 0
  ax.add_patch(FancyArrowPatch(positions[src],positions[dst],arrowstyle='-|>',mutation_scale=12,
   shrinkA=17 if src in flow else 5,shrinkB=17 if dst in flow else 5,
   connectionstyle=f'arc3,rad={rad}',color='#52647a',lw=1.2,zorder=1))
for p in flow:
 x,y=positions[p];ax.add_patch(Circle((x,y),.23,facecolor='white',edgecolor='#152b40',lw=1.5,zorder=3))
 if p=='control':ax.add_patch(Circle((x,y),.055,color='#152b40',zorder=4))
 ax.text(x,y-.45,p,ha='center',fontsize=10,color='#152b40')
for t in n['transitions']:
 x,y=positions[t['name']];timed=t['kind']=='timed'
 ax.add_patch(Rectangle((x-.07,y-.23),.14,.46,facecolor='white' if timed else '#152b40',edgecolor='#152b40',lw=1.4,zorder=3))
 ax.text(x,y+.35,t['name'],ha='center',fontsize=9)
ax.text(0,7.2,'Image-aware recovery SRN: executable recovery-flow projection',fontsize=18,weight='bold')
ax.text(0,6.7,'Initial marking: immediately after the specified CF event. Circles = places; hollow bars = timed; filled bars = immediate.',fontsize=10)
ax.text(10.3,5.3,'Timed transitions use mean delay (seconds).\nInstantaneous routing uses priorities 4 > 3 > 2 > 1.\nready and blocked are absorbing.',fontsize=11,linespacing=1.6,va="top")
ax.text(10.3,1.0,'Fixed SLA S = 30 s is an observation horizon.\nI-COA = integral of Pr[ready at t] / S, t in [0,S].\nAn exponential timeout is not a fixed deadline.',fontsize=11,linespacing=1.6,va="top")
ax.plot([-.3,18],[-.9,-.9],color='#cbd5df')
ax.text(0,-1.3,'Resource self-loops and inhibitor arcs (present in .mry; omitted from the flow projection above)',fontsize=12,weight='bold')
lines=[
 'cached [4]: backups + allowCache',
 'primaryBackup [3]: backups + primary + allowPrimary',
 'primarySpare [3]: spare + primary + allowPrimary; inhibit backups',
 'mirrorBackup [2]: backups + mirror + allowMirror; inhibit primary',
 'mirrorSpare [2]: spare + mirror + allowMirror; inhibit primary, backups',
 'noPath [1]: fallback when all resource branches are disabled']
for i,line in enumerate(lines):ax.text(0,-1.75-i*.32,line,fontsize=10,family='monospace')
ax.text(11,-1.85,'Each resource is consumed AND returned.\nOne recovery token is conserved.\nP1: all allow flags = 0\nP2: primary; P3: cache\nP4: primary + mirror\nP5: cache + primary + mirror',fontsize=11,linespacing=1.55,va="top")
fig.savefig(HERE/'recovery_srn.svg',bbox_inches='tight')
fig.savefig(HERE/'recovery_srn.png',dpi=160,bbox_inches='tight')
plt.close(fig)
