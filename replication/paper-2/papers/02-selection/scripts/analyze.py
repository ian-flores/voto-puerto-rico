"""Rebuild tables from archived unit returns and the Census overlap extract."""
from pathlib import Path
import numpy as np
import pandas as pd
from scipy.optimize import root
from scipy.special import softmax
out=Path('results')
out.mkdir(exist_ok=True)
def save(rows,name):
    pd.DataFrame(rows).to_csv(out/(name+'.csv'),index=False,float_format='%.8f')
units=pd.read_csv('../../data/research/selection/units.csv')
a=pd.read_csv('../01-concentration/tables/early-index.csv').query("type=='ordinary'").copy()
a['key']=a.code*100+a.unit
a['votes']=a[['GOB_'+k for k in ['PNP','PPD','PIP','PPR','OTR']]].sum(axis=1)
a=a.rename(columns=lambda k:k.removeprefix('GOB_'))
a['reference']=a.key
keys=['id','reference']
def pairs(x):return set(zip(x.id,x.reference))
later=units.query('matched')
base=pairs(later.query('year==2012'))
assert len(base)==182 and all(pairs(g)==base for _,g in later.groupby('year'))
candidates=base.copy()
for y,g in a.groupby('year'):
    print(y,len(pairs(g)&base))
    candidates &= pairs(g)
b=pd.read_csv('inputs/bridge.csv').rename(columns={'key':'reference'})
b=b[[k in candidates for k in zip(b.id,b.reference)]]
print(len(candidates),len(b),b.groupby(['flag00','flag10']).size())
panels={'code':candidates}
for threshold in [90,95,98,99]:
    panels[str(threshold)]=pairs(b[(b.iou>=threshold/100)&(b.overlap>=threshold/100)])
panels['direct']=panels['98'] & pairs(b.query('direct_iou>=.98 and direct_pop>=.98'))
print({k:len(v) for k,v in panels.items()})
save(b,'candidates')
cols=['year','id','key','reference','votes','PNP','PPD','PIP']
d=pd.concat([a[cols],units[cols]],ignore_index=True)
assert not d.duplicated(['year','id','key']).any()
assert d.groupby('year').votes.sum().tolist()==[1958881,1898266,1829428,1552739,1073411,1065658]
d['pair']=d.PNP+d.PPD
parties=['PNP','PPD','PIP','pair']
def share(u,p):return 100*u[p].sum()/u.votes.sum()
def subset(u,keys):return u[[k in keys for k in zip(u.id,u.reference)]]
rows=[];geo=[];loo=[]
for name,keys0 in dict(panels,main=base).items():
    for y,u in d.groupby('year'):
        if y<2012 and name=='main':continue
        m=subset(u,keys0)
        if not len(m):continue
        assert len(m)==len(keys0)
        t=u.groupby('id')[parties+['votes']].sum()
        s=m.groupby('id')[parties+['votes']].sum()
        r=t.loc[s.index]
        w=s.votes/s.votes.sum()
        tv=50*(w.reindex(t.index,fill_value=0)-t.votes/t.votes.sum()).abs().sum()
        for p in parties:
            M,W,R,A=share(s,p),100*w.dot(r[p]/r.votes),share(r,p),share(t,p)
            U=100*(t[p].sum()-s[p].sum())/(t.votes.sum()-s.votes.sum())
            reverse=100*(r.votes/r.votes.sum()).dot(s[p]/s.votes)
            rows.append(dict(panel=name,year=y,party=p,n=len(m),towns=len(s),units=len(u),votes=m.votes.sum(),pct=100*m.votes.sum()/u.votes.sum(),tv=tv,matched=M,other=U,full=A,gap=M-A,within=M-W,mix=W-R,omitted=R-A,standardized=reverse,reverse_within=reverse-R,reverse_mix=M-reverse))
            for town in s.index:
                loo.append([name,y,p,town,share(s.drop(town),p)-share(t.drop(town),p)])
            if name=='main':
                for town in s.index:
                    geo.append([y,p,town,100*(w[town]-r.votes[town]/r.votes.sum())*(r.loc[town,p]/r.votes[town]-R/100)])
save(rows,'shares')
save(pd.DataFrame(loo,columns=['panel','year','party','id','gap']),'deletions')
save(pd.DataFrame(geo,columns=['year','party','id','mix']),'towns')
save(subset(d,panels['98']).astype(int).sort_values(['id','reference','year']),'intermediate')
# Fixed municipal tilts and early registration diagnostics.
fixed=[]
for label,K in [('four',base),('bridge',panels['98']),('direct',panels['direct'])]:
    origin=subset(d.query('year==2012'),K).groupby('id').votes.sum()
    w=origin/origin.sum()
    for y,u in d.groupby('year'):
        t=u.groupby('id')[parties+['votes']].sum()
        for p in parties:
            full=share(t,p)
            fixed.append([label,y,p,full,100*w.dot(t.loc[w.index,p]/t.loc[w.index].votes)-full])
save(pd.DataFrame(fixed,columns=['panel','year','party','full','fixed_gap']),'fixed')
reg=pd.concat([a.rename(columns={'INSCRITOS':'registered'}),units],ignore_index=True)
reg=subset(reg,panels['98']).pivot(index=['id','reference'],columns='year',values='registered')
for y in [2008,2012]:
    reg[str(y)+'_ratio']=reg[y]/reg[y-4]
