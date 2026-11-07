#!/usr/bin/env python3
"""Publication figures matching executable transitions and manuscript notation."""
from pathlib import Path
import csv
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Circle, Rectangle, FancyArrowPatch
import numpy as np
HERE=Path(__file__).resolve().parent
OUT=HERE/'figures';OUT.mkdir(exist_ok=True)
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':10,'pdf.fonttype':42,'svg.fonttype':'none'})
INK='#172a3a';BLUE='#28638b'
def arrow(ax,a,b,sa=8,sb=8,rad=0):
 ax.add_patch(FancyArrowPatch(a,b,arrowstyle='-|>',mutation_scale=10,shrinkA=sa,shrinkB=sb,
                            connectionstyle=f'arc3,rad={rad}',lw=1,color=INK,zorder=1))
def place(ax,x,y,label,token=False):
 ax.add_patch(Circle((x,y),.18,facecolor='white',edgecolor=INK,lw=1.1,zorder=3))
 ax.text(x,y-.36,label,ha='center',va='center',fontsize=10)
 if token:ax.add_patch(Circle((x,y),.04,color=INK,zorder=4))
def trans(ax,x,y,label,timed):
 ax.add_patch(Rectangle((x-.04,y-.19),.08,.38,facecolor='white' if timed else INK,edgecolor=INK,lw=1.1,zorder=3))
 ax.text(x,y+.35,label,ha='center',va='center',fontsize=9)
def save(fig,name,dpi=190):
 for ext in ('pdf','svg','png'):fig.savefig(OUT/f'{name}.{ext}',dpi=dpi,bbox_inches='tight',pad_inches=.08)
 plt.close(fig)
# Flow projection: branch identifiers align with routing table, not abbreviated pseudo-arcs.
fig,ax=plt.subplots(figsize=(11,5.2));ax.set(xlim=(-.6,13),ylim=(-2.8,3.5));ax.set_aspect('equal');ax.axis('off')
pos={'C':(0,0),'c':(.9,0),'D':(1.9,0),'jc':(3.4,2.8),'jpb':(3.4,1.6),'jps':(3.4,.65),
 'jmb':(3.4,-.5),'jms':(3.4,-1.45),'jf':(3.4,-2.4),'P':(5.2,1.15),'M':(5.2,-1.),
 'p':(6.4,1.15),'m':(6.4,-1.),'I':(8,0),'s':(9,0),'R':(10,0),'h':(11,0),'H':(12.2,0),'F':(5.2,-2.4)}
places={'C':r'$P_C$','D':r'$P_D$','P':r'$P_P$','M':r'$P_M$','I':r'$P_I$',
 'R':r'$P_R$','H':r'$P_H$','F':r'$P_F$'}
trs={key:(r'$t_'+key+r'$',True) for key in ('c','p','m','s','h')}
trs.update({key:(r'$j_{'+key[1:]+r'}$',False) for key in ('jc','jpb','jps','jmb','jms','jf')})
edges=[('C','c'),('c','D'),('D','jc'),('jc','I'),('D','jpb'),('D','jps'),('jpb','P'),('jps','P'),
 ('D','jmb'),('D','jms'),('jmb','M'),('jms','M'),('D','jf'),('jf','F'),
 ('P','p'),('p','I'),('M','m'),('m','I'),('I','s'),('s','R'),('R','h'),('h','H')]
for a,b in edges:arrow(ax,pos[a],pos[b],sa=11 if a in places else 3,sb=11 if b in places else 3,rad=-.23 if a=='jc' and b=='I' else 0)
for key,label in places.items():place(ax,*pos[key],label,key=='C')
for key,(label,timed) in trs.items():trans(ax,*pos[key],label,timed)
ax.text(5.0,3.12,r'$H^{\pi}_i(t)=1$',ha='center',fontsize=10)
ax.text(7.5,2.7,'Recovery-flow projection',weight='bold',fontsize=11)
ax.text(7.5,2.25,'Hollow: exponential delay\nFilled: immediate routing',va='top',fontsize=10,linespacing=1.5)
# Explicit generic read loop and inhibitor inset, explaining encoded resource arcs.
place(ax,8.0,-1.6,r'$P_{\rm res}$');trans(ax,9.7,-1.6,r'$j$',False)
arrow(ax,(8,-1.6),(9.7,-1.6),sa=11,sb=3,rad=.35)
arrow(ax,(9.7,-1.6),(8,-1.6),sa=3,sb=11,rad=.35)
ax.text(10.25,-1.6,'Resource read:\nconsume + return',va='center',fontsize=9)
ax.text(7.5,-2.5,'Branch resources and inhibitors: routing table',fontsize=9)
save(fig,'recovery_srn')
# Reduced CTMC, per fixed path: real state-to-state arcs and rates.
fig,ax=plt.subplots(figsize=(10,4));ax.set(xlim=(-.5,12.8),ylim=(-2.5,2.8));ax.axis('off');ax.set_aspect('equal')
ax.text(0,2.4,'(a) Cache path',weight='bold',fontsize=11)
ax.text(0,.65,'(b) Primary / mirror pull path',weight='bold',fontsize=11)
ax.text(0,-1.2,'(c) No artifact path',weight='bold',fontsize=11)
def state(x,y,label,initial=False):
 ax.add_patch(Circle((x,y),.28,facecolor='white',edgecolor=INK,lw=1.1,zorder=3))
 ax.text(x,y,label,ha='center',va='center',fontsize=10)
 if initial:arrow(ax,(x-.9,y),(x-.27,y),sa=0,sb=0)
