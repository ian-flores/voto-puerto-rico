"""Conditional arithmetic of educational differences. All computations use fractions."""
from pathlib import Path
import numpy as np
import pandas as pd
from scipy.optimize import brentq,linprog
import scipy.sparse as sp
root=Path('../../data/research')
out=Path('results')
out.mkdir(exist_ok=True)
def read(name):return pd.read_csv(root/(name+'.csv'))
def save(rows,name):pd.DataFrame(rows).to_csv(out/(name+'.csv'),index=False,float_format='%.8f')
parties=['PIP','PNP','PPD','other']
e=read('unit-ei/estimates').query("group=='degree'")
u=read('unit-ei/inputs')
m=read('ei/inputs').rename(columns={'adults':'adult'})
sur=read('surveys/published').query("wave=='nov' and dimension=='education'").set_index('label').loc[['higher','school']]
q=sur[parties[:3]].copy()
q['other']=sur[['PD','MVC','writein']].sum(axis=1)
tot=q.sum(axis=1).values
h=read('surveys/profile').query("group=='higher'").fraction.item()
H=h*tot[0]/(h*tot[0]+(1-h)*tot[1])
poll=np.subtract(*(q.values/tot[:,None]))
assert np.isclose(poll[0],.15317240929420928)
def inputs(year,level,r):
    z=(m if level=='all' else u).query('year==@year').copy()
    f=z.degree/z.adult
    ok=(z[parties].min(axis=1)>0)&(f>0)&(f<1)
    z=z[ok].copy()
    z['g']=z.valid*(r*f[ok])/(1-f[ok]+r*f[ok])
    if level=='town':z=z.groupby('id')[['valid','g']+parties].sum()
    v=z.valid.values
    assert np.all(v==z[parties].sum(axis=1))
    w=v/v.sum()
    x=z.g.values/v
    y=z[parties].values/v[:,None]
    X=w@x
    baseline=((w*(x-X))@y)/(X*(1-X))
    a=w*x*(1-x)/(X*(1-X))
    lo=-np.minimum(y/(1-x[:,None]),(1-y)/x[:,None])
    hi=np.minimum((1-y)/(1-x[:,None]),y/x[:,None])
    return v,x,y,X,baseline,a,lo,hi
rows=[];caps=[];joint=[];proof=[]
def solve(target):
    # minimize max |local gap|. Each row sums to zero and pooled gaps hit targets.
    n=len(v)
    eye=sp.eye(n*4,format='csr')
    A=sp.hstack([sp.vstack([eye,-eye]),-np.ones((8*n,1))])
    eq=sp.vstack([sp.kron(sp.eye(n),np.ones((1,4))),sp.kron(a[None,:],np.eye(4))])
    res=linprog(np.r_[np.zeros(4*n),1],A,np.zeros(8*n),sp.hstack([eq,np.zeros((n+4,1))]),np.r_[np.zeros(n),target-base],bounds=list(zip(lo.ravel(),hi.ravel()))+[(0,1)],method='highs')
    assert res.success,res.message
    d=res.x[:-1].reshape(n,4)
    p=y+(1-x[:,None])*d
    b=y-x[:,None]*d
    assert min(p.min(),b.min())>=-1e-7 and np.max(abs(d.sum(1)))<1e-7
    assert np.max(abs(p*x[:,None]+b*(1-x[:,None])-y))<1e-7
    assert np.max(abs(base+a@d-target))<1e-7
    assert np.isclose(res.fun,abs(d).max())
    # For any subset of columns the sum cannot exceed their upper limits
    # or the negative lower limits on the complement. One binding cut proves optimality.
    def violation(t):
        upper=np.minimum(hi,t)
        lower=np.maximum(lo,-t)
        worst=-np.inf
        for mask in range(1,15):
            k=np.array([bool(mask & (1<<j)) for j in range(4)])
            cap=np.minimum(upper[:,k].sum(axis=1),-lower[:,~k].sum(axis=1))
            worst=max(worst,(target-base)[k].sum()-a@cap)
        return worst
    assert abs(violation(res.fun))<1e-7 and violation(res.fun-1e-5)>1e-7
    return res.fun,d