save(reg.reset_index(),'registration')
keep=reg[(reg['2008_ratio'].between(.8,1.25))&(reg['2012_ratio'].between(.8,1.25))]
print('registration filter',len(keep))
sub=subset(d,set(keep.index))
save([dict(year=y,n=len(u),**{p:share(u,p)-share(d[d.year==y],p) for p in parties}) for y,u in sub.groupby('year')],'continuity')
# Audit six-margin balance, transfer the 2012 adjustment to later years and refit slopes.
X=['education','poverty','seniors','owners','unemployment']
trim=[];cal=[];slopes=[];sims=[];balance=[]
rng=np.random.default_rng(72024)
boot=rng.multinomial(78,np.ones(78)/78,size=5000)
def slope(g):
    x=np.column_stack([np.ones(len(g)),g[X].values/5])
    y=g[['PIP_pct','PNP_pct','PPD_pct']].values
    cluster=pd.get_dummies(g.id,dtype=float).reindex(columns=sorted(units.id.unique()),fill_value=0).values
    def prod(z):return (boot@(cluster.T@(x[:,:,None]*z[:,None,:]).reshape(len(g),-1))).reshape(len(boot),6,-1)
    return np.linalg.lstsq(x,y,rcond=None)[0][1],np.linalg.solve(prod(x),prod(y))[:,1,:]
for y,u in units.groupby('year'):
    g=u[u.complete]
    m=g[g.matched].sort_values('reference')
    assert len(m)==182
    for k in X+['registered']:
        a1=m[k];a2=u[~u.matched][k].dropna()
        balance.append([y,k,a1.mean(),a2.mean(),(a1.mean()-a2.mean())/np.sqrt((a1.var()+a2.var())/2)])
    def design(v):return np.column_stack([v[X],np.log(v.registered)])
    z=design(g)
    target=np.average(z,axis=0,weights=g.votes)
    q=(design(m)-target)/z.std(0)
    def weights(b):return softmax(np.log(m.votes.values)+q@b)
    fit=root(lambda b:weights(b)@q,np.zeros(6))
    w=weights(fit.x)
    assert np.max(abs(w@q))<1e-7
    for name,z0 in [('base',m.votes.values),('balanced',w),('cap2',np.minimum(w,.02)),('cap3',np.minimum(w,.03))]:
        z0=z0/z0.sum()
        town=pd.Series(z0).groupby(m.id.values).sum().values
        trim.append(dict(year=y,weights=name,ess=1/(z0@z0),town_ess=1/(town@town),gap=z0@m.PIP_pct.values-share(g,'PIP'),imbalance=abs(z0@q).max()))
    if y==2012:
        multipliers=pd.Series(w/m.votes.values,index=m.reference)
    transfer=m.votes.values*multipliers.loc[m.reference].values
    transfer/=transfer.sum()
    draws=np.stack([rng.choice(len(u),182,replace=False) for _ in range(5000)])
    sm,bm=slope(g[g.matched]);sa,ba=slope(g)
    for j,p in enumerate(['PIP','PNP','PPD']):
        truth=share(g,p)
        rates=m[p+'_pct'].values
        cal.append([y,p,len(g),share(m,p)-truth,w@rates-truth,transfer@rates-truth,1/(w@w),1/(transfer@transfer),100*w.max()])
        slopes.append([y,p,sm[j],sa[j],sm[j]-sa[j],*np.quantile(bm[:,j]-ba[:,j],[.025,.975])])
        shares=100*u[p].values[draws].sum(1)/u.votes.values[draws].sum(1)
        sims.append([y,p,*np.quantile(shares,[.025,.975])])
for name,x,names in [('balance',balance,'year trait selected other smd'),('calibration',cal,'year party n raw adjusted transfer ess transfer_ess max_pct'),('slopes',slopes,'year party matched full gap low high'),('draws',sims,'year party low high')]:
    save(pd.DataFrame(x,columns=names.split()),name)
six=subset(d,panels['direct']).astype(int).sort_values(['id','reference','year'])
assert len(six)==306 and six.id.nunique()==31
assert not b.loc[(b.iou>=.98)&(b.overlap>=.98)].duplicated(['id','oldkey']).any()
save(six,'six')
save([dict(year=y,n=len(u),**{p:share(u,p)-share(d[d.year==y],p) for p in parties}) for y,u in subset(sub,panels['direct']).groupby('year')],'direct_stable')
# Test whether a fixed municipal distribution can account for the time profile.
# Distance in share is bounded by TV times the observed range.
rows=[]
for label,K in [('four',base),('direct',panels['direct'])]:
    for y,g in d.groupby('year'):
        if label=='four' and y<2012:continue
        t=g.groupby('id')[parties+['votes']].sum()
        v=subset(g,K).groupby('id').votes.sum().reindex(t.index,fill_value=0)
        delta=v/v.sum()-t.votes/t.votes.sum()
        for p in parties:
            rate=100*t[p]/t.votes
            bound=.5*abs(delta).sum()*(rate.max()-rate.min())
            rows.append([label,y,p,rate.max()-rate.min(),bound,delta.dot(rate),delta.dot(rate)/bound])
save(pd.DataFrame(rows,columns=['panel','year','party','range','bound','composition','fraction']),'bounds')

save(trim,'trimming')
