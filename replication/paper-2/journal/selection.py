"""Recompute Paper 2's order-averaged decompositions from ordinary returns."""

from pathlib import Path

import numpy as np
import pandas as pd

HERE = Path(__file__).resolve().parent
STUDY = HERE.parent / "papers" / "02-selection"
DATA = HERE.parent / "data" / "research"
OUTPUT = HERE / "02-selection" / "decomposition.csv"
CHOICES = ["PNP", "PPD", "PIP", "pair"]


def decompose(full, selected):
    """Average the two paths from the panel to the represented municipalities."""
    local = full.loc[selected.index]
    w = selected.votes / selected.votes.sum()
    r = local.votes / local.votes.sum()
    a = local[CHOICES].div(local.votes, axis=0) * 100
    m = selected[CHOICES].div(selected.votes, axis=0) * 100
    M, W, B, R = w @ m, w @ a, r @ m, r @ a
    A = 100 * full[CHOICES].sum() / full.votes.sum()
    within_panel, mix_full = M - W, W - R
    mix_selected, within_full = M - B, B - R
    within = (within_panel + within_full) / 2
    mix = (mix_full + mix_selected) / 2
    omission = R - A
    np.testing.assert_allclose(within + mix + omission, M - A, atol=1e-10)
    return pd.DataFrame({
        "matched": M, "full": A, "within": within, "mix": mix, "omitted": omission, "gap": M - A,
        "within_panel": within_panel, "mix_full": mix_full, "mix_selected": mix_selected,
        "within_full": within_full,
    }).rename_axis("party").reset_index()


def calculate():
    # Rebuild the original four-election screen in both coordinate systems.
    links = pd.read_csv(DATA / "evidence.csv").merge(
        pd.read_csv(STUDY / "inputs/edges.csv"), on=["id", "key"], validate="one_to_one")
    links = links.query("listed_2012 & listed_2016 & label_agrees & vtd").copy()
    links["local_check"] = links.local_check.fillna(1)
    common = ["edge", "pop", "local_check", "overlap_pop10", "overlap_pop20"]
    grids = {"degrees": ["area", "area_2010_2020", "inside_precinct"],
             "32161": ["local_area", "local_first", "local_inside"]}
    units = pd.read_csv(DATA / "selection/units.csv").query("year == 2024").copy()
    units["pair"] = units.PNP + units.PPD
    assert units.key.is_unique and len(units) == 1291 and units.votes.sum() == 1065658
    counts = CHOICES + ["votes"]
    full = units.groupby("id")[counts].sum()
    sweep = pd.read_csv(STUDY / "results/sweep.csv").query("year == 2024")
    base = pd.read_csv(STUDY / "results/shares.csv").query("year == 2024 & panel == 'main'")
    rows = []
    for cutoff in sorted(sweep.threshold.unique()):
        matches = {}
        for crs, area in grids.items():
            keep = links.loc[links[common + area].ge(cutoff).all(axis=1)]
            assert keep.end.is_unique and keep.key.is_unique
            matches[crs] = set(zip(keep.id, keep.end))
        assert matches["degrees"] == matches["32161"]
        # The 2024 vote counts use endpoint identifiers, not historical keys.
        keys = pd.DataFrame(sorted(matches["degrees"]), columns=["id", "end"])
        m = units.merge(keys, left_on=["id", "key"],
                        right_on=["id", "end"], validate="one_to_one")
        assert len(m) == len(keys)
        selected = m.groupby("id")[counts].sum()
        split = decompose(full, selected)
        coverage = 100 * m.votes.sum() / units.votes.sum()
        pip = split.set_index("party").loc["PIP"]
        old = sweep[sweep.threshold == cutoff]
        assert len(old) == 2
        for row in old.itertuples():
            assert (len(m), len(selected)) == (row.n, row.towns)
            np.testing.assert_allclose([coverage, pip.gap], [row.coverage, row.gap], atol=1e-8, rtol=0)
        if cutoff == .98:
            assert set(m.key) == set(units[units.matched].key)
            expected = base.copy()
            for key in ("mix", "within"):
                expected[key] = (base[key] + base["reverse_" + key]) / 2
            cols = ["matched", "full", "within", "mix", "omitted", "gap"]
            np.testing.assert_allclose(split.set_index("party").loc[CHOICES, cols],
                                       expected.set_index("party").loc[CHOICES, cols],
                                       rtol=0, atol=1e-8)
        rows.append(split.assign(threshold=cutoff, n=len(m), towns=len(selected), coverage=coverage))
    return pd.concat(rows, ignore_index=True)


def csv_data(frame):
    return frame.to_csv(index=False, float_format="%.8f")


def article_tables(results):
    """Produce the two tables using unrounded values from the same calculation."""
    def points(value):
        return f"{value:.2f}".replace("-", "−")

    def contributions(row):
        return [points(v) for v in (row.within, row.mix, row.omitted, row.gap)]

    fields = ["Within", "Mix", "Omission", "Gap"]
    parties = [["Line", "Panel %", "Full %", *fields]]
    for row in results[results.threshold == .98].itertuples():
        parties.append([row.party.upper(), points(row.matched), points(row.full),
                        *contributions(row)])
    thresholds = [["Cutoff %", "Units", "Towns", "Votes %", *fields]]
    for row in results[results.party == "PIP"].itertuples():
        thresholds.append([f"{100*row.threshold:g}", str(row.n), str(row.towns),
                           points(row.coverage), *contributions(row)])
    return parties, thresholds


if __name__ == "__main__":
    results = calculate()
    OUTPUT.write_text(csv_data(results))
    pip = results.query("threshold == 0.98 and party == 'PIP'").iloc[0]
    corrected = pip.matched - pip.mix_selected
    annual = pd.read_csv(STUDY / "results/calibration.csv").query(
        "year == 2024 and party == 'PIP'").adjusted.item()
    gap = corrected - pip.full
    assert round(corrected, 2) == 31.94 and round(gap, 2) == -2.52
    assert round(annual - gap, 2) == 0.22
    print(f"Wrote {len(results)} rows for Tables 2 and 3. "
          f"Municipal estimate {corrected:.2f}%, error {gap:.2f} points. "
          f"Annual calibration error {annual:.2f} points.")
