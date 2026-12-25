"""Modal sensitivity. From repository root after make build and predictive.py."""
from predictive import *
from scipy.optimize import minimize
df,_=ui.prepare(raw[raw.year==2024],'degree','cluster')
v=df.valid.values.astype(float)
x=df.margin.values/v
y=df[parties].values/v[:,None]
_,ix=np.unique(df.id,return_inverse=True)
starts=np.r_[0,1+np.flatnonzero(np.diff(ix))]
modes=pd.read_csv(out/'modes.csv').query('year==2024')
rows=[]
for name in ['cluster','flat']:
    X=np.column_stack([np.ones(len(v)),10*(x-x.mean())*(name=='cluster')])
    for scale in [0,.5,1]:
        w=(v/v.mean())**scale
        def solve(a):
            t=w[:,None]*a
            return t-w[:,None]*(np.add.reduceat(t,starts,axis=0)/(1+np.bincount(ix,weights=w)[:,None]))[ix]
        WX=solve(X)
        R=np.linalg.inv(X.T@WX+np.diag([.01,1]))
        def obj(d):
            try:q=split(y,x,d[None,:])[0]
            except ArithmeticError:return 1e12
            a=np.log(y*(1-q))@H.T
            b=WX.T@a
            S=.1*np.eye(3)+a.T@solve(a)-b.T@R@b
            ratio=(y*q*(1-q)).sum(1)/(x*(1-x))
            return .5*(len(v)+5)*np.linalg.slogdet(S)[1]+np.log(ratio).sum()+.5*d@d/.75**2
        initial=modes[modes.model==name]
        best=min((minimize(obj,d,method='BFGS',jac='3-point') for d in np.vstack([np.zeros(3),initial[['d1','d2','d3']].values])),key=lambda r:r.fun)
        assert np.linalg.norm(best.jac)<.01
        a=v@(y*split(y,x,best.x[None,:])[0])
        gap=100*(a/(v@x)-(v@y-a)/(v@(1-x)))
        if scale==0:np.testing.assert_allclose(gap,initial.sort_values('logdrop').iloc[0][parties].values.astype(float),atol=.02)
        rows.append(dict(model=name,power=scale,**dict(zip(parties,gap))))
pd.DataFrame(rows).to_csv(out/'precision.csv',index=False)
