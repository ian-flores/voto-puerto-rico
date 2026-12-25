"""Compare electoral units and coarsened municipal margins on the same votes."""
from ei import H,parties,groups,folder as parent,interval,split
import numpy as np,pandas as pd
from scipy.special import logit,expit,softmax,ndtri
from scipy.optimize import minimize
from scipy.stats import qmc
from concurrent.futures import ProcessPoolExecutor
folder=parent.parent/'unit-ei'
variants=['town','unit','cluster','low','high','wide','screen','matched']
def prepare(df,group,variant):
    d=df.copy()
    g='degree25' if variant=='age25' else group
    x=d[g]/d.adult
    ok=d[parties].min(axis=1).gt(0)&x.gt(0)&x.lt(1)
    if variant=='screen':ok&=d.valid.le(d.adult)
    if variant=='matched':ok&=d.matched
    a=d[ok].sort_values('id').copy()
    factor={'low':.75,'high':1.25}.get(variant,1)
    a['margin']=a.valid*expit(logit(x.loc[a.index])+np.log(factor))
    count=len(a)
    if variant=='town':a=a.groupby('id',as_index=False)[['valid','margin']+parties].sum()
    return a,count
import ctypes,subprocess
kernel=parent.parents[2].parent/'work/ei_kernel.so'
def compile_kernel():
    kernel.parent.mkdir(parents=True,exist_ok=True)
    subprocess.run(['g++','-O3','-fPIC','-shared',str(parent.parents[2]/'ei_kernel.cpp'),'-o',str(kernel)],check=True)
def build(y,x,ids,sd,cluster,v,trend=True):
    func=ctypes.CDLL(str(kernel)).evaluate
    func.argtypes=[ctypes.c_int]*2+[np.ctypeslib.ndpointer(dtype=np.float64,flags='C_CONTIGUOUS')]*9
    n=len(x)
    starts=np.r_[0,np.flatnonzero(ids[1:]!=ids[:-1])+1]
    size=np.diff(np.r_[starts,n])
    X=np.column_stack([np.ones(n),(x-x.mean())*10])
    if not trend:X[:,1]=0
    VX=X.copy()
    if cluster:VX-=np.repeat(np.add.reduceat(X,starts,axis=0)/(1+size[:,None]),size,axis=0)
    R=np.linalg.inv(X.T@VX+np.diag([.01,1]))
    last=np.zeros(n)
    if cluster:last[starts+size-1]=1/(1+size)
    y,x,v,VX,R=[np.ascontiguousarray(t,dtype=float) for t in [y,x,v,VX,R]]
    def lp(d):
        out=np.zeros((len(d),9))
        if func(n,len(d),y,x,v,last,d@H,H,VX,R,out):raise ArithmeticError("Invalid likelihood")
        return out[:,0]-.5*(d*d).sum(1)/sd**2,out
    return lp
