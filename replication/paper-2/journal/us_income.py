"""Change in the income gap in turnout from 2016 to 2020, all against stable precincts.

Reads the grouped counts written by us_turnout_extract.py. Turnout is presidential
votes per adult. The national gap compares the richest and poorest tenths of
precincts, weighted by adults. The state gap compares each state's richest and
poorest fifths. Writes 02-selection/us-income-gaps.csv, in percentage points.
"""

from pathlib import Path

import pandas as pd

HERE = Path(__file__).resolve().parent
INPUT = HERE / "02-selection/us-income.csv"
OUTPUT = HERE / "02-selection/us-income-gaps.csv"


def gaps(frame, by):
    """Turnout gap in each year between the highest and lowest income groups."""
    t = frame.groupby(["year", by])[["votes", "adults"]].sum()
    rate = (100 * t.votes / t.adults).unstack()
    # The outer groups must exist in both years.
    top, bottom = {"decile": (10, 1), "quintile": (5, 1)}[by]
    return rate[top] - rate[bottom]


def reweight(panel, full):
    """Give each county its full number of adults in each year."""
    keys = ["state", "county", "year"]
    ratio = full.groupby(keys).adults.sum() / panel.groupby(keys).adults.sum()
    r = panel[keys].merge(ratio.rename("r").reset_index(), on=keys, how="left").r.to_numpy()
    return panel.assign(votes=panel.votes * r, adults=panel.adults * r)


def compare(data, by):
    full = data[data["sample"] == "all"]
    truth, rows = gaps(full, by), []
    for cutoff in ("0.90", "0.95", "0.98"):
        panel = data[data["sample"] == cutoff]
        raw, fixed = gaps(panel, by), gaps(reweight(panel, full), by)
        change = truth[2020] - truth[2016]
        rows.append({
            "cutoff": float(cutoff),
            "coverage": 100 * panel[panel.year == 2020].votes.sum() / full[full.year == 2020].votes.sum(),
            "full_2016": truth[2016], "full_2020": truth[2020], "full_change": change,
            "panel_2016": raw[2016], "panel_2020": raw[2020], "panel_change": raw[2020] - raw[2016],
            "reweighted_2016": fixed[2016], "reweighted_2020": fixed[2020],
            "reweighted_change": fixed[2020] - fixed[2016],
            "error": raw[2020] - raw[2016] - change,
            "reweighted_error": fixed[2020] - fixed[2016] - change})
    return pd.DataFrame(rows)


def calculate():
    data = pd.read_csv(INPUT, dtype={"county": str, "sample": str})
    assert data.state.nunique() == 49
    parts = [compare(data, "decile").assign(area="All"),
             compare(data[data.state != "CA"], "decile").assign(area="Without CA")]
    parts += [compare(g, "quintile").assign(area=state) for state, g in data.groupby("state")]
    out = pd.concat(parts, ignore_index=True)
    return out[["area", *[c for c in out if c != "area"]]]


def summary(results):
    """State errors at 98% overlap."""
    s = results[results.area.str.len().eq(2) & (results.cutoff == .98)]
    raw, fixed = s.error.abs(), s.reweighted_error.abs()
    return {"n": len(s), "raw": raw.mean(), "reweighted": fixed.mean(), "large": (raw > 1).sum(),
            "large_states": s.area[raw > 1].tolist(), "under": (s.error < -.005).sum(),
            "better": (fixed < raw - .005).sum(), "worse": (fixed > raw + .005).sum(),
            "median": raw.median()}


def points(value):
    return f"{value:.2f}".replace("-", "−")


def appendix_table(results):
    table = [["Precincts", "2016", "2020", "Change", "2016 ex CA", "2020 ex CA", "Change ex CA"]]
    s = results[results.cutoff == .98].set_index("area").loc[["All", "Without CA"]]
    for label, key in (("All", "full"), ("Matched", "panel"), ("Reweighted", "reweighted")):
        table.append([label, *(points(s.loc[a, f"{key}_{c}"]) for a in s.index
                               for c in ("2016", "2020", "change"))])
    return table


def csv_data(frame):
    return frame.to_csv(index=False, float_format="%.6f")


if __name__ == "__main__":
    results = calculate()
    OUTPUT.write_text(csv_data(results))
    print(f"Wrote {len(results)} income comparisons.")
    print(results[results.area.isin(["All", "Without CA"])].round(2).to_string(index=False))
