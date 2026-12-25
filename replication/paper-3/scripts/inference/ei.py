"""Bayesian ecological inference with fixed row margins and a shared log odds contrast."""
import os
os.environ['OPENBLAS_NUM_THREADS']='1'
import numpy as np,pandas as pd
from scipy.linalg import helmert
from scipy.special import expit,logit,softmax,ndtri
from scipy.optimize import minimize
from scipy.stats import qmc
from pathlib import Path
from concurrent.futures import ProcessPoolExecutor
folder=Path(__file__).resolve().parent/'public/research/ei'
H=helmert(4)
parties=['PIP','PNP','PPD','other']
groups=['degree','young','older','female']
scenarios={'reference':(1,.75,False),'low':(.75,.75,True),'high':(1.25,.75,True),'tight':(1,.35,True),'wide':(1,1.5,True),'context':(1,.75,True),'omit':(1,.75,True)}
def split(y,x,d):
    # q = P(group | choice), subject to sum(y*q) = x.
    delta=(d@H)[:,None,:]
    eta=logit(x)[None,:,None]
    c=eta-(delta*y).sum(2,keepdims=True)
    for _ in range(30):
        q=expit(c+delta)
        e=(y*q).sum(2,keepdims=True)-x[None,:,None]
        if np.max(abs(e))<1e-11:break
        c-=np.clip(e/(y*q*(1-q)).sum(2,keepdims=True),-1,1)
    else:raise ArithmeticError('margins')
    return q
def model(y,x,sd,context):
    n=len(x)
    X=np.ones((n,1))
    if context:X=np.column_stack([X,(x-x.mean())*10])
    R=np.linalg.inv(X.T@X+np.diag([.01,1][:X.shape[1]]))
    def lp(d):
        q=split(y,x,d)
        a=(np.log(y)+np.log1p(-q))@H.T
        cross=X.T@a
        S=.1*np.eye(3)+a.transpose(0,2,1)@a-cross.transpose(0,2,1)@R@cross
        # Determinant ratio from the rank-one between-group covariance.
        ratio=(y*q*(1-q)).sum(2)/(x*(1-x))
        return -.5*(n+5)*np.linalg.slogdet(S)[1]-np.log(ratio).sum(1)-.5*(d*d).sum(1)/sd**2,q
    return lp
def interval(v,w):
    i=v.argsort()
    return np.interp([.025,.975],np.cumsum(w[i])-w[i]/2,v[i])
def fit(df,g,scenario,seed):
    factor,sd,context=scenarios[scenario]
    if scenario=='omit':df=df[df.name!='Culebra']
    x=expit(logit((df[g]/df.adults).values)+np.log(factor))
    votes=df.valid.values
    y=df[parties].values/votes[:,None]
    assert np.allclose(y.sum(1),1) and (y>0).all()
    lp=model(y,x,sd,context)
    opt=minimize(lambda z:-lp(z[None,:])[0][0],np.zeros(3),method='BFGS',jac='3-point',tol=1e-5)
    assert np.linalg.norm(opt.jac)<.001,opt
    L=np.linalg.cholesky(opt.hess_inv)*1.25
    z=ndtri(qmc.Sobol(3,scramble=True,seed=seed).random_base2(13))
    d=opt.x+z@L.T
    d[4096:]=z[4096:]*sd
    local=(d-opt.x)@np.linalg.inv(L).T
    logproposal=np.logaddexp(-.5*(local**2).sum(1)-np.linalg.slogdet(L)[1],-.5*(d**2).sum(1)/sd**2-3*np.log(sd))
    logs,q=lp(d)
    w=softmax(logs-logproposal)
    ess=1/(w@w)
    assert ess>400,(g,scenario,ess)
    ya=y*q/x[None,:,None];yb=y*(1-q)/(1-x)[None,:,None]
    assert np.allclose(ya.sum(2),1) and np.allclose(yb.sum(2),1)
    assert np.allclose(ya*x[None,:,None]+yb*(1-x)[None,:,None],y)
    A=np.einsum('sij,i->sj',ya,votes*x)/(votes@x)
    B=np.einsum('sij,i->sj',yb,votes*(1-x))/(votes@(1-x))
    D=np.einsum('sij,i->sj',ya-yb,votes)/votes.sum()
    lower=np.maximum(0,(y+x[:,None]-1)/x[:,None])
    upper=np.minimum(1,y/x[:,None])
    rows=[]
    for j,p in enumerate(parties):
        r=dict(year=int(df.year.iloc[0]),group=g,scenario=scenario,party=p,group_pct=100*votes@x/votes.sum(),observed=100*votes@y[:,j]/votes.sum(),ess=ess)
        for k,v in [('group_share',A),('rest_share',B),('island_gap',A-B),('within_gap',D)]:
            t=v[:,j]*100
            r[k]=w@t
            r[k+'_low'],r[k+'_high']=interval(t,w)
        r['bound_low']=100*(votes*x)@lower[:,j]/(votes@x)
        r['bound_high']=100*(votes*x)@upper[:,j]/(votes@x)
        assert r['bound_low']-1e-6<=r['group_share_low']<=r['group_share_high']<=r['bound_high']+1e-6
        rows.append(r)
    return rows
def annual(year):
    df=pd.read_csv(folder/'inputs.csv').query('year==@year')
    assert len(df)==df.id.nunique()==78
    rows=[]
    for g in groups:
        for i,s in enumerate(scenarios):
            rows+=fit(df,g,s,year*10+i)
        print(year,g,flush=True)
    return rows
if __name__=='__main__':
    with ProcessPoolExecutor(4) as pool:
        df=pd.DataFrame(sum(pool.map(annual,[2012,2016,2020,2024]),[]))
    df.to_csv(folder/'estimates.csv',index=False)
    (folder/'results.js').write_text('const eiData='+df.to_json(orient='records',double_precision=6)+';')
