"""Independent check of Voto PR Paper 3, journal Tables 2 and A12.

Requires Python 3, NumPy and SciPy. Run python check_table2.py /path/to/voto-pr
or pass the root of the extracted Paper 3 replication archive. Reads two CSVs.
No files are modified. All computations use proportions, with output in points.
"""

import argparse
import csv
from pathlib import Path

import numpy as np
from scipy import sparse
from scipy.optimize import linprog


def read_rows(path):
    with path.open(encoding="utf-8", newline="") as source:
        return list(csv.DictReader(source))


def compare(votes, x, y, target):
    """Compare sharp separate ceilings with a simultaneous allocation of ballots."""
    n, k = y.shape
    w = votes / votes.sum()
    X = w @ x
    # q[i,j] is the proportion of local ballots both from graduates and for j.
    # Its pooled total is fixed by the observed vote share and pooled gap.
    pooled = X * (w @ y + (1 - X) * target)
    center = x[:, None] * y
    scale = (x * (1 - x))[:, None]
    lower = np.maximum(0, y - (1 - x)[:, None])
    upper = np.minimum(y, x[:, None])

    # Single choice. Intersect the cell bounds with the absolute gap ceiling.
    # Binary search for the first ceiling at which each total can be reached.
    left, right = np.zeros(k), np.ones(k)
    for _ in range(55):
        c = (left + right) / 2
        low = w @ np.maximum(lower, center - scale * c)
        high = w @ np.minimum(upper, center + scale * c)
        possible = (low <= pooled) & (pooled <= high)
        left, right = np.where(possible, left, c), np.where(possible, c, right)

    # Joint problem. Use ballot proportions, not the paper's local gaps.
    # Impose each local graduate total and k-1 pooled totals. The final total
    # follows by subtraction, avoiding inconsistency due to rounded CSV values.
    cells = sparse.eye(n * k, format="csr")
    col = sparse.csr_matrix(-np.repeat(scale, k, axis=1).reshape(-1, 1))
    inequalities = sparse.bmat([[cells, col], [-cells, col]], format="csr")
    local = sparse.kron(sparse.eye(n), np.ones((1, k)))
    aggregate = sparse.kron(sparse.csr_matrix(w[None, :]), np.eye(k)[:-1])
    equalities = sparse.hstack(
        [sparse.vstack([local, aggregate]), sparse.csr_matrix((n + k - 1, 1))]
    )
    fit = linprog(
        np.r_[np.zeros(n * k), 1.0],
        A_ub=inequalities,
        b_ub=np.r_[center.ravel(), -center.ravel()],
        A_eq=equalities,
        b_eq=np.r_[x, pooled[:-1]],
        bounds=[*zip(lower.ravel(), upper.ravel()), (0, 1)],
        method="highs",
        options={
            "primal_feasibility_tolerance": 1e-9,
            "dual_feasibility_tolerance": 1e-9,
        },
    )
    if not fit.success:
        raise RuntimeError(fit.message)
    q = fit.x[:-1].reshape(n, k)
    np.testing.assert_allclose(q.sum(axis=1), x, rtol=0, atol=2e-8)
    np.testing.assert_allclose(w @ q, pooled, rtol=0, atol=2e-8)
    assert np.max(np.abs((q - center) / scale)) <= fit.fun + 1e-6
    return right * 100, fit.fun * 100


def main(root):
    parties = ["PIP", "PNP", "PPD", "other"]
    units = read_rows(root / "data/research/unit-ei/inputs.csv")
    rows = [
        r
        for r in units
        if r["year"] == "2024"
        and all(float(r[c]) > 0 for c in parties)
        and 0 < float(r["degree"]) < float(r["adult"])
    ]
    votes = np.array([float(r["valid"]) for r in rows])
    x = np.array([float(r["degree"]) / float(r["adult"]) for r in rows])
    y = np.array([[float(r[c]) for c in parties] for r in rows]) / votes[:, None]
    assert len(rows) == 1285 and votes.sum() == 1065210
    np.testing.assert_allclose(y.sum(axis=1), 1)
    scenarios = read_rows(root / "papers/03-inference/results/joint.csv")
    targets = [r for r in scenarios if r["level"] == "unit" and float(r["rate"]) == 1]
    assert len(targets) == 6
    print("Target       PIP        PNP        PPD      Other      Joint    Joint - max")
    labels = {
        "zero": "Zero",
        "direct": "Direct",
        "mid": "Midpoint",
        "nested": "Nested",
        "cluster": "Contextual",
        "flat": "No slope",
    }
    rows = [["Target", "PIP", "PNP", "PPD", "Other", "Joint"]]
    assert [r["target"] for r in targets] == list(labels)
    for r in targets:
        target = np.array([float(r[c]) for c in parties]) / 100
        assert abs(target.sum()) < 1e-8
        separate, joint = compare(votes, x, y, target)
        print(
            f"{r['target']:9s}",
            *(f"{v:10.6f}" for v in separate),
            f"{joint:10.6f} {joint - separate.max():13.7f}",
        )
        assert abs(joint - float(r["minimum"])) < 1e-5
        assert abs(joint - separate.max()) < 1e-5
        rows.append([labels[r["target"]], *(f"{v:.2f}" for v in [*separate, joint])])

    # Hypothetical illustration. Two equal units, each with 50% graduates.
    single, joint = compare(
        np.ones(2),
        np.array([0.5, 0.5]),
        np.array([[0.40, 0.35, 0.20, 0.05], [0.05, 0.05, 0.45, 0.45]]),
        np.array([0.15, 0.15, -0.15, -0.15]),
    )
    print("Illustration", *(f"{v:.2f}" for v in single), "joint", f"{joint:.2f}")
    np.testing.assert_allclose([*single, joint], [20, 20, 15, 20, 30], atol=1e-6)
    print("PASS: six published minima and the illustrative case verified.")
    return rows


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("root", type=Path, default=Path("."), nargs="?")
    main(parser.parse_args().root)
