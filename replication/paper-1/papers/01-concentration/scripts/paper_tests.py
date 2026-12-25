from pathlib import Path
import numpy as np,pandas as pd,statsmodels.api as sm
r=Path('public/research'); o=r/'paper1'
a=pd.read_csv(o/'six-audit.csv').groupby(['year','id']).sum(numeric_only=True)
d=pd.read_csv(o/'six-returns.csv').set_index(['year','id']).sort_index()
fields=['PNP','PPD','PIP','valid']
assert a.index.equals(d.index) and (a[fields]==d[fields]).all().all()
s=(100*d.pair/d.valid).unstack(0)
named=(100*d.pair/(d.valid-a.residual)).unstack(0)
w=d.valid.unstack(0); w=w/w.sum()
rows=[]
for i,j in [(2004,2008),(2008,2012),(2012,2016),(2016,2020),(2020,2024),(2004,2024)]:
 change=s[j]-s[i];alt=named[j]-named[i]
 within=(change*(w[i]+w[j])/2).sum()
 mix=((w[j]-w[i])*(s[i]+s[j])/2).sum()
 assert np.isclose(within+mix,(s[j]*w[j]-s[i]*w[i]).sum())
 rows.append(dict(start=i,end=j,within=within,mix=mix,net=mix+within,rises=(change>0).sum(),named_rises=(alt>0).sum(),flips=((alt>0)!=(change>0)).sum(),above1=(change>1).sum(),below_minus1=(change< -1).sum(),median=change.median()))
print(pd.DataFrame(rows).round(3).to_string(index=False))
pd.DataFrame(rows).to_csv(o/'decomposition.csv',index=False)
z=s[2024]-s[2020]
parts=pd.DataFrame({'change':z,'named_change':named[2024]-named[2020]})
for p in ['PNP','PPD']:
 v=(d[p]/d.valid*100).unstack(0);parts[p]=v[2024]-v[2020]
parts['name']=d.loc[2024].name
parts.to_csv(o/'components.csv')
print(parts.groupby(z>0)[['PNP','PPD','change']].mean(),(parts.PNP>0).sum(),(parts.PPD<0).sum())
edge=pd.read_csv(r/'neighbors.csv')
i,j=[s.index.get_indexer(edge[c]) for c in edge]
rng=np.random.default_rng(507)
stats=[]
for t,v in [('gain',(z>0).astype(float)),('swing',z)]:
 b=np.array([v.values]+[rng.permutation(v.values) for _ in range(9999)])
 b-=b.mean(1,keepdims=True)
 I=len(s)/len(i)*(b[:,i]*b[:,j]).sum(1)/(b*b).sum(1)
 stats.append(dict(outcome=t,I=I[0],upper=(I>=I[0]).mean()))
print(stats)
pd.DataFrame(stats).to_csv(o/'clustering.csv',index=False)
d=pd.read_csv(r/'validation/returns.csv').set_index(['year','id']).sort_index()
g=pd.read_csv(r/'context/changes.csv').query('end-start==4').sort_values(['start','id'])
keys='jobs business vacancy seasonal burden severe netPR arrival growth aid'.split()
def scale(x):return (x-x.mean())/x.std()
X=g.groupby('start')[keys].transform(scale).to_numpy()
blocks=g.id.map(pd.read_csv(r/'validation/blocks.csv').set_index('id').block)
out=[]
for p in ['pair','PPD','PNP','PIP']:
 y=g[p].values
 control=d.loc[(slice(2012,2020),slice(None)),:].copy()
 control['initial']=100*control[p]/control.valid
 assert (control.index.get_level_values('id')==g.id).all()
 Z=control.groupby(level=0)[['initial','education','poverty','seniors']].transform(scale).values
 D=np.column_stack([X,np.vstack([np.kron(t,np.column_stack([np.ones(78),v])) for t,v in zip(np.eye(3),np.split(Z,3))])])
 fit=sm.OLS(y,D).fit(cov_type='cluster',cov_kwds={'groups':g.id},use_t=True)
 loo=np.array([np.linalg.lstsq(D[blocks!=k],y[blocks!=k],rcond=None)[0] for k in sorted(blocks.unique())])
 last=np.linalg.lstsq(D[-78:,:],y[-78:],rcond=None)[0]
 for k,name in enumerate(keys):
  l,h=fit.conf_int()[k]
  out.append(dict(party=p,key=name,coef=fit.params[k],low=l,high=h,block_min=loo[:,k].min(),block_max=loo[:,k].max(),last=last[k]))
o1=pd.DataFrame(out);print(o1.iloc[[8,10,24]].round(3))
o1.to_csv(o/'sensitivity.csv',index=False)
