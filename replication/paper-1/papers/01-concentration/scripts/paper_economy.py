from pathlib import Path
import numpy as np,pandas as pd,statsmodels.api as sm
r=Path('public/research');o=r/'paper1'
later=pd.read_csv(r/'context/jobs.csv').query('own_code==0').merge(pd.read_csv(r/'context/population.csv'),on=['year','id'],validate='1:1')
early=pd.read_csv(o/'early-economy.csv')
x=pd.concat([early,later[early.columns]],ignore_index=True)
x.year+=1
v=pd.read_csv(o/'six-returns.csv').merge(x,on=['year','id'],validate='1:1').sort_values(['id','year'])
v['jobs']=v.annual_avg_emplvl*1000/v.population
v['estabs']=v.annual_avg_estabs*1000/v.population
outcomes=['pair','PNP','PPD','PIP']
v[outcomes]=v[outcomes].div(v.valid,axis=0)*100
v.to_csv(o/'economic-levels.csv',index=False)
p=v.groupby('id').shift()
d=v[['year','id','name']].copy()
d['growth']=100*(v.population/p.population-1)
for k in ['jobs','estabs']+outcomes:d[k]=v[k]-p[k]
for k in outcomes:d[k+'_start']=p[k]
for k,col in [('jobs','annual_avg_emplvl'),('estabs','annual_avg_estabs')]:
 d[k+'_fixed']=1000*(v[col]-p[col])/p.population
d=d[d.year>2004].copy()
assert len(v)==468 and len(d)==390 and not d.isna().any().any()
d.to_csv(o/'economic-changes.csv',index=False)
records=[]
for k in outcomes:
 for scope in ['full','fixed','same vintage','2012 onward','pre-2024','no initial','2008','2012','2016','2020','2024']:
  frame=d[d.year==int(scope)] if scope.isdigit() else d[d.year>=2016] if scope=='2012 onward' else d[d.year<2024] if scope=='pre-2024' else d
  if scope=='same vintage':frame=d[d.year.isin([2008,2016,2020])]
  keys=['growth','jobs','estabs'] if scope!='fixed' else ['growth','jobs_fixed','estabs_fixed']
  scaled=frame.groupby('year')[keys+[k+'_start']].transform(lambda s:(s-s.mean())/s.std())
  t=pd.get_dummies(frame.year,dtype=float)
  D=np.column_stack([scaled[keys],t]+([] if scope=='no initial' else [t.mul(scaled[k+'_start'],axis=0)]))
  fit=sm.OLS(frame[k].values,D).fit(cov_type='cluster',cov_kwds={'groups':frame.id},use_t=True)
  for j,key in enumerate(keys):
   low,high=fit.conf_int()[j]
   records.append(dict(outcome=k,scope=scope,indicator=key,n=len(frame),coef=fit.params[j],low=low,high=high))
a=pd.DataFrame(records)
a.to_csv(o/'economic-models.csv',index=False)
print(a.query("outcome=='pair' and (indicator=='growth' or scope=='full')").round(3).to_string(index=False))
