"""Rebuild the 2024 predictive slope draws and independent refit experiment.
Run at the repository root after make build. Requires g++ and the unit EI inputs.
"""
from pathlib import Path
import predictive as p
import numpy as np
import pandas as pd
from scipy.stats import invwishart
from scipy.special import softmax

inputs = p.out.parent/'inputs'
scenarios = ('cluster', 'flat')
tmp = Path('work/p3/slope-check')
replicates = 6000
refits = 100

def simulate(model):
    # Use fresh scrambles and random numbers separate from the 400-draw checks.
    seed = 87412 + (model == 'flat')
    rng = np.random.default_rng(seed)
    df = p.raw[p.raw.year.eq(2024)]
    draws, w, _, gaps = p.ui.fit(df, 'degree', model, seed, power=12,
                                  extended=True, diagnostics=True)
    z, _ = p.ui.prepare(df, 'degree', model)
    v = z.valid.to_numpy(float)
    x = z.margin.to_numpy()/v
    y = z[p.parties].values/v[:, None]
    _, ix = np.unique(z.id.to_numpy(), return_inverse=True)
    n, k = len(ix), ix.max()+1
    design = np.ones((n, 1))
    if model == 'cluster':
        design = np.column_stack([np.ones(n), 10*(x-x.mean())])

    def solve(a):
        # Invert I + Z Z' for a municipal incidence matrix Z.
        sums = np.zeros((k, a.shape[1]))
        np.add.at(sums, ix, a)
        return a - (sums/(1+np.bincount(ix)[:, None]))[ix]

    precision = design.T@solve(design) + np.diag([.01, 1][:design.shape[1]])
    R = np.linalg.inv(precision)
    weights = v*(x-np.average(x, weights=v))
    weights *= 10/(weights@x)
    np.testing.assert_allclose(weights@y, 10*np.polyfit(x, y, 1, w=np.sqrt(v))[0])
    pred = np.empty((replicates, 4))
    for i, d in enumerate(draws[rng.choice(len(w), replicates, p=w)]):
        q = p.split(y, x, d[None, :])[0]
        baseline = np.log(y*(1-q))@p.H.T
        b = solve(baseline)
        mean = R@design.T@b
        scale = .1*np.eye(3) + baseline.T@b - mean.T@precision@mean
        L = np.linalg.cholesky(invwishart.rvs(n+5, scale, random_state=rng))
        coef = mean + np.linalg.cholesky(R)@rng.normal(size=mean.shape)@L.T
        b = design@coef + (rng.normal(size=(k, 3))[ix]+rng.normal(size=(n, 3)))@L.T
        A = softmax((b+d)@p.H, axis=1)
        B = softmax(b@p.H, axis=1)
        pred[i] = weights@(x[:, None]*A + (1-x[:, None])*B)
        if i < refits:
            np.savez(tmp/f'{model}{i}.npz', A=A, B=B)
    np.testing.assert_allclose(pred.sum(1), 0, atol=1e-10)
    print(model, 'PIP refit', 100*w@gaps[:,0], 'ESS', 1/(w@w), flush=True)
    return pd.DataFrame(pred, columns=p.parties).assign(model=model, rep=np.arange(replicates))

def main():
    tmp.mkdir(exist_ok=True, parents=True)
    p.ui.compile_kernel()
    with p.ProcessPoolExecutor(3) as pool:
        sims = pd.concat(pool.map(simulate, scenarios), ignore_index=True)
        sims.to_csv(inputs/'predictive-slopes.csv', float_format='%.10f', index=False)
        jobs = [(m, i, tmp) for i in range(refits) for m in scenarios]
        rows = []
        for j, block in enumerate(pool.map(p.score, jobs), 1):
            rows.extend(block)
            if j % 20 == 0:
                print(j, 'elections refitted with both models', flush=True)
                pd.DataFrame(rows).to_csv(tmp/'refits.csv', index=False)
        pd.DataFrame(rows).to_csv(inputs/'refits.csv', float_format='%.10f', index=False)

if __name__ == '__main__':
    main()
