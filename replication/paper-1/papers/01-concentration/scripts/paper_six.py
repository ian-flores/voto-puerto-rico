"""Assemble the six-election panel without imputing early socioeconomic data."""
from pathlib import Path
import pandas as pd,numpy as np
r=Path('public/research');o=r/'paper1'
years=range(2004,2025,4)
d=pd.read_csv(r/'validation/returns.csv')
ids=d.drop_duplicates('name').set_index('name').id
v=pd.read_csv(o/'baseline-precincts.csv').rename(columns={'otros':'other'})
v['id']=v.name.map(ids);assert v.id.notna().all()
v['valid']=v[['PNP','PPD','PIP','PPR','other']].sum(axis=1)
e=v.groupby(['year','id','name'])[['PNP','PPD','PIP','valid']].sum().reset_index()
x=pd.concat([e,d[e.columns]],ignore_index=True).sort_values(['year','id'])
x['pair']=x.PNP+x.PPD
assert len(x)==468 and not x.duplicated(['year','id']).any()
x.to_csv(o/'six-returns.csv',index=False)
u=pd.read_csv(o/'early-units.csv').merge(v[['year','code','id']],on=['year','code'],validate='m:1')
u['type']=np.where(u.unit<70,'ordinary','special')
for k in ['PNP','PPD','PIP','PPR','OTR']:
 a=u.groupby(['year','code'])['GOB_'+k].sum()
 b=v.set_index(['year','code']).sort_index()['other' if k=='OTR' else k]
 assert a.equals(b.astype(int))
z=pd.read_csv(r.parent/'unit_results.csv',low_memory=False)
z=pd.concat([u,z],ignore_index=True).copy()
assert not z.duplicated(['year','code','unit']).any()
keys=[k for k in z if k.startswith('GOB_') and k[4:] not in ['MVT','NVT','BLN','NUL','TOT']]
z['votes']=z[keys].sum(axis=1)
z['H']=z.GOB_PNP+z.GOB_PPD
assert (z.groupby(['year','id']).votes.sum()==x.set_index(['year','id']).valid).all()
z['wt']=100*z.votes/z.groupby('year').votes.transform('sum')
z['sw']=100*z.votes/z.groupby(['year','type']).votes.transform('sum')
for col,by in [('codes',['year','unit']),('streams',['year','type'])]:
 a=z.query('unit>=70') if col=='codes' else z
 g=a.groupby(by)
 res=g[['votes','H','GOB_PNP','GOB_PPD','GOB_PIP','wt','sw','INSCRITOS']].sum()
 res['H_pct']=100*res.H/res.votes
 res['rows']=g.size()
 res.to_csv(o/(col+'.csv'),float_format='%.6f')
 if col=='streams': print(res[['votes','wt','H_pct','rows']].round(3))
# CEE's retrospective table counts named options only (2024 report, p.273).
official=pd.read_csv(o/'cee-retrospective.csv',usecols=['year','PNP','PPD','PIP','named']).set_index('year')
g=z.groupby('year')[['GOB_PNP','GOB_PPD','GOB_PIP','votes','GOB_OTR']].sum()
g.columns=['PNP','PPD','PIP','valid','residual']
g['named']=g.valid-g.residual
for data in [official,g]:data['H_named']=100*(data.PNP+data.PPD)/data.named
compare=pd.concat([official.add_prefix('cee_'),g.add_prefix('archive_'),(g[official.columns]-official).add_prefix('difference_')],axis=1)
compare.to_csv(o/'official.csv')
print(compare.filter(regex='difference').round(6))
out=[]
for yr in years:
 a=z[z.year==yr]
 for k in ['all','ordinary','special']:
  f=a if k=='all' else a[a.type==k]
  votes=f.groupby('id')[keys].sum()
  total=votes.sum(axis=1)
  cand=votes.drop(columns='GOB_OTR')
  h=100*(cand.GOB_PNP+cand.GOB_PPD)/total
  l=100*cand.apply(lambda row:row.nlargest(2).sum(),axis=1)/total
  out.append(pd.DataFrame(dict(year=yr,stream=k,votes=total,H=h,L=l,N=1/(cand.div(cand.sum(axis=1),axis=0)**2).sum(axis=1))))
out=pd.concat(out).reset_index()
out.to_csv(o/'six-streams.csv',index=False)
for k,group in out.groupby('stream'):
 a=group.pivot(index='id',columns='year',values='H')
 print(k,(a.diff(axis=1)<0).sum().to_list(),group.H.isna().sum())
# Exact within-stream versus stream-weight identity for islandwide H.
s=pd.read_csv(o/'streams.csv')
s['w']=s.wt/100
decomp=[]
for start,end in [*( (y-4,y) for y in years if y>2004),(2004,2024)]:
 a,b=[s[s.year==year].set_index('type') for year in [start,end]]
 delta=(b.H_pct-a.H_pct)*(b.w+a.w)/2
 wt=((b.w-a.w)*(b.H_pct+a.H_pct)/2).sum()
 decomp.append(dict(start=start,end=end,ordinary=delta.ordinary,special=delta.special,mix=wt,total=delta.sum()+wt))
print(pd.DataFrame(decomp).round(3))
pd.DataFrame(decomp).to_csv(o/'stream-decomposition.csv',index=False)
for yr,group in v.groupby('year'):group.to_csv(o/f'precincts-{yr}.csv',index=False)
u.to_csv(o/'early-index.csv',index=False)
ea=u.groupby(['year','code','id'])[[k for k in keys if k in u]].sum()
ea['valid']=ea.sum(axis=1)
ea=ea.rename(columns={'GOB_PNP':'PNP','GOB_PPD':'PPD','GOB_PIP':'PIP','GOB_OTR':'residual'}).reset_index()
audit=pd.read_csv(o/'audit.csv')
pd.concat([ea[audit.columns],audit]).to_csv(o/'six-audit.csv',index=False)
# Diagnostic deletion of one 2024 reporting code at a time, leaving 2020 fixed.
def shares(f):
 t=f.groupby('id')[keys].sum()
 votes=t.sum(axis=1)
 return pd.DataFrame(dict(H=100*(t.GOB_PNP+t.GOB_PPD)/votes,L=100*t.drop(columns='GOB_OTR').apply(lambda row:row.nlargest(2).sum(),axis=1)/votes,votes=votes))
prev=shares(z[z.year==2020])
cases=[]
for exc in [[],*[ [n] for n in range(72,81) ],[72,73]]:
 curr=shares(z[(z.year==2024)&~z.unit.isin(exc)])
 cases.append(dict(drop_2024='+'.join(map(str,exc)) or 'none',remaining=curr.votes.sum(),H=np.average(curr.H,weights=curr.votes),divergent=((curr.H<prev.H)&(curr.L>prev.L)).sum()))
print(pd.DataFrame(cases).round(3))
pd.DataFrame(cases).to_csv(o/'code-deletion.csv',index=False)
