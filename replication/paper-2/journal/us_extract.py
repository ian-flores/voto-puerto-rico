"""Extract county totals for all and for stable precincts, 2016 and 2020.

Usage: python us_extract.py VEST_DIR CENSUS_DIR STATE > STATE.csv
Requires GeoPandas. The combined output is 02-selection/us-counties.csv.

VEST_DIR holds the state files of doi:10.7910/DVN/NH5S2I (2016) and
doi:10.7910/DVN/K7760H (2020), named like ny_2016.zip and ny_2020.zip.
CENSUS_DIR holds the 2020 Census PL 94-171 state files, like ny2020.pl.zip.

Precincts are linked when both their area and their 2020 Census adults have an
intersection over union of at least the threshold.
"""

import sys
import warnings
import zipfile
from pathlib import Path

import geopandas as gpd
import numpy as np
import pandas as pd

warnings.filterwarnings("ignore")
THRESHOLDS = (.90, .95, .98)
ADULTS = 5 + 71  # P4 total: adults


def load_returns(folder, state, year, dem):
    g = gpd.read_file(f"zip://{folder}/{state}_20{year}.zip")
    g = g.rename(columns={c: c.upper() for c in g if c != "geometry"})
    dem, rep = f"G{year}PRE{dem}", f"G{year}PRERTRU"
    located = g.geometry.notna()
    lost = g.loc[~located, [dem, rep]].to_numpy().sum()
    g = g[located].to_crs(5070).reset_index(drop=True)
    g["geometry"] = g.geometry.make_valid()
    out = gpd.GeoDataFrame({"d": g[dem].astype(float), "two": (g[dem] + g[rep]).astype(float)},
                           geometry=g.geometry)
    return out, lost


def load_blocks(folder, state):
    with zipfile.ZipFile(Path(folder) / f"{state}2020.pl.zip") as z:
        geo = pd.concat(c[c[2] == "750"] for c in pd.read_csv(
            z.open(f"{state}geo2020.pl"), sep="|", header=None, dtype=str, encoding="latin-1",
            usecols=[2, 7, 9, 92, 93], chunksize=200_000))
        data = pd.read_csv(z.open(f"{state}000022020.pl"), sep="|", header=None,
                           usecols=[4, ADULTS], dtype={4: str})
    b = geo.merge(data, left_on=7, right_on=4, validate="1:1")
    lon, lat = b[93].astype(float), b[92].astype(float)
    assert lon.between(-180, 180).all() and lat.between(18, 72).all()
    return gpd.GeoDataFrame({"county": b[9].str[:5], "adults": b[ADULTS]},
                            geometry=gpd.points_from_xy(lon, lat), crs=4269).to_crs(5070)


def place(blocks, shapes):
    """Precinct holding each block's internal point; nearest within 500 m if none."""
    hit = gpd.sjoin(blocks[["geometry"]], shapes[["geometry"]], predicate="within")["index_right"]
    overlap = blocks.adults[hit.index[hit.index.duplicated()].unique()].sum()
    hit = hit[~hit.index.duplicated()].reindex(blocks.index)
    miss = hit.isna() & (blocks.adults > 0)
    if miss.any():
        near = gpd.sjoin_nearest(blocks.loc[miss, ["geometry"]], shapes[["geometry"]],
                                 max_distance=500)["index_right"]
        hit.loc[miss] = near[~near.index.duplicated()].reindex(blocks.index[miss])
    return hit, overlap


def county_of(shapes, blocks, where):
    """County holding most of a precinct's adults, then most blocks, then the nearest block."""
    t = pd.DataFrame({"p": where, "c": blocks.county, "a": blocks.adults, "n": 1}).dropna()
    t = t.groupby(["p", "c"], as_index=False)[["a", "n"]].sum().sort_values(["a", "n"])
    county = t.drop_duplicates("p", keep="last").set_index("p").c.reindex(shapes.index)
    miss = county.isna()
    if miss.any():
        near = gpd.sjoin_nearest(shapes.loc[miss, ["geometry"]], blocks[["county", "geometry"]])
        county.loc[miss] = near.county[~near.index.duplicated()]
    return county


def links(a, b, blocks, in_a, in_b):
    """Area and adult intersection over union for every pair sharing adults or area."""
    pair = gpd.sjoin(a[["geometry"]], b[["geometry"]], predicate="intersects")["index_right"]
    pair = pair.reset_index()
    pair.columns = ["i", "j"]
    A, B = a.geometry.values, b.geometry.values
    shared = A[pair.i.values].intersection(B[pair.j.values]).area
    pair["area"] = shared / (A.area[pair.i.values] + B.area[pair.j.values] - shared)
    t = pd.DataFrame({"i": in_a, "j": in_b, "n": blocks.adults}).dropna().astype(
        {"i": int, "j": int}).groupby(["i", "j"], as_index=False).n.sum()
    left = blocks.adults.groupby(in_a).sum().reindex(a.index, fill_value=0)
    right = blocks.adults.groupby(in_b).sum().reindex(b.index, fill_value=0)
    pair = pair.merge(t, how="left", on=["i", "j"]).fillna({"n": 0})
    union = left.loc[pair.i].to_numpy() + right.loc[pair.j].to_numpy() - pair.n
    pair["people"] = np.where(union > 0, pair.n / union.where(union > 0, 1), 0)
    return pair


def analyse(state, vest, census):
    a, lost_a = load_returns(vest, state, "16", "DCLI")
    b, lost_b = load_returns(vest, state, "20", "DBID")
    blocks = load_blocks(census, state)
    (in_a, over_a), (in_b, over_b) = place(blocks, a), place(blocks, b)
    a["county"], b["county"] = county_of(a, blocks, in_a), county_of(b, blocks, in_b)
    pair = links(a, b, blocks, in_a, in_b)
    parts = []
    for year, f in ((2016, a), (2020, b)):
        parts.append(f.assign(year=year, sample="all", units=1))
    for cut in THRESHOLDS:
        m = pair[(pair.area >= cut) & (pair.people >= cut)]
        assert m.i.is_unique and m.j.is_unique
        parts.append(a.loc[m.i].assign(year=2016, sample=f"{cut:.2f}", units=1))
        parts.append(b.loc[m.j].assign(year=2020, sample=f"{cut:.2f}", units=1))
    rows = pd.concat(pd.DataFrame(p.drop(columns="geometry")) for p in parts)
    rows = rows.groupby(["sample", "year", "county"], as_index=False)[["units", "d", "two"]].sum()
    rows[["d", "two"]] = rows[["d", "two"]].round().astype(int)
    print(state, "unplaced adults", blocks.adults[in_a.isna() | in_b.isna()].sum(),
          "adults in overlapping precincts", max(over_a, over_b),
          "votes without a map", int(lost_a + lost_b), file=sys.stderr)
    return rows.rename(columns={"d": "democratic", "two": "two_party"}).assign(state=state.upper())


if __name__ == "__main__":
    vest, census, state = sys.argv[1:]
    print(analyse(state, vest, census)[["state", "sample", "year", "county", "units", "democratic",
                                        "two_party"]].to_csv(index=False), end="")
