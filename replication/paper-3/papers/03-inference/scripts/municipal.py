"""2024 municipal-mean sensitivity, extending the diagnostic in GitHub issue 3.

Run from the repository root after make build, or from the archive root.
The marginal likelihood drops constants fixed within each design. We compare
predictions and conditional gaps, never marginal likelihoods across designs.
"""

import predictive as p
from diagnostics import statistic_function
import numpy as np
import pandas as pd
from scipy.stats import invwishart
from scipy.special import softmax

df = p.raw[p.raw.year == 2024]
a, _ = p.ui.prepare(df, "degree", "cluster")
v = a.valid.to_numpy(float)
x = a.margin.to_numpy() / v
y = a[p.parties].values / v[:, None]
ids = a.id.to_numpy()
town, ix, count = np.unique(ids, return_inverse=True, return_counts=True)
start = np.r_[0, count.cumsum()[:-1]]
np.testing.assert_array_equal(town[ix], np.repeat(town, count))
m = (np.bincount(ix, v * x) / np.bincount(ix, v))[ix]
n = len(v)


def slopes():
    dev = np.array([x - np.average(x, weights=v), x - m, m - np.average(x, weights=v)])
    ss = dev**2 @ v
    np.testing.assert_allclose(ss[0], ss[1:].sum())
    return 10 * dev * v / ss[:, None]


def solve(t):
    # Invert I+ZZ' for the municipal incidence matrix Z.
    sums = np.add.reduceat(t, start, axis=0)
    return t - (sums / (1 + count[:, None]))[ix]


def specification(local, scale):
    cols = [np.ones(n)]
    if local:
        cols.append(10 * (x - x.mean()))
    if scale:
        cols.append(10 * (m - m.mean()))
    X = np.column_stack(cols)
    prior = [0.01] + ([1.0] if local else []) + ([scale**-2] if scale else [])
    VX = solve(X)
    prec = X.T @ VX + np.diag(prior)
    R = np.linalg.inv(prec)

    def likelihood(Y, fraction, codes, sd, cluster, weights, trend):
        assert cluster and trend == local
        for left, right in zip((Y, fraction, codes, weights), (y, x, ids, v)):
            np.testing.assert_array_equal(left, right)

        def evaluate(delta):
            out = np.zeros((len(delta), 9))
            for i in range(0, len(delta), 64):
                d = delta[i : i + 64]
                rows = out[i : i + 64]
                q = p.split(y, x, d)
                b = np.log(y * (1 - q)) @ p.H.T
                jac = np.log((y * q * (1 - q)).sum(2) / (x * (1 - x))).sum(1)
                sums = np.add.reduceat(b, start, axis=1)
                cross = VX.T @ b
                S = (
                    np.eye(3) * 0.1
                    + b.transpose(0, 2, 1) @ b
                    - sums.transpose(0, 2, 1) @ (sums / (1 + count[:, None]))
                    - cross.transpose(0, 2, 1) @ R @ cross
                )
                sign, ld = np.linalg.slogdet(S)
                assert (sign > 0).all()
                rows[:, 0] = -0.5 * (n + 5) * ld - jac
                rows[:, 1:5] = v @ (y * q)
                rows[:, 5:] = (v / (x * (1 - x))) @ (y * (q - x[:, None]))
            return out[:, 0] - 0.5 * (delta**2).sum(1) / sd**2, out

        return evaluate

    return X, VX, prec, R, likelihood


