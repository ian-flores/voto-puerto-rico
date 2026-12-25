"""Finite-grid Bayesian multilevel regression with analytic Gaussian integration."""
import os
os.environ['OPENBLAS_NUM_THREADS']='1'
from pathlib import Path
import numpy as np,pandas as pd
from scipy.special import softmax,logsumexp
out=Path('public/research/context')
data=pd.read_csv(out/'changes.csv').query('end-start==4').sort_values(['end','id'])
base=pd.read_csv(out/'panel.csv')
data=data.merge(base,on=['id'],suffixes=('','_base')).query('start==year').sort_values(['end','id'])
ids=data.id.unique()
n=len(ids)
assert n==78 and len(data)==234 and (data.id.values.reshape(3,n)==ids).all()
A=np.zeros((n,n))
for a,b in pd.read_csv(out.parent/'neighbors.csv').values:
 i,j=ids.searchsorted([a,b])
 A[i,j]=A[j,i]=1
live=A.sum(0)>0
assert set(ids[~live])=={72049,72147}
C=np.linalg.pinv(np.diag(A.sum(0))-A,hermitian=True)
C/=np.exp(np.log(C.diagonal()[live]).mean())
C[~live,~live]=1
eig,U=np.linalg.eigh(C)
keys='jobs business vacancy seasonal burden severe netPR arrival growth aid'.split()
k=len(keys)
periods=['2012–2016','2016–2020','2020–2024']
raw=data[keys].values.reshape(3,n,k)
sd=raw.std(1,ddof=1)
X=(raw-raw.mean(1,keepdims=True))/sd[:,None]
rng=np.random.default_rng(2044)
summary=[];checks=[];probs=[]
def T(a):return a.swapaxes(-1,-2)
def quad(x,M):return ((x@M)*x).sum((-2,-1))
def fit(party,grid=22):
 y=data[party].values.reshape(3,n,1)
 controls=data[[party+'_base','education','poverty','seniors']].values.reshape(3,n,4)
 Z=np.concatenate([np.ones_like(y),(controls-controls.mean(1,keepdims=True))/controls.std(1,keepdims=True,ddof=1)],2)
 D=np.concatenate([X,Z],2)
 # Period effects and controls integrated first. Shared coefficients enter via X.
 s=np.geomspace(.08,9,grid)
 idx=np.indices((grid,)*3).reshape(3,-1)
 rho=[0,.25,.5,.75,.9]
 taus=[.05,.15,.35,.7,1.4]
 arms=[];weights=[]
 for r in rho:
  v=1-r+r*eig
  R=(U*v)@U.T
  for tau in taus:
   V=np.diag([tau**2]*k+[20**2]+[4**2]*4)
   B=D@V@T(D)
   H=B[:,None]+s[None,:,None,None]**2*R
   W=np.linalg.inv(H)
   xtw=T(X)[:,None]@W
   P=xtw@X[:,None]
   h=xtw@y[:,None]
   ll=-.5*(np.linalg.slogdet(H)[1]+quad(T(y)[:,None],W))
   def add(a):return sum(a[i,j] for i,j in enumerate(idx))
   precision=add(P)+np.eye(k)/4
   rhs=add(h)
   chol=np.linalg.cholesky(precision)
   z=np.linalg.solve(chol,rhs)
   logw=add(ll)+.5*(z*z).sum((1,2))-np.log(chol.diagonal(axis1=1,axis2=2)).sum(1)
   weights.append(logw)
   arms.append((r,tau,V,P,h,V@T(D)[:,None]@W))
 weights=np.array(weights)
 for model in ['spatial','independent']:
  w=weights if model=='spatial' else weights[:len(taus)]
  prob=softmax(w.ravel())
  draws=24000
  selected=rng.choice(len(prob),draws,p=prob)
  sims=[];diagnostics=[]
  # A symmetric square root is invariant to signs and rotations of eigenvectors
  # in repeated eigenspaces. This keeps seeded replications portable across LAPACK builds.
  roots={r:(U*np.sqrt(1-r+r*eig))@U.T if r else np.eye(n) for r in rho}
  for r,root in roots.items():
   np.testing.assert_allclose(root@root.T,(1-r)*np.eye(n)+r*C,atol=1e-10)
  for j,arm in enumerate(arms[:len(w)]):
   r,tau,V,P,h,G=arm
   probs.append(dict(party=party,model=model,rho=r,tau=tau,probability=prob.reshape(w.shape)[j].sum()))
   ii=idx[:,selected[selected//idx.shape[1]==j]%idx.shape[1]]
   if not ii.size:continue
   count=ii.shape[1]
   L=np.linalg.cholesky(sum(P[i,a] for i,a in enumerate(ii))+np.eye(k)/4)
   m=np.linalg.solve(L,sum(h[i,a] for i,a in enumerate(ii)))
   beta=np.linalg.solve(T(L),m+rng.normal(size=m.shape))
   slopes=[beta[:,:,0]]
   for i,a in enumerate(ii):
    M=G[i,a]
    cov=V-M@D[i]@V
    u=M@(y[i]-X[i]@beta)+np.linalg.cholesky(cov)@rng.normal(size=(count,k+5,1))
    slopes.append((beta+u[:,:k])[:,:,0])
    residual=(y[i]-X[i]@beta-D[i]@u)[:,:,0]
    rep=(rng.normal(size=(count,n))@roots[r])*s[a,None]
    def moran(e):
     e=e-e.mean(1,keepdims=True)
     return n/A.sum()*((e@A)*e).sum(1)/(e**2).sum(1)
    diagnostics.append(pd.DataFrame(dict(period=periods[i],rho=r,tau=tau,sigma=s[a],observed=moran(residual),replicated=moran(rep),edge=(a==0)|(a==grid-1))))
   sims.append(np.stack(slopes,axis=1))
  sims=np.concatenate(sims)
  diag=pd.concat(diagnostics)
  for name,g in diag.groupby('period'):
   checks.append(dict(party=party,model=model,period=name,rho=g.rho.mean(),tau=g.tau.mean(),sigma=g.sigma.mean(),boundary=g.edge.mean(),moran=g.observed.mean(),replicated=g.replicated.mean(),tail=(g.replicated>=g.observed).mean()))
  for i,period in enumerate(['pooled']+periods):
   for j,key in enumerate(keys):
    x=sims[:,i,j]
    l,h=np.quantile(x,[.025,.975])
    summary.append(dict(party=party,model=model,period=period,key=key,sd=None if not i else sd[i-1,j],mean=x.mean(),low=l,high=h,positive=(x>0).mean(),same_sign=((sims[:,1:,j]>0).all(1)|(sims[:,1:,j]<0).all(1)).mean()))
 print(party,flush=True)
for party in ['PIP','PNP','PPD','pair']:fit(party)
frames=dict(slopes=pd.DataFrame(summary),checks=pd.DataFrame(checks),weights=pd.DataFrame(probs))
for name,f in frames.items():f.to_csv(out/('bayes-'+name+'.csv'),index=False)
(out/'bayes.js').write_text('const posterior={'+','.join(k+':'+v.to_json(orient='records') for k,v in frames.items() if k!='weights')+'}')
