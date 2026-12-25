"""Run after analyze.py. Same-key historical stage, variable reciprocal endpoint."""
import pandas as pd, numpy as np
from scipy.special import logit
from pathlib import Path
R=Path('../../data/research')
def read(n):return pd.read_csv(n+'.csv')
def save(name,rows):pd.DataFrame(rows).to_csv('results/'+name+'.csv',index=False,float_format='%.8f')
s=read('results/shares').query("party=='PIP' and panel in ['direct','code']").copy()
s['relative']=100*(s.matched/s.full-1)
s['log_odds']=logit(s.matched/100)-logit(s.full/100)
for k in ['mix','within']:s[k+'_mean']=(s[k]+s['reverse_'+k])/2
save('scale',s)
U=read('../../data/research/selection/units')
z=read('../../data/research/evidence').merge(read('inputs/edges'),on=['id','key'])
z=z[z.listed_2012&z.listed_2016&z.label_agrees&z.vtd].copy()
z.local_check=z.local_check.fillna(1)
rows=[]
for crs in ['degrees','32161']:
    cols=['edge','pop','local_check','overlap_pop10','overlap_pop20']+(['area','area_2010_2020','inside_precinct'] if crs=='degrees' else ['local_area','local_first','local_inside'])
    for t in [.80,.90,.95,.98,.99,.995]:
        k=z[z[cols].ge(t).all(axis=1)]
        assert k.end.is_unique and k.key.is_unique
        for year,u in U.groupby('year'):
            m=u[u.key.isin(k.end if year==2024 else k.key)]
            assert len(m)==len(k)
            if t==.98 and crs=='degrees':assert (u.matched==u.index.isin(m.index)).all()
            rows.append(dict(crs=crs,threshold=t,year=year,n=len(m),towns=m.id.nunique(),coverage=100*m.votes.sum()/u.votes.sum(),gap=100*(m.PIP.sum()/m.votes.sum()-u.PIP.sum()/u.votes.sum())))
save('sweep',rows)
rng=np.random.default_rng(55313)
def bench(y,name,u,m):
    n=len(m)
    if name=='town':
        draws=np.column_stack([rng.permuted(np.tile(u.index[u.id==i],(5000,1)),axis=1)[:,:j] for i,j in m.id.value_counts().items()])
    else:draws=np.stack([rng.choice(len(u),n,replace=False) for _ in range(5000)])
    votes=u.votes.values[draws].sum(1)
    def calc(k):
        v=u[k].values
        return 100*(v[draws].sum(1)/votes-v.sum()/u.votes.sum())
    dist=calc('PIP')
    act=100*(m.PIP.sum()/m.votes.sum()-u.PIP.sum()/u.votes.sum())
    order=np.sign(u.PNP.sum()-u.PPD.sum())
    flip=order*(u.PNP-u.PPD).values[draws].sum(1)<0
    return dict(year=y,design=name,n=n,actual=act,mean=dist.mean(),low=np.quantile(dist,.025),high=np.quantile(dist,.975),below=(dist<=act).mean(),flip=flip.mean())
a=read('../01-concentration/tables/early-index')
a['key']=a.code*100+a.unit
a['votes']=a[['GOB_'+p for p in ['PNP','PPD','PIP','PPR','OTR']]].sum(axis=1)
a=a.query("type=='ordinary'").rename(columns=lambda k:k.removeprefix('GOB_')).rename(columns={'INSCRITOS':'registered'})
keys=set(U[U.matched].reference)
a['matched']=a.key.isin(keys)
direct=read('results/six')
allvotes=read('../01-concentration/tables/six-returns')
w=U.query('matched and year==2012').groupby('id').votes.sum()
w/=w.sum()
rows=[];fixed=[]
for y,u in pd.concat([a,U]).groupby('year'):
    u=u.reset_index(drop=True)
    for design in ['uniform','town','direct']:
        m=u[u.key.isin(direct[direct.year==y].key)] if design=='direct' else u[u.matched]
        rows.append(bench(y,design,u,m))
    g=allvotes[allvotes.year==y].set_index('id')
    for p in ['PIP','pair']:
        fixed.append(dict(year=y,party=p,gap=100*(w.dot(g.loc[w.index,p]/g.loc[w.index].valid)-g[p].sum()/g.valid.sum())))
