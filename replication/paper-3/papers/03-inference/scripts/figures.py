import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from pathlib import Path
import pandas as pd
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
z=pd.read_csv('../../data/research/unit-ei/inputs.csv').query('year==2024')
x=z.degree/z.adult
z=z[(x>0)&(x<1)&(z[['PIP','PNP','PPD','other']].min(axis=1)>0)]
x=100*z.degree/z.adult
y=100*z.PIP/z.valid
fig,ax=plt.subplots(figsize=(8,3.5))
grid(ax)
ax.scatter(x,y,s=12,color=teal,alpha=.31,edgecolors='none')
l=np.array([x.min(),x.max()])
ax.plot(l,np.polyval(np.polyfit(x,y,1,w=np.sqrt(z.valid)),l),color=rust,lw=2)
ax.set(xlabel='Estimated adults with a degree (%)',ylabel='Dalmau vote share (%)')
save('scatter')
b=pd.read_csv('results/restrictions.csv').query("party=='PIP' and cap<=25")
fig,ax=plt.subplots(figsize=(8,3.4))
grid(ax)
ax.fill_between(b.cap,b.low,b.high,color='#bbded9')
ax.plot(b.cap,b.low,color=teal);ax.plot(b.cap,b.high,color=teal)
ax.axvline(5.4202,color=rust,ls='--')
ax.text(5.85,19,'5.42 points',color=rust)
ax.set(xlabel='Maximum local difference (points)',ylabel='Pooled difference (points)',xlim=(0,25))
save('bounds')
fig,ax=plt.subplots(figsize=(8,2.75))
z=pd.read_csv('results/fits.csv').set_index('model')
ax.axvline(0,c=ink,lw=.75)
for i,k in enumerate(['flat','cluster','unit','town']):
    r=z.loc[k];col=teal if r.island_gap>0 else rust
    ax.plot([r.island_gap_low,r.island_gap_high],[i,i],color=col,lw=3)
    ax.scatter(r.island_gap,i,s=49,marker="^" if r.island_gap>0 else "o",color=col)
    ax.text(r.island_gap,i+.18,f'{r.island_gap:+.1f}',color=col,ha='center')
ax.set(yticks=range(4),yticklabels=['No slope','Contextual','Independent','Pooled areas'],xlabel='Graduate minus nongraduate support (points)',xlim=(-40,55),ylim=(-.5,3.6))
save('intervals')
t=pd.read_csv('../../data/research/simulation/trials.csv').query("survey=='off'")
u=t.pivot_table(index=['world','rep'],columns='model',values='abs_error')
d=u.unit_flat-u.unit_trend
fig,ax=plt.subplots(figsize=(8,3))
ax.axvline(0,c=ink,lw=.8)
for i,key in enumerate(['mixed','context','no_preference','simple']):
    q=d.loc[key];col=teal if q.mean()>0 else rust
    ax.scatter(q,i+np.random.default_rng(i).uniform(-.19,.19,len(q)),s=15,color=col,alpha=.48,edgecolors='none')
    ax.scatter(q.mean(),i,s=65,marker='D',color=ink,edgecolors='white')
ax.set(yticks=range(4),yticklabels=['Mixed','Local trend','No preference','Common contrast'],xlabel='Absolute error without slope minus error with slope (points)',ylim=(-.5,3.5))
save('errors')

# Plot the same refitted model for both generators, in percentage points.
pairs=pd.read_csv('results/refit-pairs.csv')
fig,ax=plt.subplots(figsize=(8,4.15))
ax.set_axisbelow(True)
ax.grid(axis='y',color=light,lw=.7)
ax.axvline(0,c=ink,lw=.8,ls='--')
for gen,label,col,shape in [('cluster','Contextual generator',teal,'o'),
                            ('flat','No-slope generator',rust,'^')]:
    q=pairs[pairs.generator==gen]
    ax.scatter(q.contextual,q.contextual_width,s=32,c=col,marker=shape,
               alpha=.68,edgecolor='white',linewidth=.4,label=label)
r=z.loc['cluster']
ax.scatter(r.island_gap,r.width,c=ink,s=190,marker='*',edgecolor='white',lw=.75,zorder=5)
ax.annotate('Observed election',xy=(r.island_gap,r.width+1.4),xytext=(-32,28),
            color=ink,weight='bold',arrowprops=dict(arrowstyle='-',color=ink,lw=1.1))
ax.legend(loc='upper left',ncol=2,bbox_to_anchor=(0,1.15),frameon=False,labelcolor=ink)
ax.set(xlabel='Contextual estimate of the Dalmau gap (points)',
       ylabel='Width of 95% interval (points)',xlim=(-35,54),ylim=(0,86))
save('refit')
