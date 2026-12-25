"""How much do graduates and other voters differ within the same place?

Reads the extracts written by survey_extract.py and writes the estimates quoted in
Paper 3 to 03-inference/local-gaps.csv. Requires NumPy and pandas.

An area's weight is the survey counterpart of a_i in equation (4), W1 W0 / (W1 + W0),
where W1 and W0 are the summed survey weights of graduates and other voters. The
weighted mean difference is then the coefficient from a weighted regression with area
fixed effects. The mean square subtracts the sampling variance of each area's
difference. Its root bounds the average absolute difference (Cauchy-Schwarz) and
cannot be smaller than the absolute mean, so that floor applies to every draw.
"""

import csv
import io
from pathlib import Path

import numpy as np
import pandas as pd

FOLDER = Path(__file__).resolve().parent / "03-inference"
OUTPUT = FOLDER / "local-gaps.csv"
WVS = FOLDER / "local-gaps-wvs.csv"
FIELDS = ["survey", "area", "choice", "areas", "voters", "pooled",
          "mean", "mean_low", "mean_high", "rms", "rms_low", "rms_high"]
DRAWS = 2000


def summarize(data, area, choice):
    """One row per area holding voters from both groups."""
    y = (data.choice == choice).to_numpy(float) * 100
    w = data.weight.to_numpy(float)
    g = data.graduate.to_numpy(int)
    cell = pd.factorize(data[area])[0] * 2 + g
    k = 2 * (cell.max() // 2 + 1)
    W, W2, n = (np.bincount(cell, v, k) for v in (w, w * w, np.ones_like(w)))
    with np.errstate(invalid="ignore", divide="ignore"):
        mean = np.bincount(cell, w * y, k) / W
        square = np.bincount(cell, w * (y - mean[cell]) ** 2, k)
        W, W2, n, mean, square = (v.reshape(-1, 2) for v in (W, W2, n, mean, square))
        both = (n > 0).all(axis=1)
        return np.column_stack([
            W.prod(axis=1) / W.sum(axis=1), mean[:, 1] - mean[:, 0], (W2 / W**2).sum(axis=1),
            square.sum(axis=1), (W - W2 / W).sum(axis=1), n.sum(axis=1)])[both]


def moments(table):
    """Weighted mean difference and mean squared difference net of sampling variance."""
    a, d, noise, square, freedom, _ = table.T
    variance = square.sum() / freedom.sum()
    return np.average(d, weights=a), np.average(d * d - variance * noise, weights=a)


def estimate(data, area, choice, survey, name, people=False):
    """Percentile ranges resample areas and, with few areas, also people within them."""
    table = summarize(data, area, choice)
    rng = np.random.default_rng(20241105)
    draws = []
    groups = [g.reset_index(drop=True) for _, g in data.groupby(area)] if people else []
    for _ in range(DRAWS):
        if people:
            picked = [groups[j].iloc[rng.integers(0, len(groups[j]), len(groups[j]))].assign(**{area: i})
                      for i, j in enumerate(rng.integers(0, len(groups), len(groups)))]
            draws.append(moments(summarize(pd.concat(picked), area, choice)))
        else:
            draws.append(moments(table[rng.integers(0, len(table), len(table))]))
    values = np.array([moments(table), *draws])
    values[:, 1] = np.sqrt(np.maximum(values[:, 1], values[:, 0] ** 2))
    (mean, rms), draws = values[0], values[1:]
    low, high = np.percentile(draws, [2.5, 97.5], axis=0)
    pooled = [np.average(p.choice == choice, weights=p.weight) * 100
              for _, p in data.groupby("graduate")]
    return [survey, name, choice, len(table), int(table[:, 5].sum()), pooled[1] - pooled[0],
            mean, low[0], high[0], rms, low[1], high[1]]


def calculate():
    ces = pd.read_csv(FOLDER / "survey-ces.csv")
    utah = pd.read_csv(FOLDER / "survey-utah.csv").assign(weight=1.)
    rows = []
    for area, name in (("state", "State"), ("county", "County"), ("zip", "ZIP code")):
        rows += [estimate(ces, area, c, "CES 2024", name) for c in ("Harris", "Trump")]
    rows += [estimate(ces[ces.hispanic == 1], "county", c, "CES 2024, Hispanic", "County")
             for c in ("Harris", "Trump")]
    rows += [estimate(utah, "place", c, "Utah 2016", "Polling place")
             for c in ("Trump", "Clinton", "McMullin")]
    return rows


def appendix_table():
    """Format the stored estimates as Table A13."""
    rows = pd.concat([pd.read_csv(OUTPUT), pd.read_csv(WVS)])
    short = {"CES 2024": "CES", "CES 2024, Hispanic": "Hispanic", "Utah 2016": "Utah",
             "Puerto Rico 2018": "Puerto Rico"}
    table = [["Survey", "Place", "Choice", "Voters", "Mean", "Upper limit"]]
    for r in rows.itertuples():
        mean = f"{r.mean:.1f} ({r.mean_low:.1f} to {r.mean_high:.1f})".replace("-", "\u2212")
        limit = f"{r.rms:.1f} ({r.rms_low:.1f} to {r.rms_high:.1f})"
        table.append([short[r.survey], r.area, r.choice, f"{r.voters:,}",
                      mean, "\u2014" if r.survey == "Puerto Rico 2018" else limit])
    return table


def csv_data(rows):
    out = io.StringIO()
    writer = csv.writer(out, lineterminator="\n")
    writer.writerow(FIELDS)
    writer.writerows([f"{v:.6f}" if isinstance(v, float) else v for v in row] for row in rows)
    return out.getvalue()


if __name__ == "__main__":
    results = calculate()
    OUTPUT.write_text(csv_data(results), encoding="utf-8")
    print(csv_data(results), end="")
