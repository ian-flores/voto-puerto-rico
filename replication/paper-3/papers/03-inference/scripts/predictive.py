"""Fit from repo root after make build. Continuous-share posterior predictive checks."""
import os,sys
os.environ['OPENBLAS_NUM_THREADS']='1'
import numpy as np,pandas as pd
import scipy.stats as stats
from scipy.special import softmax
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
sys.path.insert(0,str(Path('build').resolve()))
import unit_ei as ui
from ei import H,split,parties
from survey_update import posterior
out=Path('papers/03-inference/results')
raw=pd.read_csv('data/research/unit-ei/inputs.csv')
def fit(args):
    year,model=args
    df=raw[raw.year==year]
    seed=100*year+models.index(model)
    draws,w,components,gaps=ui.fit(df,'degree',model,seed,power=11,extended=True,diagnostics=True)
    mu=np.stack([c[0] for c in components[1:]])
    idx=np.linalg.norm(draws[:,None,:]-mu,axis=2).argmin(axis=1)
    a,_=ui.prepare(df,'degree',model)
    v=a.valid.values.astype(float)
    x=a.margin.values/v
    y=a[parties].values/v[:,None]
    lp=ui.build(y,x,a.id.values,1.5 if model=='wide' else .75,model not in ('town','unit'),v,model!='flat')
    log,d=lp(mu)
    modes=100*(d[:,1:5]/(v@x)-(v@y-d[:,1:5])/(v@(1-x)))
    result=[dict(year=year,model=model,mode=j+1,weight=w[idx==j].sum(),ess=1/(w@w),logdrop=log.max()-log[j],**dict(zip(parties,modes[j])),**dict(zip(['d1','d2','d3'],b))) for j,b in enumerate(mu)]
    if year==2024 and model in ('cluster','flat'):
        generate(model,draws,w,x,y,v,a.id.values)
    return result

def generate(model,draws,w,x,y,v,ids):
    rng=np.random.default_rng(7301)
    _,ix=np.unique(ids,return_inverse=True)
    n=len(x)
    bins=pd.qcut(x,10,labels=False)
    X=np.stack([np.ones(n),(x-x.mean())*10*(model=='cluster')],axis=1)
    def solve(t):return t-(np.eye(78)[ix].T@t/(1+np.bincount(ix)[:,None]))[ix]
    WX=solve(X)
    R=np.linalg.inv(X.T@WX+np.diag([.01,1]))
    def stats_y(Y):
        l=np.log(Y)@H.T
        err=l-X@np.linalg.lstsq(X,l,rcond=None)[0]
        return np.r_[np.array([Y[bins==k].mean(0) for k in range(10)]).flatten(),stats.skew(err,axis=0),stats.kurtosis(err,axis=0)]
    obs=stats_y(y);rep=[]
    for i,d in enumerate(draws[rng.choice(len(w),400,p=w)]):
        q=split(y,x,d[None,:])[0]
        a=np.log(y*(1-q))@H.T
        mean=R@WX.T@a
        sc=.1*np.eye(3)+a.T@solve(a)-mean.T@X.T@WX@mean
        S=stats.invwishart.rvs(5+n,sc,random_state=rng)
        L=np.linalg.cholesky(S)
        coeff=mean+np.linalg.cholesky(R)@rng.normal(size=(2,3))@L.T
        b=X@coeff+(rng.normal(size=(78,3))[ix]+rng.normal(size=(n,3)))@L.T
        A=softmax((b+d)@H,axis=1);B=softmax(b@H,axis=1)
        Y=A*x[:,None]+B*(1-x[:,None])
        rep.append(stats_y(Y))
        if i<12:np.savez(f'work/p3/{model}{i}.npz',Y=Y,A=A,B=B)
    names=[f'{j+1}_{p}' for j in range(10) for p in parties]+[s+str(j) for s in ['skew','excess'] for j in range(1,4)]
    pd.DataFrame(dict(stat=names,observed=obs,low=np.quantile(rep,.025,axis=0),high=np.quantile(rep,.975,axis=0),tail=np.mean(rep>=obs,axis=0))).to_csv(out/f'predictive-{model}.csv',index=False)

def score(args):
    world,i,*extra=args
    source=Path(extra[0]) if extra else Path('work/p3')
    seed=(71000 if extra else 1111)+i
    a,_=ui.prepare(raw[raw.year==2024],'degree','cluster')
    v=a.valid.values.astype(float)
    x=a.margin.values/v
    ids=a.id.values
    rng=np.random.default_rng(4900+i)
    with np.load(source/f'{world if world in ("flat","cluster") else "flat"}{i}.npz') as r:
        A,B=r['A'],r['B']
    if world=='nonlinear':
        z=((x-x.mean())/.13)**2
        shift=np.clip(z,0,4)[:,None]*np.array([-.6,.4,.2,0])
        A=softmax(np.log(A)+shift,axis=1);B=softmax(np.log(B)+shift,axis=1)
    if world=='slope':
        # Constant differences chosen to reproduce the observed WLS line.
        Y=a[parties].values/v[:,None]
        co=np.polyfit(x,Y,1,w=np.sqrt(v))
        # The unconstrained PPD endpoint is negative. Shift two nuisance slopes only.
        co[0,2]+=.022
        co[0,3]-=.022
        # Perturb baseline and remove weighted level and slope of the perturbation.
        noise=rng.uniform(-.008,.008,(len(v),4))
        noise-=noise.mean(1,keepdims=True)
        t=np.polyfit(x,noise,1,w=np.sqrt(v))
        noise-=x[:,None]*t[0]+t[1]
        B=co[1]+noise;A=B+co[0]
        assert min(B.min(),A.min())>0
    Y=A*x[:,None]+B*(1-x[:,None])
    truth=100*((v*x)@A/(v@x)-(v*(1-x))@B/(v@(1-x)))
    rows=[]
    for trend in [False,True]:
        for power in [10,12,14]:
            log,pr,g,_,_,_,_,_=posterior(Y,x,v,ids,'unit-ei',trend,np.zeros(4),[(0,0)],seed,power)
            w=softmax(log-pr)
            if 1/(w@w)>90:break
        assert 1/(w@w)>90, (world,i,trend)
        for j,p in enumerate(parties):
            l,h=ui.interval(g[:,j],w)
            rows.append(dict(world=world,rep=i,trend=int(trend),party=p,truth=truth[j],estimate=w@g[:,j],width=h-l,covered=int(l<=truth[j]<=h),ess=1/(w@w),slope=10*np.polyfit(x,Y[:,j],1,w=np.sqrt(v))[0]))
    return rows
models=['town','unit','cluster','flat','low','high','wide','screen','age25','matched']
if __name__=='__main__':
    Path('work/p3').mkdir(exist_ok=True,parents=True)
    ui.compile_kernel()
    with ProcessPoolExecutor(3) as pool:
        rows=[]
        for block in pool.map(fit,[(y,m) for y in [2024,2020,2016,2012] for m in models]):
            rows+=block
            pd.DataFrame(rows).to_csv(out/'modes.csv',index=False)
        rows=[]
        for block in pool.map(score,[(w,i) for w in ['flat','cluster','nonlinear','slope'] for i in range(12)]):
            rows+=block
            pd.DataFrame(rows).to_csv(out/'stress.csv',index=False)
