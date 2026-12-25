"""Smallest weighted average local difference behind each account in Paper 3.

Requires NumPy and SciPy. Uses the electorate and targets of check_table2.py.
Writes the values quoted in the article to 03-inference/average.csv.
"""

import csv
import io
from pathlib import Path

import numpy as np
from scipy import sparse
from scipy.optimize import linprog
from scipy.stats import rankdata

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
OUTPUT = HERE / "03-inference/average.csv"
CHOICES = ["PIP", "PNP", "PPD", "other"]


def read_rows(path):
    with path.open(encoding="utf-8", newline="") as source:
        return list(csv.DictReader(source))


def electorate():
    rows = [r for r in read_rows(ROOT / "data/research/unit-ei/inputs.csv")
            if r["year"] == "2024" and all(float(r[c]) > 0 for c in CHOICES)
            and 0 < float(r["degree"]) < float(r["adult"])]
    votes = np.array([float(r["valid"]) for r in rows])
    counts = np.array([[float(r[c]) for c in CHOICES] for r in rows])
    fraction = np.array([float(r["degree"]) / float(r["adult"]) for r in rows])
    assert len(rows) == 1285 and votes.sum() == 1065210
    return votes, fraction, counts, np.array([r["id"] for r in rows])


def components(votes, x, y):
    """Sorting terms, weights on local differences and local probability limits."""
    w = votes / votes.sum()
    X = w @ x
    k = X * (1 - X)
    x_ = x[:, None]
    low = -np.minimum(y / (1 - x_), (1 - y) / x_)
    high = np.minimum((1 - y) / (1 - x_), y / x_)
    return (w * (x - X)) @ y / k, w * x * (1 - x) / k, low, high


def attainable(gap, a, low, high):
    """Can one allocation give every local difference the sign of its pooled departure?"""
    n, k = low.shape
    bounds = [(0, high[i, j]) if gap[j] > 0 else (low[i, j], 0)
              for i in range(n) for j in range(k)]
    equal = sparse.vstack([
        sparse.kron(sparse.eye(n), np.ones((1, k))),
        sparse.kron(sparse.csr_matrix(a[None, :]), np.eye(k)[:-1])])
    fit = linprog(np.zeros(n * k), A_eq=equal, b_eq=np.r_[np.zeros(n), gap[:-1]],
                  bounds=bounds, method="highs")
    if fit.status != 0:
        return False
    d = fit.x.reshape(n, k)
    np.testing.assert_allclose(d.sum(axis=1), 0, atol=1e-7)
    np.testing.assert_allclose(a @ np.abs(d), np.abs(gap), atol=1e-7)
    return True


def tipping(votes, x, y):
    """Smallest ceiling that permits a zero pooled gap for the first choice."""
    S, a, low, high = components(votes, x, y)
    left, right = 0., 1.
    for _ in range(55):
        c = (left + right) / 2
        ends = a @ np.maximum(low[:, 0], -c), a @ np.minimum(high[:, 0], c)
        inside = ends[0] <= -S[0] <= ends[1]
        left, right = (left, c) if inside else (c, right)
    return S[0] * 100, right * 100


def calculate():
    votes, x, counts, town = electorate()
    y = counts / votes[:, None]
    S, a, low, high = components(votes, x, y)
    rows = []
    for r in read_rows(ROOT / "papers/03-inference/results/joint.csv"):
        if r["level"] != "unit" or float(r["rate"]) != 1:
            continue
        gap = np.array([float(r[c]) for c in CHOICES]) / 100 - S
        average = np.abs(gap) / a.sum() * 100
        assert average.max() <= float(r["minimum"]) + 1e-6
        rows += [(r["target"], c, v) for c, v in zip(CHOICES, average)]
        rows += [(r["target"], "largest", average.max()),
                 (r["target"], "jointly_attainable", float(attainable(gap, a, low, high)))]

    codes = np.unique(town, return_inverse=True)[1]
    pooled = np.column_stack([np.bincount(codes, z) for z in (votes, votes * x, *counts.T)])
    S_town, a_town, *_ = components(pooled[:, 0], pooled[:, 1] / pooled[:, 0],
                                    pooled[:, 2:] / pooled[:, :1])
    rows.append(("municipal_zero", "PIP", abs(S_town[0]) / a_town.sum() * 100))
    # Average signed Dalmau difference within municipalities behind each pooled gap.
    for r in read_rows(ROOT / "papers/03-inference/results/joint.csv"):
        if r["level"] == "unit" and float(r["rate"]) == 1 and r["target"] != "zero":
            rows.append((f"municipal_{r['target']}", "PIP_signed",
                         (float(r["PIP"]) - 100 * S_town[0]) / a_town.sum()))
    tie = abs(S[0]) / a.sum() * 100
    # Differences of at most 3 points outside the exceptions and 20 inside them.
    rows.append(("exceptions_3_20", "weight", (tie - 3) / (20 - 3) * 100))

    p = (rankdata(y[:, 0]) - .5) / len(y)
    for strength in (-.5, -.25, .25, .5):
        rate = 1 + strength * (2 * p - 1)
        sorting, tip = tipping(votes, rate * x / (1 - x + rate * x), y)
        rows += [(f"participation_{strength:+.2f}", "sorting", sorting),
                 (f"participation_{strength:+.2f}", "tipping", tip)]
    return rows


def csv_data(rows):
    out = io.StringIO()
    writer = csv.writer(out, lineterminator="\n")
    writer.writerow(["account", "measure", "value"])
    writer.writerows((a, m, f"{v:.6f}") for a, m, v in rows)
    return out.getvalue()


if __name__ == "__main__":
    results = calculate()
    OUTPUT.write_text(csv_data(results), encoding="utf-8")
    print(csv_data(results), end="")