for year in (2012,2016,2020,2024):
 for level in ('all','town','unit'):
  for r in (.75,1.,1.25):
    v,x,y,X,base,a,lo,hi=inputs(year,level,r)
    for j,p in enumerate(parties):
        def limits(t):return base[j]+a@np.maximum(lo[:,j],-t),base[j]+a@np.minimum(hi[:,j],t)
        L,U=limits(1)
        assert L<0<U
        tip=brentq(lambda t:limits(t)[int(base[j]<0)],0,1)
        rows.append(dict(year=year,level=level,rate=r,party=p,n=len(v),votes=v.sum(),graduate=100*X,observed=100*np.average(y[:,j],weights=v),sorting=100*base[j],leverage=a.sum(),low=100*L,high=100*U,tip=100*tip))
        if year==2024 and level=='unit' and r==1:
            for t in [0,.025,.05,.075,.1,.15,.25,.5,1]:
                l,h=limits(t)
                caps.append(dict(party=p,cap=100*t,low=100*l,high=100*h))
        if level in ('town','unit') and r==1:
            z=e.query('year==@year and model==@level and party==@p').iloc[0]
            np.testing.assert_allclose([100*L,100*U],[z.possible_low,z.possible_high],atol=1e-6)
    if year!=2024 or level=='town':continue
    targets={'zero':np.zeros(4),'direct':poll,'mid':poll*2/(1+X/H),'nested':poll*H/X}
    if level=='unit' and r==1:
        for label in ['cluster','flat']:
            targets[label]=e.query('year==2024 and model==@label').set_index('party').loc[parties].island_gap.values/100
    for label,target in targets.items():
        cost,d=solve(target)
        joint.append(dict(level=level,rate=r,target=label,minimum=cost*100,**dict(zip(parties,target*100))))
        if level=='unit' and r==1:
            for j,p in enumerate(parties):
                proof.append(dict(target=label,party=p,requested=100*target[j],attained=100*(base+a@d)[j],maximum=100*abs(d[:,j]).max()))
save(rows,'bounds');save(caps,'restrictions');save(joint,'joint');save(proof,'checks')
tr=read('simulation/trials').query("survey=='off'").copy()
g=tr.groupby(['world','model','rep']).agg(mae=('abs_error','mean'),coverage=('covered','mean'),wrong=('wrong','mean')).reset_index()
assert len(g)==800
save(g.groupby(['world','model']).agg(mae=('mae','mean'),coverage=('coverage','mean'),wrong=('wrong','mean')).reset_index(),'simulation')
d=g.pivot(index=['world','rep'],columns='model',values='mae')
dif=d.unit_flat-d.unit_trend
save(dif.groupby(level=0).agg(['mean','sem','min','max']).reset_index(),'paired')
save(e.query("year==2024 and party=='PIP'"),'fits')
save(read('survey-update/results').query("party=='PIP' and group=='degree' and rate==1 and mapping=='nested'"),'update')
# Vote-weighted area slopes and benchmarks, in points per ten percentage points.
area=[]
for y in [2012,2016,2020,2024]:
    for lev in ['unit','town','all']:
        v,x,Y,X,B,a,lo,hi=inputs(y,lev,1.)
        w=v/v.sum()
        for j,p in enumerate(parties):
            beta=10*B[j]/(1-a.sum())
            np.testing.assert_allclose(beta,10*np.polyfit(x,Y[:,j],1,w=np.sqrt(w))[0])
            area.append(dict(year=y,level=lev,party=p,slope=beta))
save(area,'places')

# Analytical relaxation, odds scale and sensitivity to nonconstant participation.
from scipy.special import logit
floors=[]
for rec in joint:
    v,x,Y,X,B,a,lo,hi=inputs(2024,rec['level'],rec['rate'])
    floor=max(abs(rec[p]-100*B[i]) for i,p in enumerate(parties))/a.sum()
    assert floor<=rec['minimum']+1e-6
    floors.append({**rec,'floor':floor,'increment':rec['minimum']-floor})
save(floors,'floors')
grad=[]
for year in range(2012,2025,4):
    v,x,Y,*_=inputs(year,'unit',1)
    for j,p in enumerate(parties):
        b=np.polyfit(x,logit(Y[:,j]),1,w=np.sqrt(v))[0]/10
        grad.append(dict(year=year,party=p,logit=b,odds=np.exp(b)))
save(grad,'odds')
v,x,Y,*_=inputs(2024,'unit',1)
w=v/v.sum()
def sensitivity(x):
    X=w@x
    S=(w*(x-X))@Y[:,0]/(X*(1-X))
    a=w*x*(1-x)/(X*(1-X))
    cap=Y[:,0]/(1-x)
    t=brentq(lambda c:S-a@np.minimum(c,cap),0,1)
    return 100*S,100*t,10*S/(1-a.sum())
scenarios=[]
for sign in [-1,1]:
    r=1+sign*.25*(2*pd.Series(Y[:,0]).rank(pct=True).values-1)
    scenarios.append([sign,*sensitivity(x*r/(1-x+x*r))])
