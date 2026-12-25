import matplotlib as mpl
mpl.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon,Patch
import pandas as pd,numpy as np,json
from pathlib import Path
p=Path('public/research/paper1')
g=json.loads((p/'map.json').read_text())
d=pd.read_csv(p/'components.csv',index_col='id')
assert len(g)==len(d)==78
mpl.rcParams.update({'font.size':10,'text.color':'#1c333c','axes.labelcolor':'#1c333c','svg.fonttype':'path','svg.hashsalt':'pr1','pdf.fonttype':42})
def save(fig,k):
 for fmt in ['svg','pdf','png']:fig.savefig(p/(k+'.'+fmt),dpi=300,bbox_inches='tight',pad_inches=.1)
 plt.close(fig)
colors=['#7f3219','#c86737','#f3c293','#e6e9e8','#81c8c1','#006260']
fig,ax=plt.subplots(figsize=(8.4,3.7))
for k,v in g.items():
 value=d.loc[int(k),'change']
 c=colors[np.searchsorted([-5,-2,-1,1,2],value)]
 for ring in ([v['coordinates']] if v['type']=='Polygon' else v['coordinates']):
  ax.add_patch(Polygon(ring[0],facecolor=c,edgecolor='white',lw=.55))
ax.autoscale();ax.set_xlim(-67.32,-65.17);ax.set_ylim(17.85,18.55);ax.set_aspect(1.05);ax.axis('off')
ax.legend(handles=[Patch(facecolor=c,label=l) for c,l in zip(colors,['< −5','−5 to −2','−2 to −1','−1 to +1','+1 to +2','> +2'])],loc='upper center',bbox_to_anchor=(.5,.01),ncol=6,frameon=False,columnspacing=1.2,handlelength=1.4)
save(fig,'map')
fig,ax=plt.subplots(figsize=(8,3.7))
xx=-d.PPD; yy=d.PNP
ax.plot([0,16],[0,16],color='#415660',lw=1,ls='--')
for keep,color,marker in [(yy>xx,colors[-1],'^'),(yy<=xx,colors[1],'o')]:
 ax.scatter(xx[keep],yy[keep],c=color,marker=marker,s=34,edgecolors='white',lw=.5)
for n,x,y in [('Adjuntas',4,8.8),('San Sebastián',12.2,-1.1)]:
 i=d[d.name==n].index[0]
 ax.annotate(n,(xx[i],yy[i]),xytext=(x,y),arrowprops=dict(arrowstyle='-',lw=.7))
ax.text(2,14,'Combined share rose',color=colors[-1]);ax.text(12,3,'Combined share fell',color=colors[0])
ax.set(xlabel='PPD loss (percentage points)',ylabel='PNP gain (percentage points)',xlim=(0,18),ylim=(-2,18))
ax.set_yticks(range(0,19,3));ax.spines[['top','right']].set_visible(False)
save(fig,'offset')
a=pd.read_csv(p/'divergence.csv').sort_values('fixed_change')
fig,ax=plt.subplots(figsize=(8.5,4.1))
ax.axvline(0,c='#708182',lw=.85);ax.axhline(0,c='#708182',lw=.85)
ax.plot([-12,9],[-12,9],c='#9ca6ac',lw=.9,ls='--')
for f,c,m in [(True,'#ad481b','^'),(False,'#006260','o')]:
 z=a[a.opposite==f];ax.scatter(z.fixed_change,z.leaders_change,c=c,marker=m,s=35,alpha=.88,edgecolors='white',lw=.45)
for n,x,y in [('San Juan',-12,23),('San Sebastián',-14,-10),('Culebra',-11,10)]:
 v=a[a.name==n].iloc[0]
 ax.annotate(n,(v.fixed_change,v.leaders_change),xytext=(x,y),arrowprops=dict(arrowstyle='-',lw=.7))
ax.text(-17.4,17,'Old pair down, leaders up\n29 municipalities',color='#993e1b')
ax.text(1.2,20,'Both up\n27 municipalities',color='#006260')
ax.text(1.2,-8,'No observations',color='#526878')
ax.text(-17.4,-5,'Both down · 22',color='#006260')
ax.set(xlim=(-18,10),ylim=(-13,27),xlabel='Change in PNP + PPD share (points)',ylabel='Change in local top-two share (points)')
ax.spines[['top','right']].set_visible(False)
save(fig,'divergence')
fig,ax=plt.subplots(figsize=(8,2.15))
totals=pd.read_csv(p/'decomposition.csv').iloc[:5]
for i,v in enumerate(totals.itertuples()):
 n=78-v.rises
 ax.barh(4-i,78,color='#e0eeee',height=.55)
 ax.barh(4-i,n,color='#096c63',height=.55)
 ax.text(-2,4-i,f'{v.start}–{v.end}',ha='right',va='center')
 ax.text(80,4-i,f'{n} / 78',va='center')
ax.set_xlim(-18,91);ax.axis('off')
save(fig,'declines')
fig,ax=plt.subplots(figsize=(8.3,3.35))
c=pd.read_csv(p/'competition.csv').query('id==0')
ax.plot(c.year,c.leaders,color='#b14f1e',ls='--',lw=2.7,marker='o',ms=8,label='Two leading options')
ax.plot(c.year,c.old,color='#005e58',lw=1.7,marker='o',ms=5,label='PNP + PPD')
for v in c.itertuples():
 ax.text(v.year,v.old+(2 if v.year<2024 else -3.3),f'{v.old:.1f}',ha='center')
ax.text(2024,74,f'{c.leaders.iloc[-1]:.1f}',ha='center',color='#b14f1e')
ax.set_xticks(c.year);ax.set_yticks([60,70,80,90,100]);ax.set_ylim(56,102);ax.set_xlim(2002.9,2025.1);ax.set_ylabel('Share of counted votes (%)')
ax.legend(frameon=False,loc='lower left')
ax.spines[['top','right']].set_visible(False)
save(fig,'timeline')

c=pd.read_csv(p/'coverage.csv')
fig,ax=plt.subplots(figsize=(8.4,2.8))
ax.step(c.threshold,c.votes,where='post',color='#006260',lw=2)
ax.axhline(50,color='#883a1b',ls='--')
ax.set(xlabel='Minimum change on both measures (points)',ylabel='2024 vote coverage (%)',xlim=(0,2),ylim=(0,60))
ax.spines[['top','right']].set_visible(False)
save(fig,'coverage')