for y,names,xs,rates in [(1.5,['C','I','R','H'],[1,4.5,8,11.5],[r'$\mu_c$',r'$\mu_s$',r'$\mu_h$']),
 (-.2,['C','P/M','I','R','H'],[1,3.6,6.2,8.8,11.5],[r'$\mu_c$',r'$\mu_p\ /\ \mu_m$',r'$\mu_s$',r'$\mu_h$']),
 (-2.,['C','F'],[1,4.5],[r'$\mu_c$'])]:
 for i,(x,label) in enumerate(zip(xs,names)):state(x,y,label,i==0)
 for i,rate in enumerate(rates):arrow(ax,(xs[i],y),(xs[i+1],y),sa=18,sb=18);ax.text((xs[i]+xs[i+1])/2,y+.28,rate,ha='center',fontsize=11)
ax.text(6,-1.8,r'$\mu_x=1/m_x$; H and F absorbing.',fontsize=11)
ax.text(6,-2.3,'SLA is evaluated at fixed S; no exponential deadline.',fontsize=10)
save(fig,'recovery_ctmc')
# Model vs measurement (manuscript fig:srn_vs_measured, figure* at 0.94\textwidth ~ 6.7 in).
# Measured values come from results/measured_comparison.csv (compare_measurements.py; E7 E5v2 rows by default).
# Colors: dataviz reference palette, validated for this bar order (blue, aqua, orange).
rows=[r for r in csv.DictReader((HERE/'results/measured_comparison.csv').open())
      if r.get('scenario',f"CF{r['cf']}") in ('CF1','CF3','CF5')]
des={(r['policy'],r['scenario']):r for r in csv.DictReader((HERE/'results/des_comparison.csv').open())}
MERCURY,DES,MEASURED='#2a78d6','#1baf7a','#eb6834';INK2,MUTED,GRID,AXIS='#52514e','#898781','#e1e0d9','#c3c2b7'
fig,axes=plt.subplots(1,3,figsize=(7.2,2.5),sharey=True);w=.27
for ax,k in zip(axes,[1,3,5]):
 rs=[r for r in rows if r['scenario']==f'CF{k}'];x=np.arange(len(rs))
 mv=[float(r['mercury_icoa']) for r in rs];dv=[float(des[r['policy'],f'CF{k}']['des_icoa']) for r in rs];ov=[float(r['measured_icoa']) for r in rs]
 ax.bar(x-w,mv,w*.9,color=MERCURY,label='Mercury SRN',zorder=2)
 ax.bar(x,dv,w*.9,color=DES,label='Exponential DES',zorder=2)
 ax.bar(x+w,ov,w*.9,color=MEASURED,label='Measurement: mean +/- SD',zorder=2,
        yerr=[float(r['measured_icoa_std']) for r in rs],capsize=2,
        error_kw={'elinewidth':.7,'capthick':.7,'ecolor':INK2})
 for i in range(len(rs)):
  if max(mv[i],dv[i],ov[i])==0:ax.text(i,.012,'no path',ha='center',va='bottom',fontsize=7,color=MUTED)
 ax.set_xticks(x,[r['policy'] for r in rs]);ax.set_ylim(0,.8);ax.set_yticks([0,.2,.4,.6,.8])
 ax.set_title(f'CF{k}',fontsize=9,color=INK2);ax.tick_params(labelsize=8,colors=INK2,length=2.5)
 ax.yaxis.grid(True,color=GRID,linewidth=.6);ax.set_axisbelow(True)
 ax.spines[['right','top']].set_visible(False)
 for sp in ('left','bottom'):ax.spines[sp].set_color(AXIS);ax.spines[sp].set_linewidth(.8)
axes[0].set_ylabel('Mean episode I-COA',fontsize=8,color=INK2)
axes[-1].legend(fontsize=7.5,frameon=False,loc='upper left',handlelength=1.2)
fig.tight_layout(w_pad=1.2);save(fig,'model_measurement',dpi=300)