save(pd.DataFrame(scenarios,columns=['direction','sorting','tip','slope']),'turnout')
z=u[u.year==2024].copy()
z=z[(z[parties].min(axis=1)>0)&(z.degree/z.adult).between(0,1,inclusive='neither')].set_index('key')
t=pd.read_csv('inputs/uncertainty.csv')
bg,idx=np.unique(t.bg,return_inverse=True)
D=sp.coo_matrix((t.moe*t.adult/1.645,(t.code,idx)),shape=(max(t.code.max(),z.index.max())+1,len(bg))).tocsr()[z.index]
assert min(D.getnnz(axis=1))>0
rng=np.random.default_rng(7124)
mc=[]
for i in range(500):
    delta=D@rng.normal(size=len(bg))
    mc.append(sensitivity(np.clip(x+delta/z.adult.values,.001,.999)))
save(pd.DataFrame(mc,columns=['sorting','tip','slope']),'uncertainty')
# Hypothetical uncertainty under independent response draws and design effects.
n=read('surveys/sources').query("wave=='nov'").n.item()
prob=q.PIP.values/tot
se=np.sqrt(np.sum(prob*(1-prob)/(n*np.array([h,1-h])*tot/100)))
save([dict(deff=f,halfwidth=196*se*np.sqrt(f)) for f in [1,2,4]],'poll_noise')

# Posterior predictive slopes on the original vote weights and educational margins.
# Only the input draws and re-fit results require the longer compiled likelihood runs.
pred = pd.read_csv('inputs/predictive-slopes.csv')
assert set(pred.model) == {'cluster','flat'} and not pred.duplicated(['model','rep']).any()
np.testing.assert_allclose(pred[parties].sum(axis=1),0,atol=1e-8)
observed = 10*np.polyfit(x,Y,1,w=np.sqrt(v))[0]
summary = []
for name, draw in pred.groupby('model'):
    assert len(draw)==6000
    for j,party in enumerate(parties):
        low,med,high=draw[party].quantile([.025,.5,.975])
        below=int((draw[party]<=observed[j]).sum())
        above=int((draw[party]>=observed[j]).sum())
        extreme=above if observed[j]>=0 else below
        summary.append(dict(model=name,party=party,observed=observed[j],low=low,
                            median=med,high=high,draws=len(draw),at_or_below=below,
                            at_or_above=above,directional=extreme/len(draw)))
save(summary,'slope-check')

# Pair by simulated election. Each row of the paired file holds both fits.
r=pd.read_csv('inputs/refits.csv')
assert len(r)==1600 and r.ess.min()>90
np.testing.assert_allclose(r.groupby(['world','rep','trend'])[['truth','estimate','slope']].sum(),0,atol=1e-7)
paired=[]
for gen, d in r.query("party=='PIP'").groupby('world'):
    assert len(d)==200
    for j,b in d.groupby('rep'):
        b=b.set_index('trend')
        assert set(b.index)=={0,1} and b.slope.nunique()==1 and b.truth.nunique()==1
        expected=pred.query('model==@gen and rep==@j').PIP.item()
        np.testing.assert_allclose(b.slope,expected,atol=1e-8)
        paired.append(dict(generator=gen,rep=j,truth=b.truth[0],slope=b.slope[0],
                           contextual=b.estimate[1],no_slope=b.estimate[0],
                           contextual_width=b.width[1],no_slope_width=b.width[0],
                           reversal=int(b.estimate[1]<0<b.estimate[0])))
save(paired,'refit-pairs')
summary=[]
for gen,d in pd.DataFrame(paired).groupby('generator'):
    row=dict(generator=gen,n=len(d),reversals=d.reversal.sum())
    for k in ['contextual','no_slope','contextual_width','no_slope_width']:
        for label,value in zip(['low','median','high'], d[k].quantile([.025,.5,.975])):
            row[k+'_'+label]=value
    summary.append(row)
save(summary,'refit-summary')

# Reconstruct each survey-margin scenario independently of the archived posteriors.
from composition import margins
refits=pd.read_csv('inputs/composition-refits.csv')
assert len(refits)==103*8 and refits.ess.min()>200
np.testing.assert_allclose(refits.groupby(['scenario','rep','model']).estimate.sum(),0,atol=1e-7)
pp=refits.query("party=='PIP'").pivot(index=['scenario','rep'],columns='model',values='estimate')
rows=[]
for name,i,frac in margins(Path('inputs'),z.reset_index()):
    share=100*w@frac
    b=refits[(refits.scenario==name)&(refits.rep==i)]
    assert len(b)==8
    np.testing.assert_allclose(b.degree_share,share,atol=1e-7)
    S,tip,beta=sensitivity(frac)
    c,f=pp.loc[(name,i),['cluster','flat']]
    rows.append(dict(scenario=name,rep=i,degree_share=share,sorting=S,tip=tip,slope=beta,
                     contextual=c,no_slope=f,reversal=int(c<0<f)))
save(rows,'composition')

