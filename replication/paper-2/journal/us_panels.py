"""Compare stable-precinct swings with full returns in the U.S. states, 2016 to 2020.

Reads the county extract written by us_extract.py. Writes one row per state and
overlap cutoff to 02-selection/us-states.csv. Shares are Democratic percentages
of the two-party presidential vote. Swings and errors are in percentage points.
"""

from pathlib import Path

import numpy as np
import pandas as pd

HERE = Path(__file__).resolve().parent
INPUT = HERE / "02-selection/us-counties.csv"
OUTPUT = HERE / "02-selection/us-states.csv"


def share(frame):
    return 100 * frame.democratic.sum() / frame.two_party.sum()


def compare(full, panel):
    """Panel error and what county totals alone say about it."""
    rate, weight, p_rate, p_weight, total = {}, {}, {}, {}, {}
    f = {y: full.loc[y].query("two_party > 0") for y in (2016, 2020)}
    p = {y: panel.loc[y].query("two_party > 0") for y in (2016, 2020)}
    kept = p[2016].index.intersection(p[2020].index)
    for y in (2016, 2020):
        total[y] = share(f[y])
        rate[y] = 100 * f[y].democratic / f[y].two_party
        weight[y] = f[y].two_party / f[y].two_party.sum()
        p_rate[y] = 100 * p[y].democratic / p[y].two_party
        p_weight[y] = p[y].two_party / p[y].two_party.sum()
    swing = total[2020] - total[2016]

    def change(value):
        return value(2020) - value(2016) - swing

    # Panel county weights applied to full county returns, year by year and fixed at 2016.
    current = change(lambda y: (p_weight[y] * rate[y].reindex(p_weight[y].index)).sum())
    fixed = change(lambda y: (p_weight[2016] * rate[y].reindex(p_weight[2016].index)).sum())
    # Selected county shares averaged with full county votes.
    weighted = change(lambda y: np.average(p_rate[y][kept], weights=f[y].two_party[kept]))
    distance = p_weight[2020].reindex(weight[2020].index, fill_value=0).sub(weight[2020]).abs().sum() / 2
    return {
        "units_2016": f[2016].units.sum(), "units_2020": f[2020].units.sum(),
        "linked": p[2020].units.sum(), "counties": len(f[2020]), "counties_linked": len(kept),
        "coverage": 100 * p[2020].two_party.sum() / f[2020].two_party.sum(), "distance": distance,
        "state_swing": swing, "panel_swing": share(p[2020]) - share(p[2016]),
        "error": share(p[2020]) - share(p[2016]) - swing,
        "county_weights": current, "fixed_weights": fixed, "reweighted_error": weighted,
        "level_error": share(p[2020]) - total[2020],
        "level_reweighted": np.average(p_rate[2020][kept], weights=f[2020].two_party[kept]) - total[2020],
    }


def calculate():
    data = pd.read_csv(INPUT, dtype={"county": str, "sample": str})
    assert data.state.nunique() == 51 and not data.duplicated(["state", "sample", "year", "county"]).any()
    rows = []
    for state, s in data.groupby("state"):
        by = {k: g.set_index(["year", "county"]) for k, g in s.groupby("sample")}
        for cutoff in ("0.90", "0.95", "0.98"):
            both = by["all"].two_party.reindex(by[cutoff].index)
            assert (by[cutoff].two_party <= both).all()
            r = compare(by["all"], by[cutoff])
            # A state that reports far fewer units in 2020 cannot be linked by precinct.
            comparable = r["units_2020"] >= r["units_2016"] / 2
            rows.append({"state": state, "cutoff": float(cutoff), "comparable": comparable} | r)
    return pd.DataFrame(rows)


def city(cutoff="0.98"):
    """New York City's share of the state's two-party vote, and swings inside and outside it."""
    data = pd.read_csv(INPUT, dtype={"county": str, "sample": str}).query("state == 'NY'")
    inside = data.county.isin(["36005", "36047", "36061", "36081", "36085"])
    out = {}
    for sample in ("all", cutoff):
        for year in (2016, 2020):
            rows = (data["sample"] == sample) & (data.year == year)
            out[sample, year] = (100 * data[rows & inside].two_party.sum() / data[rows].two_party.sum(),
                                 share(data[rows & inside]), share(data[rows & ~inside]))
    return out


def summary(results):
    """Average errors and the success of county weights at each cutoff."""
    rows = {}
    for cutoff, g in results[results.comparable].groupby("cutoff"):
        raw, fixed = g.error.abs(), g.reweighted_error.abs()
        clear = g[raw > .1]
        rows[cutoff] = {
            "n": len(g), "small": (raw <= .2).sum(), "raw": raw.mean(), "reweighted": fixed.mean(),
            # Changes within 0.005 points count as no change.
            "better": (fixed < raw - .005).sum(), "worse": (fixed > raw + .005).sum(),
            "current": g.county_weights.corr(g.error), "fixed": g.fixed_weights.corr(g.error),
            "clear": len(clear), "current_sign": (clear.county_weights * clear.error > 0).sum(),
            "fixed_sign": (clear.fixed_weights * clear.error > 0).sum(),
            "coverage": g.coverage.corr(raw, method="spearman"),
        }
    return pd.DataFrame(rows).T


def points(value):
    text = f"{value:.2f}".replace("-", "−")
    return "0.00" if text == "−0.00" else text


def article_table(results):
    """Jurisdictions whose panel swing misses by more than 0.2 points at 98%."""
    g = results[results.comparable & (results.cutoff == .98) & (results.error.abs() > .2)]
    table = [["State", "Votes %", "Full", "Panel", "Error", "Weights", "Reweighted"]]
    for r in g.sort_values("error", key=abs, ascending=False).itertuples():
        table.append([r.state, *map(points, (r.coverage, r.state_swing, r.panel_swing, r.error,
                                             r.county_weights, r.reweighted_error))])
    return table


def appendix_tables(results):
    cutoffs = [["Cutoff %", "Raw", "Reweighted", "Better", "Worse", "Current r", "Fixed r"]]
    for cutoff, r in summary(results).iterrows():
        cutoffs.append([f"{100*cutoff:.0f}", points(r.raw), points(r.reweighted), f"{r.better:.0f}",
                        f"{r.worse:.0f}", points(r.current), points(r["fixed"])])
    states = [["State", "2020 units", "Linked", "Votes %", "Full", "Error", "Weights", "Reweighted"]]
    for r in results[results.cutoff == .98].sort_values("state").itertuples():
        states.append([r.state, f"{r.units_2020:.0f}", f"{r.linked:.0f}", *map(points, (
            r.coverage, r.state_swing, r.error, r.county_weights, r.reweighted_error))])
    return cutoffs, states


def csv_data(frame):
    return frame.to_csv(index=False, float_format="%.6f")


if __name__ == "__main__":
    results = calculate()
    OUTPUT.write_text(csv_data(results))
    print(f"Wrote {len(results)} state comparisons.")
    print(summary(results).round(3).to_string())
