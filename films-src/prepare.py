"""Prepare the datasets, caption tracks, chapter markers and fonts for the films."""

import csv
import itertools
import json
import textwrap
from collections import Counter, defaultdict
from pathlib import Path

from fontTools.ttLib import TTFont

ROOT = Path(__file__).resolve().parent
BUILD = ROOT / "build"
DOCS = ROOT.parent / "docs"
DATA = ROOT.parent / "replication"
BUILD.mkdir(exist_ok=True)

for font in ["fraunces", "hanken"]:
    face = TTFont(DOCS / f"fonts/{font}.woff2")
    face.flavor = None
    face.save(BUILD / f"{font}.ttf")


def read(name):
    with (DATA / name).open(encoding="utf8", newline="") as f:
        yield from csv.DictReader(f)


counts = defaultdict(Counter)
for row in read("paper-1/data/unit_results.csv"):
    if row["year"] in {"2020", "2024"}:
        counts[row["year"], row["municipality"]].update(
            {
                party: int(float(row[f"GOB_{party}"] or 0))
                for party in ["PNP", "PPD", "PIP", "MVC", "PD", "IND", "OTR"]
            }
        )


def metrics(c):
    grouped = [c["PNP"], c["PPD"], c["PIP"] + c["MVC"], c["PD"], c["IND"]]
    # The article uses separate candidates for the two change thresholds.
    leaders = c.copy()
    del leaders["OTR"]
    top_two = sum(sorted(leaders.values(), reverse=True)[:2])
    total = sum(c.values())
    return (
        c["PPD"] < sorted(grouped)[-2],
        100 * top_two / total,
        100 * (c["PNP"] + c["PPD"]) / total,
    )


atlas = json.loads((DOCS / "map.json").read_text())
for town in atlas["towns"]:
    old, new = [metrics(counts[y, town["name"]]) for y in ("2020", "2024")]
    town.update(out=new[0], earlier=old[0], rise=new[1] - old[1], fall=old[2] - new[2])

towns = atlas["towns"]
assert sum(d["out"] for d in towns) == 46
assert sum(d["out"] and d["earlier"] for d in towns) == 14
for threshold, expected in [(0, 29), (0.5, 22)]:
    assert sum(min(d["rise"], d["fall"]) > threshold for d in towns) == expected

atlas["shares"] = [
    [float(r["matched"]), float(r["full"])]
    for r in read("paper-2/papers/02-selection/results/shares.csv")
    if r["panel"] == "main" and r["party"] == "PIP"
]
atlas["cuts"] = [
    [float(r[x]) for x in ("threshold", "n", "mix", "gap")]
    for r in read("paper-2/journal/02-selection/decomposition.csv")
    if r["party"] == "PIP"
]
atlas["states"] = [
    [r["state"], float(r["error"]), float(r["reweighted_error"])]
    for r in read("paper-2/journal/02-selection/us-states.csv")
    if float(r["cutoff"]) == 0.98 and r["comparable"] == "True"
]
assert len(atlas["states"]) == 49
atlas["spread"] = {}
for year in ["2012", "2024"]:
    areas = defaultdict(Counter)
    for r in read("paper-2/data/research/selection/units.csv"):
        if r["year"] == year:
            areas[r["id"]].update(votes=float(r["votes"]), pip=float(r["PIP"]))
    atlas["spread"][year] = [
        100 * v["pip"] / v["votes"] for _, v in sorted(areas.items())
    ]
    assert len(areas) == 78

# Use Paper 3's electorate filter from journal/average_gap.py.
atlas["dots"] = [
    [
        100 * float(r["degree"]) / float(r["adult"]),
        100 * float(r["PIP"]) / float(r["valid"]),
    ]
    for r in read("paper-3/data/research/unit-ei/inputs.csv")
    if r["year"] == "2024"
    and all(float(r[c]) > 0 for c in ("PIP", "PNP", "PPD", "other"))
    and 0 < float(r["degree"]) < float(r["adult"])
]
assert len(atlas["dots"]) == 1285
(BUILD / "data.json").write_text(json.dumps(atlas))


def stamp(seconds):
    ms = round(seconds * 1000)
    return f"00:{ms // 60000:02}:{ms // 1000 % 60:02}.{ms % 1000:03}"


films = {}
for block in (ROOT / "transcript.txt").read_text().split("# ")[1:]:
    header, *lines = block.strip().splitlines()
    key, duration = header.split()
    chapters, cues = [], []
    for line in lines:
        start, _, text = line.partition(" ")
        if start.startswith("@"):
            chapters.append([float(start[1:]), text])
        else:
            cues.append((float(start), text))
    vtt = ["WEBVTT", ""]
    for (start, text), (end, _) in itertools.pairwise(cues):
        if text:
            width = len(text) if len(text) <= 40 else len(text) // 2
            while len(textwrap.wrap(text, width)) > 2:
                width += 1
            assert start < end and width <= 45
            vtt += [f"{stamp(start)} --> {stamp(end)}", textwrap.fill(text, width), ""]
    assert not cues[-1][1] and cues[-1][0] < float(duration)
    (DOCS / f"films/{key}.vtt").write_text("\n".join(vtt))
    meta = [
        ";FFMETADATA1",
        "artist=Ian Flores Siaca",
        "album=Voto PR",
        "copyright=Ian Flores Siaca, CC BY 4.0 • revised narration, graphics and captions",
    ]
    for (start, name), (end, _) in zip(
        chapters, chapters[1:] + [[float(duration), ""]]
    ):
        meta.extend(
            [
                "[CHAPTER]",
                "TIMEBASE=1/1000",
                f"START={round(start * 1000)}",
                f"END={round(end * 1000)}",
                f"title={name}",
            ]
        )
    (BUILD / f"{key}.meta").write_text("\n".join(meta) + "\n")
    films[key] = {"duration": float(duration), "chapters": chapters}
    print(key, len(vtt) // 3, "captions,", len(chapters), "chapters")
(DOCS / "films/index.json").write_text(
    json.dumps(films, indent=2, ensure_ascii=False) + "\n"
)