# Separate local from municipal variation with identical eligible votes.
v,x,Y,*_=inputs(2024,'unit',1)
np.testing.assert_allclose(v,z.valid)
code=pd.factorize(z.id)[0]
mean=(np.bincount(code,v*x)/np.bincount(code,v))[code]
dev=np.array([x-np.average(x,weights=v),x-mean,mean-np.average(x,weights=v)])
ss=dev**2@v
np.testing.assert_allclose(ss[0],ss[1:].sum())
obs=10*(dev*v)@Y/ss[:,None]
np.testing.assert_allclose(obs[0],ss[1:]@obs[1:]/ss[0])
np.testing.assert_allclose(obs[2],10*np.polyfit(np.bincount(code,v*x)/np.bincount(code,v),
    np.array([np.bincount(code,v*col) for col in Y.T]).T/np.bincount(code,v)[:,None],
    1,w=np.sqrt(np.bincount(code,v)))[0])
fit=pd.read_csv('inputs/municipal-fits.csv')
assert len(fit)==40 and fit.ess.min()>200
rows=[]
with np.load('inputs/municipal-slopes.npz',allow_pickle=False) as sims:
    for (model,scale,seed),g in fit.groupby(['model','scale','seed']):
        a=sims[f'{int(model=="cluster")}_{scale:g}_{seed}']
        assert a.shape==(3000,3,4) and len(g)==4
        np.testing.assert_allclose(a.sum(2),0,atol=1e-8)
        np.testing.assert_allclose(a[:,0],np.einsum('i,nij->nj',ss[1:]/ss[0],a[:,1:]),atol=1e-8)
        for k,term in enumerate(['overall','within','between']):
            for j,name in enumerate(parties):
                b=a[:,k,j]
                L,M,U=np.quantile(b,[.025,.5,.975])
                r=g.set_index('party').loc[name]
                rows.append(dict(model=model,scale=scale,seed=seed,term=term,party=name,
                       fraction=ss[k]/ss[0],observed=obs[k,j],median=M,low=L,high=U,
                       above=int((b>=obs[k,j]).sum()),draws=len(b),gap=r['mean'],
                       gap_low=r.low,gap_high=r.high,ess=r.ess))
save(rows,'municipal')

# Table 8c uses exactly the same elections as Tables 8a and 8b.
from diagnostics import summarize
with np.load('inputs/municipal-diagnostics.npz', allow_pickle=False) as archive:
    diagnostics = summarize(fit, x, mean, Y, parties, archive)
for model in ('cluster', 'flat'):
    base = diagnostics.query('scale==0 and model==@model')
    early = pd.read_csv(out / f'predictive-{model}.csv')
    assert base.statistic.tolist() == early.stat.tolist()
    np.testing.assert_allclose(base.observed, early.observed, atol=1e-10)
save(diagnostics, 'municipal-diagnostics')

trial=pd.read_csv('inputs/refits.csv')
assert set(trial.covered)=={0,1}
coverage=trial.groupby(['world','trend','party']).agg(
    trials=('rep','nunique'),hits=('covered','sum'),coverage=('covered','mean')).reset_index()
assert len(coverage)==16 and (coverage.trials==100).all()
coverage['mcse']=np.sqrt(coverage.coverage*(1-coverage.coverage)/coverage.trials)
save(coverage,'refit-coverage')

# Three compatible respondent weight schedules per group. These are mathematical
# witnesses, not survey records. Keep the published weighted response shares.
poll_rows=[]
for name,size,counts in zip(['higher','school'],[h,1-h],q.values):
    for choice,pct in zip(parties+['other_responses'],[*counts,100-counts.sum()]):
        poll_rows.append([name,choice,size*pct/100])
cells=pd.DataFrame(poll_rows,columns=['group','choice','mass'])
N=int(read('surveys/sources').query("wave=='nov'").n.item())
cells['n']=np.floor(N*cells.mass).astype(int)
cells.loc[(N*cells.mass-cells.n).nlargest(N-cells.n.sum()).index,'n']+=1
assert cells.n.sum()==N and cells.n.min()>1
examples=[]
for share in [0,.25,.5]:
    variance=0
    means=[]
    for name in ['higher','school']:
        weights=[];target=[]
        for r in cells[cells.group==name].itertuples():
            block=np.full(r.n,(1-share)*r.mass/r.n)
            block[0]+=share*r.mass
            np.testing.assert_allclose(block.sum(),r.mass)
            if r.choice!='other_responses':
                weights.extend(block)
                target.extend([int(r.choice=='PIP')]*r.n)
        wgt=np.array(weights)/sum(weights)
        mu=wgt@target
        means.append(mu)
        variance+=np.sum((wgt*(np.array(target)-mu))**2)
    np.testing.assert_allclose(means[0]-means[1],poll[0])
    examples.append(dict(concentration=share,n=N,normalized_gap=100*poll[0],
                         linearized_se=100*np.sqrt(variance)))
save(examples,'poll-identification')
