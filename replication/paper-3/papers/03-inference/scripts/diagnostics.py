"""Pointwise predictive checks for the municipal sensitivity experiment."""

import numpy as np
import pandas as pd
from scipy.linalg import helmert
from scipy.stats import kurtosis, skew


def statistic_function(x, design):
    """Cache decile membership and the projection for a fixed design.

    Each unit contributes equally within its education decile. Fit each
    replicate's log-ratio regressions anew, using the baseline predictors
    for that specification. Match the population moments in predictive.py.
    """
    bins = pd.qcut(x, 10, labels=False)
    weights = np.eye(10)[bins].T
    weights /= weights.sum(axis=1, keepdims=True)
    transform = helmert(4).T
    inverse = np.linalg.pinv(design)

    def statistics(shares):
        log_ratios = np.log(shares) @ transform
        residual = log_ratios - design @ (inverse @ log_ratios)
        z = (residual - residual.mean(axis=0)) / residual.std(axis=0)
        return np.concatenate(
            [
                (weights @ shares).ravel(),
                (z**3).mean(axis=0),
                (z**4).mean(axis=0) - 3,
            ]
        )

    return statistics


def summarize(fits, x, municipal_mean, shares, parties, archive):
    """Recompute observed values and compare to frozen predictive elections."""
    names = [f"{k}_{party}" for k in range(1, 11) for party in parties]
    names += [f"{kind}{j}" for kind in ("skew", "excess") for j in range(1, 4)]
    bins = pd.qcut(x, 10, labels=False)
    observed_means = np.array([shares[bins == j].mean(0) for j in range(10)])
    log_ratios = np.log(shares) @ helmert(4).T
    rows = []
    groups = fits.groupby(["model", "scale", "seed"])
    assert len(groups) == len(archive.files) == 10
    for (model, scale, seed), group in groups:
        local = model == "cluster"
        assert len(group) == 4 and model in ("cluster", "flat")
        predictors = [np.ones(len(x))]
        if local:
            predictors.append(x)
        if scale:
            predictors.append(municipal_mean)
        design = np.column_stack(predictors)
        # Check the fast moment calculation against independent least squares
        # and SciPy's skewness and Fisher excess kurtosis on the actual returns.
        coef = np.linalg.lstsq(design, log_ratios, rcond=None)[0]
        residual = log_ratios - design @ coef
        observed = np.r_[observed_means.ravel(), skew(residual), kurtosis(residual)]
        np.testing.assert_allclose(
            statistic_function(x, design)(shares), observed, atol=1e-10
        )
        values = archive[f"{int(local)}_{scale:g}_{seed}"]
        assert values.shape == (3000, len(names)) and np.isfinite(values).all()
        deciles = values[:, :40].reshape(len(values), 10, 4)
        assert deciles.min() >= 0
        np.testing.assert_allclose(deciles.sum(axis=2), 1.0, atol=1e-10)
        low, median, high = np.quantile(values, [0.025, 0.5, 0.975], axis=0)
        for j, stat in enumerate(names):
            rows.append(
                dict(
                    model=model,
                    scale=scale,
                    seed=seed,
                    statistic=stat,
                    family="decile" if j < 40 else "shape",
                    draws=len(values),
                    observed=observed[j],
                    low=low[j],
                    median=median[j],
                    high=high[j],
                    outside=int(observed[j] < low[j] or observed[j] > high[j]),
                )
            )
    return pd.DataFrame(rows)
