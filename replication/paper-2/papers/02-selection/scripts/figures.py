import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Patch
from shapely.geometry import shape
from pathlib import Path
import pandas as pd
import json
import numpy as np
Path('figures').mkdir(exist_ok=True)
ink,teal,rust,light='#19344a','#08756d','#b44621','#dbe3e6'
plt.rcParams.update({'font.size':10,'text.color':ink,'axes.spines.top':False,'axes.spines.right':False,'axes.spines.left':False,'axes.spines.bottom':False,'xtick.color':ink,'ytick.color':ink,'xtick.major.size':0,'ytick.major.size':0})
def save(name):
    plt.savefig('figures/'+name+'.png',dpi=225,bbox_inches='tight',pad_inches=.10)
    plt.close()
def grid(ax):
    ax.set_axisbelow(True)
    ax.grid(axis='y',color=light,linewidth=.7)
    ax.axhline(0,c=ink,lw=.8)
s=pd.read_csv('results/shares.csv')
a=pd.read_csv('../../data/research/selection/units.csv')
u=a[a.year==2024]
def weights(g):
    return g.groupby('id').votes.sum()/g.votes.sum()
ratio=(weights(u[u.matched])/weights(u)).fillna(0)
legend=[(light,'Absent'),('#c86a39','Below ½'),('#eac69b','½ to <1'),('#7cc2b5','1 to <2'),(teal,'2 or more')]
n=set(pd.read_csv('results/six.csv').id)
fig,ax=plt.subplots(figsize=(8,2.85))
for k,v in json.loads(Path('../01-concentration/inputs/map.json').read_text()).items():
    g=shape(v)
    for p in getattr(g,'geoms',[g]):
        ax.fill(*p.exterior.xy,color=legend[np.searchsorted([1e-10,.5,1,2],ratio[int(k)],side='right')][0],ec='white',lw=.55)
ax.set_xlim(-67.32,-65.18)
ax.set_ylim(17.84,18.56)
ax.set_aspect(1.05)
ax.axis('off')
ax.legend(handles=[Patch(color=c,label=l) for c,l in legend],loc='upper center',bbox_to_anchor=(.5,0),ncol=5,frameon=False,fontsize=9)
save('coverage')
fig,ax=plt.subplots(figsize=(8,3.35))
grid(ax)
g=s.query("panel=='direct' and party=='pair'")
for vals,col,l,mark in [(g.matched,teal,'51 candidates','o'),(g.full,ink,'All ordinary units','s')]:
    ax.plot(g.year,vals,color=col,marker=mark,lw=2,label=l)
    for x,y in zip(g.year,vals):ax.text(x,y+(2 if col==teal else -3.5),f'{y:.1f}',ha='center',color=col,bbox=dict(facecolor='white',edgecolor='none',pad=.3))
ax.set(xticks=g.year,ylim=(50,104),yticks=[60,70,80,90,100])
ax.legend(loc='lower left',frameon=False)
save('trend')
fig,ax=plt.subplots(figsize=(8,3.3))
grid(ax)
for panel,c,label,m in [('direct',teal,'51 candidates','o'),('main',rust,'182 matches','s')]:
    g=s.query("panel==@panel and party=='PIP'")
    ax.plot(g.year,g.gap,color=c,marker=m,lw=2,label=label)
g=pd.read_csv('results/fixed.csv').query("panel=='four' and party=='PIP'")
ax.plot(g.year,g.fixed_gap,color=ink,marker='^',ls='--',label='Fixed municipal weights')
ax.set(xticks=g.year,ylim=(-6.8,.4))
ax.legend(loc='lower left',frameon=False)
save('gap')
fig,ax=plt.subplots(figsize=(8,3.1))
grid(ax)
g=pd.read_csv('results/calibration.csv').query("party=='PIP'")
for i,(col,c,l) in enumerate([('raw',ink,'Unadjusted'),('adjusted',teal,'Annual calibration'),('transfer',rust,'2012 multipliers')]):
    ax.bar(g.year+(i-1)*.86,g[col],.8,color=c,label=l)
ax.set(xticks=g.year,ylim=(-6.7,.25))
ax.legend(frameon=False,loc='lower left')
save('weights')
