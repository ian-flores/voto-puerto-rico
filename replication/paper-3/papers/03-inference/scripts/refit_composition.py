"""Refit both primary specifications to paired perturbations of the education margin."""
import predictive as p
from composition import margins
from scipy.special import softmax
import numpy as np
import pandas as pd

inputs = p.out.parent/'inputs'
a,_ = p.ui.prepare(p.raw[p.raw.year==2024], 'degree', 'cluster')
v = a.valid.to_numpy(float)
y = a[p.parties].values/v[:,None]

def run(scenario):
    label,i,x = scenario
    rows = []
    for trend in [False, True]:
        for power in [11, 13, 15]:
            log, proposal, gap, *_ = p.posterior(y,x,v,a.id.values,'unit-ei',trend,np.zeros(4),
                                                  [(0,0)],32000+i,power)
            w = softmax(log-proposal)
            if 1/(w@w)>200:
                break
        assert 1/(w@w)>200
        for j,party in enumerate(p.parties):
            low,high = p.ui.interval(gap[:,j],w)
            rows.append(dict(scenario=label,rep=i,model='cluster' if trend else 'flat',party=party,
                             estimate=w@gap[:,j],low=low,high=high,ess=1/(w@w),
                             degree_share=100*(v@x)/v.sum()))
    return rows

if __name__=='__main__':
    p.ui.compile_kernel()
    with p.ProcessPoolExecutor(3) as pool:
        rows=[]
        for i,block in enumerate(pool.map(run, margins(inputs, a)), 1):
            rows.extend(block)
            if i%10==0:
                print(i, 'margins fitted',flush=True)
        pd.DataFrame(rows).to_csv(inputs/'composition-refits.csv',index=False,float_format='%.10f')
