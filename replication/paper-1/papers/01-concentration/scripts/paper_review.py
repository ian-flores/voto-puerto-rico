"""Adversarial reaggregation and specification tests for working paper 01."""
from pathlib import Path
import pandas as pd,numpy as np
import statsmodels.api as sm
from scipy.spatial import distance_matrix
from shapely.geometry import shape
import json
r=Path('public/research');o=r/'paper1'
raw=pd.read_csv(r.parent/'unit_results.csv',usecols=lambda k:k in ['year','id','code','unit','type'] or k.startswith('GOB_'))
raw=pd.concat([pd.read_csv(o/'early-index.csv'),raw],ignore_index=True)
assert raw.duplicated(['year','code','unit']).sum()==0
assert (raw.type.eq('ordinary')==(raw.unit<70)).all()
keys=['GOB_'+k for k in 'PNP PPD PIP MVC PD MOL MUS PPT PPR IND IND_1 IND_2'.split() if 'GOB_'+k in raw]
old=pd.read_csv(o/'competition.csv').query('id>0').set_index(['year','id']).sort_index()
allrows=raw.groupby(['year','id'])[keys+['GOB_OTR']].sum()
assert (allrows.sum(axis=1)==old.valid).all()
def scores(v,mode):
 a=v[keys].copy()
 if mode=='grouped':a.GOB_PIP+=a.pop('GOB_MVC')
 total=v.sum(axis=1) if mode!='named' else a.sum(axis=1)
 h=a.GOB_PNP+a.GOB_PPD
 top=np.sort(a.values,axis=1)[:,-2:].sum(axis=1)
 if mode=='territory':top=a[a.sum().nlargest(2).index].sum(axis=1)
 return pd.DataFrame(dict(H=100*h/total,L=100*top/total,N=a.sum(axis=1)**2/(a*a).sum(axis=1),votes=total))
for y in [2004,2008,2012,2016,2020,2024]:
 x=scores(allrows.loc[y],'all')
 assert np.allclose(x[['H','L','N']],old.loc[y][['old','leaders','enc']])
summ=[];flags={}
for mode in ['all','named','grouped','territory','ordinary','special']:
 b=raw[raw.type==mode].groupby(['year','id'])[keys+['GOB_OTR']].sum() if mode in ['ordinary','special'] else allrows
 x,y=[scores(b.loc[t],mode) for t in [2020,2024]]
 assert len(x)==len(y)==78 and min(x.votes.min(),y.votes.min())>0
 diff=y-x
 for tol in ([0,.25,.5,1,2] if mode in ['all','grouped','named'] else [0]):
  flag=(diff.H < -tol)&(diff.L>tol)
  flags[mode+str(tol)]=flag
  summ.append(dict(mode=mode,threshold=tol,municipalities=flag.sum(),vote_share=100*y.votes[flag].sum()/y.votes.sum(),total_votes=y.votes.sum(),N_fell=((diff.N<0)&flag).sum(),overlap=(flag&flags['all0']).sum()))
pd.DataFrame(flags).to_csv(o/'classifications.csv')
z=pd.DataFrame(summ);print(z.round(2).to_string(index=False));z.to_csv(o/'challenges.csv',index=False)
# alternative symmetric nearest-neighbor graphs and land-only graph
xy=np.array([np.array(shape(g).centroid.coords[0])*[.95,1] for k,g in sorted(json.loads((o/'map.json').read_text()).items())])
a=pd.read_csv(o/'divergence.csv',index_col='id').sort_index()
edges=pd.read_csv(r/'neighbors.csv')
res=[]
for k in [0,3,5,8]:
 if k==0:
  d=a.drop([72049,72147])
  i,j=[d.index.get_indexer(edges[c]) for c in edges]
 else:
  d=a
  A=np.zeros((len(d),len(d)),int)
  for m,idx in enumerate(distance_matrix(xy,xy).argsort(axis=1)[:,1:k+1]):A[m,idx]=1
  i,j=np.where(np.triu(A+A.T)>0)
 rng=np.random.default_rng(507)
 for variable in ['opposite','leaders_change','fixed_change']:
  val=d[variable].to_numpy(float)
  b=np.array([val]+[rng.permutation(val) for _ in range(9999)])
  b-=b.mean(1,keepdims=True)
  I=len(d)/len(i)*(b[:,i]*b[:,j]).sum(1)/(b*b).sum(1)
  res.append(dict(neighbors=k,edges=len(i),variable=variable,I=I[0],upper=(I>=I[0]).mean()))
pd.DataFrame(res).to_csv(o/'graph-tests.csv',index=False)
print(pd.DataFrame(res).query("variable=='opposite'"))
# Pool counts before calculating shares. Do not assume the same pair leads each subset.
summary=[]
for (yr,typ),g in raw[raw.year>=2020].groupby(['year','type']):
 v=g.groupby('id')[keys+['GOB_OTR']].sum()
 sc=scores(v,'all')
 island=scores(pd.DataFrame([v.sum()]),'all').iloc[0]
 summary.append(dict(year=yr,subset=typ,min_votes=sc.votes.min(),**island.to_dict()))