save('random',rows);save('channels',fixed)
rows=[]
for yr in [2004,2008]:
    reg=pd.concat([a.query('year==@yr and matched'),U.query('year==2012 and matched')]).pivot(index=['id','key'],columns='year',values='registered').reset_index()
    for ok,g in reg.groupby(reg.key.isin(direct[direct.year==2012].key)):
        x,y=g[yr].values,g[2012].values
        ix=[np.where(g.id==i)[0] for i in g.id.unique()]
        idx=np.tile(np.arange(len(g)),(5000,1))
        for j in ix:idx[:,j]=rng.permuted(idx[:,j],axis=1)
        null=(y[idx]-y.mean())@(x-x.mean())/(len(g)*x.std()*y.std())
        rows.append(dict(start=yr,direct=ok,n=len(g),r=np.corrcoef(x,y)[0,1],null_mean=null.mean(),null_high=np.quantile(null,.975),singletons=sum(len(j)==1 for j in ix)))
save('placebo',rows)
raw=read('../../data/unit_results').copy()
raw['v']=raw[[k for k in raw if k.startswith('GOB_') and k[4:] not in ['MVT','NVT','BLN','NUL','TOT']]].sum(axis=1)
rows=[]
for y,z in raw.groupby('year'):
    for flag,b in z.groupby(z.code.isin(U.query('year==@y and matched').code)):
        f=b.query("type=='special'")
        rows.append(dict(year=y,present=flag,special=100*f.v.sum()/b.v.sum(),pip=100*f.GOB_PIP.sum()/f.v.sum()))
save('precinct_channels',rows)

# Hide observed ordinary-unit results and allocate the coarser reporting totals
# back to the same destinations. This tests local resolution, not historic maps.
local=[]
for year,frame in U.groupby('year'):
    assert (frame.key//100==frame.code).all()
    keep=(frame.adults>0)&(frame.votes>0)&frame.education.notna()
    u=frame.loc[keep].copy()
    assert u.key.is_unique and np.allclose(u.PIP_pct,100*u.PIP/u.votes,atol=1e-5)
    by=u.groupby('code')
    assert by.id.nunique().max()==1
    pop=u.adults/by.adults.transform('sum')
    predicted=pop*by.PIP.transform('sum')
    valid=pop*by.votes.transform('sum')
    for src,allocated in [('PIP',predicted),('votes',valid)]:
        np.testing.assert_allclose(allocated.groupby(u.code).sum(),by[src].sum())
    obs=100*u.PIP/u.votes
    imputed=100*predicted/valid
    x=u.education
    w=u.votes/u.votes.sum()
    coef=5*w*(x-w@x)/(w@((x-w@x)**2))
    np.testing.assert_allclose(coef@obs,5*np.polyfit(x,obs,1,w=np.sqrt(w))[0])
    def count_distance(est,actual):
        return 50*abs(est-actual).sum()/actual.sum()
    local.append(dict(year=year,units=len(u),precincts=u.code.nunique(),
                      excluded=len(frame)-len(u),coverage=100*u.votes.sum()/frame.votes.sum(),
                      PIP=u.PIP.sum(),votes=u.votes.sum(),
                      pip_distance=count_distance(predicted,u.PIP),
                      valid_distance=count_distance(valid,u.votes),
                      mae=w@abs(imputed-obs),observed_slope=coef@obs,imputed_slope=coef@imputed))
save('interpolation',local)

# Sharp identification region when the early codes cannot establish persistence.
# Only the count of selected units per municipality is retained. All choices
# are distinct and made jointly, allowing the vote denominator to change.
def extreme(groups, direction):
    rate=0.
    for step in range(100):
        win=votes=0
        for counts,k in groups:
            pick=np.argsort(direction*(counts[:,0]-rate*counts[:,1]))[:k]
            n,d=counts[pick].sum(axis=0)
            win+=n
            votes+=d
        new=win/votes
        if abs(rate-new)<1.e-12:
            return 100*new
        rate=new
    raise ArithmeticError('Fractional assignment did not converge')

early=[]
for yr in (2004,2008):
    frame=a[a.year==yr].copy()
    frame['pair']=frame.PNP+frame.PPD
    used=direct[direct.year==yr]
    k=used.groupby('id').size()
    assert k.sum()==51 and len(k)==31
    for party in ('PIP','pair'):
        groups=[(frame.loc[frame.id==town,[party,'votes']].values,qty) for town,qty in k.items()]
        assert all(len(g)>=qty and g[:,1].min()>=0 for g,qty in groups)
        full=100*frame[party].sum()/frame.votes.sum()
        observed=100*used[party].sum()/used.votes.sum()-full
        low=extreme(groups,1)-full
        high=extreme(groups,-1)-full
        assert low<=observed<=high
        end=read('results/shares').query("year==2024 and panel=='direct' and party==@party").gap.item()
        early.append(dict(year=yr,party=party,linked=observed,low=low,high=high,
                          end=end,change=end-observed,change_low=end-high,change_high=end-low))
save('link-bounds',early)
