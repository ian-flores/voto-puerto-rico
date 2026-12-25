"""Turnout and income by county and income group, for all and for stable precincts.

Usage: python us_turnout_extract.py VEST_DIR CENSUS2020_DIR CENSUS2010_DIR ACS_FILE STATE > OUT/STATE.csv
       python us_turnout_extract.py --combine OUT
Requires GeoPandas. The second command writes 02-selection/us-income.csv.

The first two folders are described in us_extract.py. CENSUS2010_DIR holds the 2010
PL 94-171 state files, like ny2010.pl.zip. ACS_FILE is acsdt5y2020-b19013.dat.
Votes are all presidential votes. Adults in 2016 interpolate the 2010 and 2020
censuses. Income is the adult-weighted mean of block-group median household
income (ACS 2016-2020) and is the same measure in both years.
"""

import sys
import zipfile
from pathlib import Path

import geopandas as gpd
import numpy as np
import pandas as pd
import us_extract as ux

HERE = Path(__file__).resolve().parent



def all_votes(folder, state, year):
    """All presidential votes, in the row order used by us_extract.load_returns."""
    g = gpd.read_file(f"zip://{folder}/{state}_20{year}.zip")
    g = g.rename(columns={c: c.upper() for c in g if c != "geometry"})
    pre = [c for c in g if c.startswith(f"G{year}PRE")]
    return g.loc[g.geometry.notna(), pre].sum(axis=1).to_numpy(float), pre


def blocks_2010(folder, state):
    with zipfile.ZipFile(Path(folder) / f"{state}2010.pl.zip") as z:
        rows = [(x[18:25].decode(), x[336:347].decode(), x[347:359].decode())
                for x in z.open(f"{state}geo2010.pl") if x[8:11] == b"750"]
        geo = pd.DataFrame(rows, columns=["rec", "lat", "lon"])
        data = pd.read_csv(z.open(f"{state}000022010.pl"), header=None,
                           usecols=[4, ux.ADULTS], dtype={4: str})
    b = geo.merge(data, left_on="rec", right_on=4, validate="1:1")
    lon, lat = b.lon.astype(float), b.lat.astype(float)
    assert lon.between(-180, 180).all() and lat.between(18, 72).all()
    return gpd.GeoDataFrame({"adults": b[ux.ADULTS]}, geometry=gpd.points_from_xy(lon, lat),
                            crs=4269).to_crs(5070)


def block_groups(folder, state):
    """Block-group code for each 2020 block, in the row order of us_extract.load_blocks."""
    with zipfile.ZipFile(Path(folder) / f"{state}2020.pl.zip") as z:
        geo = pd.concat(c[c[2] == "750"] for c in pd.read_csv(
            z.open(f"{state}geo2020.pl"), sep="|", header=None, dtype=str, encoding="latin-1",
            usecols=[2, 9], chunksize=200_000))
    return geo[9].str[:12].to_numpy()


