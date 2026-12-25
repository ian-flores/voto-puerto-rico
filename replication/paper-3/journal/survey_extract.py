"""Extract the survey responses behind Paper 3's benchmark for local differences.

USAGE
    python journal/survey_extract.py --ces CCES24_Common_OUTPUT_vv_topost_final.csv \
        --utah "2016 STATA Data.tab" [--wvs WVS_Wave_7_Puerto_Rico_Csv_v5.1.csv]

Sources
    CES 2024, doi:10.7910/DVN/X11EP6 (CC0)
    2016 Utah Colleges Exit Poll, doi:10.7910/DVN/JU4GLQ (CC0)
    World Values Survey wave 7, Puerto Rico 2018, version 5.1. Its terms prohibit
    redistribution, so this script stores estimates and no responses.
"""

import argparse
from hashlib import md5
from pathlib import Path

import local_gaps
import pandas as pd

MD5 = {"ces": "b740b9305fee50e1a34656b513f55c57", "utah": "a8debd46d2af49e748fa5d8d6f01eed0"}


def label(values):
    """Replace area codes with serial numbers."""
    return pd.factorize(values, sort=True)[0]


def ces(path):
    d = pd.read_csv(path, low_memory=False, usecols=[
        "CC24_410", "educ", "race", "hispanic", "inputstate", "countyfips", "lookupzip",
        "vvweight_post", "TS_g2024"])
    # Codes 1-6 of TS_g2024 record how a validated ballot was cast. Code 7 did not vote.
    d = d[d.CC24_410.between(1, 8) & d.educ.between(1, 6) & d.vvweight_post.gt(0)
          & d.TS_g2024.between(1, 6) & d.lookupzip.notna() & d.countyfips.notna()]
    choice = d.CC24_410.map({1: "Harris", 2: "Trump"}).fillna("Other")
    return pd.DataFrame({
        "state": label(d.inputstate), "county": label(d.countyfips), "zip": label(d.lookupzip),
        "graduate": (d.educ >= 5).astype(int), "choice": choice,
        "hispanic": ((d.race == 3) | (d.hispanic == 1)).astype(int),
        "weight": d.vvweight_post.round(5)}), d


def utah(path):
    d = pd.read_csv(path, sep="\t", low_memory=False)
    d = d[d.educ.between(1, 5) & d.pres16.between(1, 5) & d.ppid.notna()]
    choice = d.pres16.map({1: "Trump", 2: "Clinton", 4: "McMullin"}).fillna("Other")
    return pd.DataFrame({"place": label(d.ppid), "graduate": (d.educ >= 4).astype(int),
                         "choice": choice}), d


def wvs(path):
    """Party intention within the 18 sampled municipalities."""
    d = pd.read_csv(path, sep=";", encoding="utf-8-sig", index_col=False, low_memory=False)
    assert len(d) == 1127 and (d.B_COUNTRY_ALPHA == "PRI").all()
    d = d[d.Q223.between(630001, 630004) & d.Q275.between(0, 8)]
    return pd.DataFrame({"town": label(d.N_TOWN), "graduate": (d.Q275 >= 6).astype(int),
                         "choice": d.Q223.map({630003: "PIP"}).fillna("Other"), "weight": 1.})


def main():
    parser = argparse.ArgumentParser(description=__doc__,
                                     formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--ces", type=Path, required=True)
    parser.add_argument("--utah", type=Path, required=True)
    parser.add_argument("--wvs", type=Path)
    args = parser.parse_args()
    for name, digest in MD5.items():
        assert md5(getattr(args, name).read_bytes()).hexdigest() == digest, name
    for name, build in (("ces", ces), ("utah", utah)):
        out, _ = build(getattr(args, name))
        out.to_csv(local_gaps.FOLDER / f"survey-{name}.csv", index=False, lineterminator="\n")
        print(name, len(out))
    if args.wvs:
        rows = [local_gaps.estimate(wvs(args.wvs), "town", "PIP", "Puerto Rico 2018",
                                    "Municipality", people=True)]
        local_gaps.WVS.write_text(local_gaps.csv_data(rows), encoding="utf-8")
        print(rows)


if __name__ == "__main__":
    main()