def validate():
    # Check independent matrix algebra against the existing C++ kernel for
    # both original models and against explicit residual sums for both new ones.
    delta = np.random.default_rng(119).normal(size=(20, 3))
    for local in (False, True):
        args = y, x, ids, 0.75, True, v, local
        old = p.ui.build(*args)(delta)
        for scale in (0, 1):
            X, VX, prec, R, make = specification(local, scale)
            values, rows = make(*args)(delta)
            if not scale:
                np.testing.assert_allclose(values, old[0], rtol=0, atol=1e-6)
                np.testing.assert_allclose(rows[:, 1:], old[1][:, 1:], atol=1e-6)
            for d, value in zip(delta, values):
                q = p.split(y, x, d[None])[0]
                b = np.log(y * (1 - q)) @ p.H.T
                beta = np.linalg.solve(prec, VX.T @ b)
                residual = b - X @ beta
                penalty = np.diag([0.01] + [1.0] * (X.shape[1] - 1))
                S = (
                    0.1 * np.eye(3)
                    + residual.T @ solve(residual)
                    + beta.T @ penalty @ beta
                )
                jac = np.log((y * q * (1 - q)).sum(1) / (x * (1 - x))).sum()
                check = (
                    -0.5 * (n + 5) * np.linalg.slogdet(S)[1]
                    - jac
                    - 0.5 * d @ d / 0.75**2
                )
                np.testing.assert_allclose(value, check, rtol=0, atol=1.0e-6)
    print("Original kernel and four residual checks passed", flush=True)


def run(job):
    local, scale, seed = job
    X, VX, prec, R, make = specification(local, scale)
    model = "cluster" if local else "flat"
    draws, w, _, gap = p.ui.fit(
        df,
        "degree",
        model,
        seed,
        power=12,
        extended=True,
        diagnostics=True,
        likelihood=make,
    )
    rng = np.random.default_rng(seed + 201)
    rows = []
    for j, party in enumerate(p.parties):
        lo, hi = p.ui.interval(100 * gap[:, j], w)
        rows.append(
            dict(
                model=model,
                scale=scale,
                seed=seed,
                party=party,
                mean=100 * w @ gap[:, j],
                low=lo,
                high=hi,
                ess=1 / (w @ w),
                draws=len(w),
            )
        )
    print(job, rows[0], flush=True)
    pred = np.empty((3000, 3, 4))
    T = slopes()
    statistics = statistic_function(x, X)
    diagnostics = np.empty((len(pred), 46))
    for i, d in enumerate(draws[rng.choice(len(w), len(pred), p=w)]):
        q = p.split(y, x, d[None])[0]
        b = np.log(y * (1 - q)) @ p.H.T
        mean = R @ VX.T @ b
        S = 0.1 * np.eye(3) + b.T @ solve(b) - mean.T @ prec @ mean
        L = np.linalg.cholesky(invwishart.rvs(n + 5, S, random_state=rng))
        coef = mean + np.linalg.cholesky(R) @ rng.normal(size=mean.shape) @ L.T
        new = (
            X @ coef
            + (rng.normal(size=(len(town), 3))[ix] + rng.normal(size=(n, 3))) @ L.T
        )
        A = softmax((new + d) @ p.H, axis=1)
        B = softmax(new @ p.H, axis=1)
        shares = x[:, None] * A + (1 - x[:, None]) * B
        pred[i] = T @ shares
        diagnostics[i] = statistics(shares)
    return rows, pred, diagnostics


if __name__ == "__main__":
    p.ui.compile_kernel()
    validate()
    jobs = [
        (local, scale, seed)
        for scale, seed in [(0, 4242), (1, 4242), (1, 29471), (0.5, 4242), (2, 4242)]
        for local in (True, False)
    ]
    folder = p.out.parent / "inputs"
    with p.ProcessPoolExecutor(4) as pool:
        runs = list(pool.map(run, jobs))
    pd.DataFrame([r for rows, _, _ in runs for r in rows]).to_csv(
        folder / "municipal-fits.csv", float_format="%.10f", index=False
    )
    np.savez_compressed(
        folder / "municipal-slopes.npz",
        **{f"{int(l)}_{s:g}_{k}": result[1] for (l, s, k), result in zip(jobs, runs)},
    )
    np.savez_compressed(
        folder / "municipal-diagnostics.npz",
        **{f"{int(l)}_{s:g}_{k}": result[2] for (l, s, k), result in zip(jobs, runs)},
    )