def fit(df,group,variant,seed,power=11,extended=False,diagnostics=False,likelihood=None):
    a,count=prepare(df,group,variant)
    v=a.valid.to_numpy(float)
    x=a.margin.values/v
    y=a[parties].values/v[:,None]
    assert np.allclose(y.sum(1),1)
    sd=1.5 if variant=='wide' else .75
    lp=(likelihood or build)(y,x,a.id.values,sd,variant not in ('unit','town'),v,variant!='flat')
    # Cover multiple modes using a pilot search and a mixture of local normals.
    pilot=ndtri(qmc.Sobol(3,scramble=True,seed=seed+7).random_base2(7))*2
    ranked=pilot[np.argsort(-lp(pilot)[0])]
    starts=[np.zeros(3)]
    for pt in ranked:
        if min(np.linalg.norm(pt-t) for t in starts)>2:starts.append(pt)
        if len(starts)==4:break
    if (int(df.year.iloc[0])==2012 and group=='older') or (extended and group=='degree' and variant in ['unit','cluster','flat']):
        from itertools import product
        starts.extend(np.array(list(product([-3.,0.,3.],repeat=3))))
    peaks=[]
    def target(t):return -lp(t[None,:])[0][0]
    for start in starts:
        opt=minimize(target,start,method='L-BFGS-B',bounds=[(-15,15)]*3,jac='3-point',options={'ftol':1e-12})
        if any(np.linalg.norm(opt.x-t)<.02 for t,f in peaks):continue
        peaks.append((opt.x,opt.fun))
    best=min(f for t,f in peaks)
    components=[(np.zeros(3),np.eye(3)*sd)]
    for t,f in peaks:
        if f>best+12:continue
        steps=np.eye(3)*.002
        hess=np.array([[(target(t+i+j)-target(t+i-j)-target(t-i+j)+target(t-i-j))/.000016 for i in steps] for j in steps])
        components.append((t,np.linalg.cholesky(np.linalg.inv(hess))*1.25))
    z=ndtri(qmc.Sobol(3,scramble=True,seed=seed).random_base2(power))
    d=np.vstack([t+block@L.T for (t,L),block in zip(components,np.array_split(z,len(components)))])
    proposal=np.full(len(z),-np.inf)
    for (t,L),block in zip(components,np.array_split(z,len(components))):
        local=(d-t)@np.linalg.inv(L).T
        proposal=np.logaddexp(proposal,np.log(len(block))-.5*(local**2).sum(1)-np.linalg.slogdet(L)[1])
    logs,out=lp(d)
    A=out[:,1:5]/(v@x)
    B=(v@y-out[:,1:5])/(v@(1-x))
    D=out[:,5:]/v.sum()
    assert np.min(A)>-1e-6 and np.min(B)>-1e-6 and np.allclose(A.sum(1),1) and np.allclose(B.sum(1),1)
    w=softmax(logs-proposal)
    ess=1/(w@w)
    if ess<200 and power<14:return fit(df,group,variant,seed,power+1,extended,diagnostics,likelihood)
    assert ess>=200,(group,variant,ess)
    if diagnostics:return d,w,components,A-B
    share=v@x/v.sum()
    observed=v@y/v.sum()
    assert np.allclose(A*share+B*(1-share),observed)
    lower=v@np.maximum(0,y+x[:,None]-1)/(v@x)
    upper=v@np.minimum(y,x[:,None])/(v@x)
    rows=[]
    for j,p in enumerate(parties):
        r=dict(year=int(df.year.iloc[0]),group=group,model=variant,party=p,units=count,towns=a.id.nunique(),votes=int(v.sum()),over=int((df.valid>df.adult).sum()),group_pct=100*share,observed=100*observed[j],ess=ess,modes=len(components)-1,draws=len(d),spread=100*np.sqrt(np.average((x-share)**2,weights=v)))
        for k,vals in [('group_share',A),('rest_share',B),('island_gap',A-B),('within_gap',D)]:
            t=vals[:,j]*100
            r[k]=w@t
            r[k+'_low'],r[k+'_high']=interval(t,w)
        r['bound_low']=100*lower[j];r['bound_high']=100*upper[j]
        r['width']=r['island_gap_high']-r['island_gap_low']
        assert r['bound_low']-1e-5<=r['group_share_low']<=r['group_share_high']<=r['bound_high']+1e-5
        rows.append(r)
    return rows
def run(pair):
    y,g=pair
    df=pd.read_csv(folder/'inputs.csv').query('year==@y')
    rows=[]
    for k in variants+(['age25'] if g=='degree' else []):
        rows+=fit(df,g,k,y*100+groups.index(g))
        print(y,g,k,round(rows[-1]['ess']),flush=True)
    pd.DataFrame(rows).to_csv(folder/f'{g}-{y}.csv',index=False)
if __name__=='__main__':
    compile_kernel()
    with ProcessPoolExecutor(4) as pool:list(pool.map(run,[(y,g) for g in groups for y in [2024,2020,2016,2012]]))
