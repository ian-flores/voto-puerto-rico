"""Sensitivity analysis. Fit each EI model once with proposals spanning possible poll weights."""
from unit_ei import (np,pd,qmc,ndtri,softmax,logit,expit,build,compile_kernel,
                     parties,interval,minimize,ProcessPoolExecutor,folder as units)
from itertools import product
from pathlib import Path
base=units.parent
folder=base/'survey-update'
folder.mkdir(exist_ok=True,parents=True)
def evidence(group):
    d=pd.read_csv(base/'surveys/published.csv').query('wave=="nov"').set_index('label')
    a=d.loc[['higher','school'] if group=='degree' else ['female','male']].copy()
    a['other']=a[['PD','MVC','writein']].sum(axis=1)
    v=a[parties].values
    s=v.sum(axis=1)
    # Higher education share of published vote-like responses.
    profile=pd.read_csv(base/'surveys/profile.csv').set_index('group')
    h=profile.loc[a.index[0],'fraction']
    frac=h*s[0]/(h*s[0]+(1-h)*s[1])
    return v[0]-v[1],100*(v[0]/s[0]-v[1]/s[1]),frac
def inputs(level,g,rate):
    d=pd.read_csv(base/level/'inputs.csv').query('year==2024').copy()
    x=d[g]/d['adults' if level=='ei' else 'adult']
    ok=x.between(0,1,inclusive='neither')&d[parties].min(axis=1).gt(0)
    d=d[ok].sort_values('id')
    v=d.valid.to_numpy(float)
    y=d[parties].values/v[:,None]
    x=expit(logit(x.loc[d.index].values)+np.log(rate))
    assert len(d)==(78 if level=='ei' else 1285) and np.allclose(y.sum(1),1)
    return y,x,v,d.id.values
def run(args):
    level,g,rate,trend,seed,power=args
    y,x,v,ids=inputs(level,g,rate)
    raw,poll,h=evidence(g)
    share=(v@x)/v.sum()
    actual=(v@y)/v.sum()
    coeff={'nested':share/h,'mid':.5*(1+share/h),'direct':1.} if g=='degree' else {'direct':1.}
    assert max(coeff.values())<=1
    targets=[(0,0),(1,8)]+([(coeff['nested'],8)] if g=='degree' else [])
    log,proposal,gap,A,B,correction,d,components=posterior(y,x,v,ids,level,trend,poll,targets,seed,power)
    rows=[]
    for mapping,c in coeff.items():
        for s in [0,8,15,25]:
            w=softmax(log-proposal+correction(gap,c,s))
            for j,p in enumerate(parties):
                lo,hi=interval(gap[:,j],w)
                rows.append(dict(level=level,group=g,rate=rate,trend=int(trend),mapping=mapping,error=s,party=p,
                    observed=100*actual[j],ballot_pct=100*share,coefficient=c,reported=raw[j],poll=poll[j],
                    gap=w@gap[:,j],low=lo,high=hi,positive=min(100.,100*(w@(gap[:,j]>0))),first=w@A[:,j],second=w@B[:,j],
                    ess=1/(w@w),draws=len(w),areas=len(v),votes=int(v.sum()),components=len(components)))
    print(args,'min ESS',round(min(r['ess'] for r in rows)),flush=True)
    return rows
def posterior(y,x,v,ids,level,trend,poll,targets,seed,power,search=4):
    share=(v@x)/v.sum()
    actual=(v@y)/v.sum()
    model=build(y,x,ids,.75,level=='unit-ei',v,trend)
    def evaluate(d):
        logs,out=model(d)
        A=out[:,1:5]/(v@x)
        B=(v@y-out[:,1:5])/(v@(1-x))
        return logs,(A-B)*100,A*100,B*100
    def correction(gap,c,s):
        # Isotropic normal in the three-dimensional zero-sum plane. s is marginal SD.
        return -.5*((gap*c-poll)**2).sum(axis=1)*.75/s**2 if s else np.zeros(len(gap))
    pilot=ndtri(qmc.Sobol(3,scramble=True,seed=seed+1000).random_base2(8 if search==4 else 6))*2
    pl,pg,_,_=evaluate(pilot)
    components=[(np.zeros(3),np.eye(3)*.75)]
    for c,s in targets:
        def target(z):
            l,gap,_,_=evaluate(z[None,:])
            return -(l+correction(gap,c,s))[0]
        starts=[np.zeros(3)]+[mu for mu,L in components[1:]]
        n=len(starts)
        for i in np.argsort(-(pl+correction(pg,c,s))):
            if min(np.linalg.norm(pilot[i]-z) for z in starts)>2:starts.append(pilot[i])
            if len(starts)>=n+search:break
        peaks=[]
        for z in starts:
            opt=minimize(target,z,method='L-BFGS-B',jac='3-point',bounds=[(-15,15)]*3,options={'ftol':1e-12})
            if not any(np.linalg.norm(opt.x-t)<.015 for t,_ in peaks):peaks.append((opt.x,opt.fun))
        best=min(f for _,f in peaks)
        for t,f in peaks:
            if f>best+20:continue
            steps=np.eye(3)*.002
            hess=np.array([[(target(t+i+j)-target(t+i-j)-target(t-i+j)+target(t-i-j))/.000016 for i in steps] for j in steps])
            L=np.linalg.cholesky(np.linalg.inv(hess))*1.32
            if not any(np.linalg.norm(np.linalg.solve(l,t-m))<.25 and np.linalg.norm(l-L)<.2*np.linalg.norm(l) for m,l in components):
                components.append((t,L))
    z=ndtri(qmc.Sobol(3,scramble=True,seed=seed).random_base2(power))
    parts=list(zip(components,np.array_split(z,len(components))))
    d=np.vstack([t+block@L.T for (t,L),block in parts])
    proposal=np.full(len(d),-np.inf)
    for (t,L),block in parts:
        local=(d-t)@np.linalg.inv(L).T
        proposal=np.logaddexp(proposal,np.log(len(block))-.5*(local**2).sum(1)-np.linalg.slogdet(L)[1])
    log,gap,A,B=evaluate(d)
    assert np.allclose(A*share+B*(1-share),100*actual) and np.allclose(A.sum(1),100) and np.allclose(B.sum(1),100)
    assert A.min()>-1e-8 and B.min()>-1e-8
    return log,proposal,gap,A,B,correction,d,components
def calculate(seed=74103,power=13):
    combos=list(product(['ei','unit-ei'],['degree','female'],[1,.75,1.25],[True,False]))
    with ProcessPoolExecutor(4) as pool:
        return pd.DataFrame(sum(pool.map(run,[(*args,seed+i,power) for i,args in enumerate(combos)]),[]))
if __name__=='__main__':
    compile_kernel()
    df=calculate()
    df.to_csv(folder/'results.csv',index=False)
