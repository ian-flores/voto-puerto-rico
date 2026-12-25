from pathlib import Path
import pandas as pd,numpy as np,statsmodels.api as sm
from statsmodels.stats.multitest import multipletests
out=Path('public/research/context')
def read(name):return pd.read_csv(out/(name+'.csv'),dtype={'id':str,'municipality':str,'origin':str,'destination':str})
d=read('../validation/returns').merge(read('survey'),on=['year','id'],validate='1:1').copy()
m=read('internal2011')
first=d.year==2012
assert (d.loc[first,'id'].map(m.groupby('destination').movers.sum())==d.loc[first,'B07003PR_010']).all()
d['internal_out']=d.B07403PR_010.fillna(d.id.map(m.groupby('origin').movers.sum()).where(first))
assert (d.groupby('year').internal_out.sum()==d.groupby('year').B07003PR_010.sum()).all()
den=d.B07003PR_001/1000
d['arrival']=d.B07003PR_013/den
d['departure']=d.B07403PR_013/den
d['netUS']=d.arrival-d.departure
d['netPR']=(d.B07003PR_010-d.internal_out)/den
d['vacancy']=100*d.B25002_003/d.B25002_001
d['seasonal']=100*d.B25004_006/d.B25002_001
rent=d.B25070_001-d.B25070_011
d['burden']=100*d[['B25070_%03d'%i for i in range(7,11)]].sum(axis=1)/rent
d['severe']=100*d.B25070_010/rent
for k in ['population','jobs']:
 v=read(k)
 if k=='jobs':v=v[v.own_code==0]
 d=d.merge(v.rename(columns={'year':'survey_end'}),on=['survey_end','id'],validate='1:1').copy()
d['jobs']=1000*d.annual_avg_emplvl/d.population
d['business']=1000*d.annual_avg_estabs/d.population
a=read('obligations')
agg=a.groupby(['year','municipality']).federalShareObligated.sum()
d['dollars']=[agg.get((y,i),0) for y,i in zip(d.year,d.id)]
assert len(d)==312
parties=['PIP','PNP','PPD','pair']
for p in parties:d[p]=100*d[p]/d.valid
keys=['jobs','business','vacancy','seasonal','burden','severe','netPR','arrival','departure','netUS']
d=d.sort_values(['id','year'])
panel=d[['id','name','year','survey_end','population','dollars','internal_out']+keys+parties+['education','poverty','seniors','valid']].copy()
panel.to_csv(out/'panel.csv',index=False)
rows=[]
models=[]
for start,end in [(2012,2016),(2016,2020),(2020,2024),(2012,2024)]:
 b=panel[panel.year==start].set_index('id')
 e=panel[panel.year==end].set_index('id')
 diff=e[keys+parties]-b[keys+parties]
 diff['growth']=100*(e.population/b.population-1)
 diff['aid']=panel[panel.year.between(start+1,end)].groupby('id').dollars.sum()/b.population
 for k in keys+['growth','aid']:
  x=diff[k]
  if x.isna().all() and k in ['departure','netUS'] and start==2012:continue
  assert np.isfinite(x).all()
  for p in parties:
   ctrl=b[[p,'education','poverty','seniors']]
   Z=sm.add_constant(ctrl.assign(x=(x-x.mean())/x.std()))
   y=diff[p]
   fit=sm.OLS(y,Z).fit(cov_type='HC3',use_t=True)
   lo,hi=fit.conf_int().loc['x']
   loo=sm.OLS(y,Z).fit().get_influence().params_not_obsi[:,-1]
   models.append(dict(start=start,end=end,party=p,key=k,n=len(y),sd=x.std(),r=x.corr(y),coef=fit.params.x,low=lo,high=hi,p=fit.pvalues.x,loo_min=min(loo),loo_max=max(loo)))
 rows.append(diff.assign(start=start,end=end,name=b.name).reset_index())
results=pd.DataFrame(models)
results['q']=multipletests(results.p,method='fdr_bh')[1]
changes=pd.concat(rows)
results.to_csv(out/'models.csv',index=False)
changes.to_csv(out/'changes.csv',index=False)
h=read('assistance').groupby(['municipality','disasterNumber']).totalApprovedIhpAmount.sum().reset_index()
rc=read('reconciliation').groupby(['year','scope']).federalShareObligated.sum().unstack().reset_index()
print(rc,results.nsmallest(5,'q').round(4).to_string(index=False),sep='\n')
print(len(results),sum(results.q<.05))
(out/'data.js').write_text('const socio={'+','.join(k+':'+v.to_json(orient='records') for k,v in dict(models=results,changes=changes,levels=panel,events=h,coverage=rc).items())+'}')