print(pd.DataFrame(summary));pd.DataFrame(summary).to_csv(o/'subsets.csv',index=False)
# Pooled within-wave standardized OLS, clustered by municipality. Sensitivity only.
g=pd.read_csv(r/'context/changes.csv').query('end-start==4').sort_values(['start','id'])
panel=pd.read_csv(r/'context/panel.csv')
g=g.merge(panel, left_on=['id','start'],right_on=['id','year'],suffixes=('','_base'),validate='1:1').sort_values(['start','id'])
cols='jobs business vacancy seasonal burden severe netPR arrival growth aid'.split()
def zscore(x):return (x-x.mean())/x.std()
spec=[]
for p,key in [('pair','growth'),('PPD','jobs')]:
 for mode in ['main','no_initial','no_ratios','fixed_denominators','equal_earlier','vote_weighted','simple']:
  v=g.copy()
  if mode=='fixed_denominators':
   for k in ['jobs','business']:v[k]+=(v[k+'_base']+v[k])*v.growth/100
  controls=['education','poverty','seniors']+([] if mode=='no_initial' else [p+'_base'])
  ks=[k for k in cols if mode!='no_ratios' or k not in ['jobs','business'] or k==key]
  if mode=='simple':ks=[key]
  X=v.groupby('start')[ks].transform(zscore)
  Z=v.groupby('start')[controls].transform(zscore)
  periods=pd.get_dummies(v.start,dtype=float)
  if mode=='equal_earlier':periods=periods.iloc[:,:2]
  base=sm.add_constant(Z).to_numpy()
  D=np.column_stack([X]+[base*col[:,None] for col in periods.values.T])
  mask=v.start.lt(2020) if mode=='equal_earlier' else np.ones(len(v),bool)
  w=v.valid/v.groupby('start').valid.transform('mean') if mode=='vote_weighted' else pd.Series(1.,index=v.index)
  fit=sm.WLS(v[p].values[mask],D[mask],weights=w[mask]).fit(cov_type='cluster',cov_kwds={'groups':v.id[mask]},use_t=True)
  j=ks.index(key);l,h=fit.conf_int()[j]
  spec.append(dict(outcome=p,key=key,mode=mode,n=int(fit.nobs),coefficient=fit.params[j],low=l,high=h))
s=pd.DataFrame(spec);print(s.round(3).to_string(index=False));s.to_csv(o/'specifications.csv',index=False)
# Longer baseline. Compare name-grouped municipalities only, with no precinct crosswalk.
hist=pd.read_csv(o/'baseline-precincts.csv')
sh={}
for y in [2004,2008]:
 x=hist[hist.year==y].groupby('name')[['PNP','PPD','PIP','PPR','otros']].sum()
 assert set(x.index)==set(a.name)
 assert (x[['PNP','PPD']].min(axis=1)>x[['PIP','PPR']].max(axis=1)).all()
 sh[y]=100*(x.PNP+x.PPD)/x.sum(axis=1)
 print(y,100*(x.PNP+x.PPD).sum()/x.sum().sum())
h=pd.DataFrame(sh).join(pd.read_csv(o/'six-returns.csv').assign(pct=lambda t:100*t.pair/t.valid).pivot(index="name",columns="year",values="pct").rename(columns=str)[['2012','2016','2020','2024']])
h.to_csv(o/'extended.csv')
print((h.diff(axis=1)<0).sum(), 'vs 2008', (h['2024']<h[2008]).sum())
earlier=hist.groupby(['name','year'])[['PNP','PPD','PIP','PPR']].sum()
named=(100*(earlier.PNP+earlier.PPD)/earlier.sum(axis=1)).unstack()
named[2012]=scores(allrows.loc[2012],'named').set_index(a.name).H
assert named.notna().all().all()
print((named.diff(axis=1)<0).sum(),h.diff(axis=1).min(),h.diff(axis=1).max())
named.to_csv(o/'baseline-named.csv')
# Diagnostic null: condition on where the historical pair actually lost ground.
d=a.loc[a.fixed_change<0].copy()
isneg=set(d.index)
e=edges.loc[edges.id.isin(isneg)&edges.neighbor.isin(isneg)]
i,j=[d.index.get_indexer(e[k]) for k in ['id','neighbor']]
rng=np.random.default_rng(507)
f=d.opposite.to_numpy(bool)
M=np.array([f]+[rng.permutation(f) for _ in range(9999)])
both=(M[:,i]&M[:,j]).sum(1)
cond=pd.DataFrame([dict(eligible=len(d),positive=f.sum(),edges=len(i),observed=both[0],expected=both[1:].mean(),upper=(both>=both[0]).mean())])
cond.to_csv(o/'conditional.csv',index=False);print(cond)