def extract(vest, census20, census10, acs, state):
    a, _ = ux.load_returns(vest, state, "16", "DCLI")
    b, _ = ux.load_returns(vest, state, "20", "DBID")
    a["votes"], cols_a = all_votes(vest, state, "16")
    b["votes"], cols_b = all_votes(vest, state, "20")
    assert (a.votes >= a.two).all() and (b.votes >= b.two).all()
    new = ux.load_blocks(census20, state)
    new["bg"] = block_groups(census20, state)
    assert (new.bg.str[:5] == new.county).all()
    income = pd.read_csv(acs, sep="|", usecols=["GEO_ID", "B19013_E001"])
    income = income[income.GEO_ID.str.startswith("1500000US")]
    income = income.set_index(income.GEO_ID.str[9:]).B19013_E001
    new["income"] = new.bg.map(income.where(income > 0))
    old = blocks_2010(census10, state)

    (in_a, _), (in_b, _), (old_a, _) = ux.place(new, a), ux.place(new, b), ux.place(old, a)
    a["county"], b["county"] = ux.county_of(a, new, in_a), ux.county_of(b, new, in_b)
    pair = ux.links(a, b, new, in_a, in_b)
    known = new[new.income.notna()]
    for f, where in ((a, in_a), (b, in_b)):
        f["adults"] = new.adults.groupby(where).sum().reindex(f.index, fill_value=0)
        w = known.adults.groupby(where[known.index]).sum().reindex(f.index)
        total = (known.adults * known.income).groupby(where[known.index]).sum().reindex(f.index)
        f["income"] = (total / w.where(w > 0)).round(0)
        f["income_cover"] = (w / f.adults.where(f.adults > 0)).fillna(0).round(4)
    a["adults"] = .4 * old.adults.groupby(old_a).sum().reindex(a.index, fill_value=0) + .6 * a.adults
    for f in (a, b):
        f["link"] = 0.0
    pair["link"] = pair[["area", "people"]].min(axis=1)
    pair = pair[pair.link >= .9]
    assert pair.i.is_unique and pair.j.is_unique
    a.loc[pair.i, "link"], b.loc[pair.j, "link"] = pair.link.to_numpy(), pair.link.to_numpy()
    a["pair"], b["pair"] = -1, -1
    a.loc[pair.i, "pair"], b.loc[pair.j, "pair"] = np.arange(len(pair)), np.arange(len(pair))
    out = pd.concat([a.assign(year=2016), b.assign(year=2020)])
    out["state"] = state.upper()
    print(state, "votes", a.votes.sum(), b.votes.sum(), "adults", round(a.adults.sum()), b.adults.sum(),
          cols_a, cols_b, file=sys.stderr)
    print(out[["state", "year", "county", "votes", "two", "d", "adults", "income", "income_cover",
               "link", "pair"]].to_csv(index=False, float_format="%.6g"), end="")


def group(incomes, adults, shares):
    """Adult-weighted income cut points."""
    order = np.argsort(incomes.to_numpy(), kind="stable")
    x, w = incomes.to_numpy()[order], adults.to_numpy()[order]
    reached = np.cumsum(w) / w.sum()
    return [x[np.argmax(reached >= s)] for s in shares]


def combine(folder):
    d = pd.concat(pd.read_csv(f, dtype={"county": str}) for f in sorted(Path(folder).glob("??.csv")))
    assert d.state.nunique() == 51
    d = d[~d.state.isin(["KY", "NJ"])]
    usable = (d.adults > 0) & d.income.notna()
    print("Votes without income, %:", (100 * d[~usable].groupby("year").votes.sum()
                                       / d.groupby("year").votes.sum()).round(2).to_dict())
    d = d[usable].copy()
    # Income groups are set by the 2020 precincts and applied to both years.
    now = d[d.year == 2020]
    d["decile"] = 1 + np.searchsorted(group(now.income, now.adults, np.arange(1, 10) / 10),
                                      d.income, side="right")
    for state, g in d.groupby("state"):
        now = g[g.year == 2020]
        cuts = group(now.income, now.adults, np.arange(1, 5) / 5)
        d.loc[d.state == state, "quintile"] = 1 + np.searchsorted(cuts, g.income, side="right")
    parts = [d.assign(sample="all")]
    for cutoff in ux.THRESHOLDS:
        m = d[d.link >= cutoff - 1e-9]
        # Keep links whose two precincts are both usable.
        m = m[m.groupby(["state", "pair"]).year.transform("size") == 2]
        parts.append(m.assign(sample=f"{cutoff:.2f}"))
    out = pd.concat(parts).astype({"quintile": int})
    out = out.groupby(["state", "sample", "year", "county", "decile", "quintile"],
                      as_index=False)[["votes", "adults"]].sum()
    out[["votes", "adults"]] = out[["votes", "adults"]].round().astype(int)
    out.to_csv(HERE / "02-selection/us-income.csv", index=False)
    print("Wrote", len(out), "rows")


if __name__ == "__main__":
    if sys.argv[1] == "--combine":
        combine(sys.argv[2])
    else:
        extract(*sys.argv[1:])
