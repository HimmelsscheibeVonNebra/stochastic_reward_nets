#!/usr/bin/env python3
"""Compare the v1 and v2 controller phases; routing is a deliberately collapsed block."""
from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Circle, Rectangle, FancyArrowPatch
HERE = Path(__file__).resolve().parent
INK = '#172a3a'
fig, axes = plt.subplots(2, 1, figsize=(7.1, 3.3))
for ax in axes:
    ax.set(xlim=(-.4, 15), ylim=(-.75, 1.25)); ax.axis('off'); ax.set_aspect('equal', adjustable='box')
def place(ax,x,label):
    ax.add_patch(Circle((x,0),.14,facecolor='white',edgecolor=INK,zorder=3))
    ax.text(x,-.32,label,ha='center',fontsize=8)
def timed(ax,x,label,desc):
    ax.add_patch(Rectangle((x-.035,-.17),.07,.34,facecolor='white',edgecolor=INK,zorder=3))
    ax.text(x,.32,label,ha='center',fontsize=8)
    ax.text(x,-.64,desc,ha='center',fontsize=7,color=INK)
def arrow(ax,a,b):
    ax.add_patch(FancyArrowPatch((a,0),(b,0),arrowstyle='-|>',mutation_scale=7,color=INK,lw=.8))
for i,ax in enumerate(axes):
    ax.text(-.3,.95,('(a) Model v1: aggregate control residual' if i==0 else
                       '(b) Model v2: probe before routing, address failover after health'),fontsize=9,weight='bold')
    place(ax,0,r'$P_C$');timed(ax,1.1,r'$t_c$','control + failover' if i==0 else 'probe');place(ax,2.2,r'$P_D$')
    ax.add_patch(Rectangle((2.7,-.22),3.4,.44,facecolor='#dde9f4',edgecolor='#28638b',zorder=3))
    ax.text(4.4,0,'routing + optional image pull',ha='center',va='center',fontsize=7)
    place(ax,6.7,r'$P_I$');timed(ax,7.8,r'$t_s$','create/start');place(ax,8.9,r'$P_R$');timed(ax,10,r'$t_h$','health')
    for a,b in [(0.16,1.06),(1.14,2.04),(2.36,2.7),(6.1,6.54),(6.86,7.76),(7.84,8.74),(9.06,9.96)]: arrow(ax,a,b)
    if i==0:
        place(ax,11.1,r'$P_H$');arrow(ax,10.04,10.94)
    else:
        place(ax,11.1,r'$P_W$');timed(ax,12.2,r'$t_v$','address failover');place(ax,13.3,r'$P_H$')
        for a,b in [(10.04,10.94),(11.26,12.16),(12.24,13.14)]: arrow(ax,a,b)
fig.text(.5,.01,'Schematic phase comparison: resource reads, inhibitors and the blocked branch are omitted; routing is unchanged.',ha='center',fontsize=7)
fig.tight_layout(rect=(0,.06,1,1),h_pad=1.0)
for ext in ('pdf','png','svg'): fig.savefig(HERE/'figures'/f'controller_phase_comparison.{ext}',dpi=250,bbox_inches='tight')
plt.close(fig)
