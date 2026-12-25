"""Create a study archive in the repository, or reproduce one after extraction."""

import os
import subprocess
import sys
from hashlib import sha256
from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile

ROOT = Path(__file__).resolve().parents[1]
JOBS = {
    1: (
        "context_panel",
        "context_bayes",
        "paper_six",
        "paper_economy",
        "paper_tests",
        "paper_competition",
        "paper_review",
        "paper_figures",
        "paper",
        "paper_word",
    ),
    2: ("analyze", "robustness", "figures", "render"),
    3: ("analysis", "figures", "render"),
}


def dependencies(number):
    yield "tools/stage.py"
    if number == 1:
        yield from (
            "journal/alliance.py",
            "journal/01-concentration/alliance.csv",
            "app/dm.woff2",
            "app/OFL.txt",
            "app/research/context/methods.txt",
            "scripts/context/context_panel.py",
            "scripts/context/context_bayes.py",
            "data/unit_results.csv",
            "data/research/neighbors.csv",
            "data/research/validation/returns.csv",
            "data/research/validation/blocks.csv",
        )
        yield from Path("data").glob("precincts-*.csv")
        yield from Path("data/research/context").glob("*")
    elif number == 2:
        yield from (
            "journal/selection.py",
            "journal/02-selection/decomposition.csv",
            "journal/us_extract.py",
            "journal/us_panels.py",
            "journal/02-selection/us-counties.csv",
            "journal/02-selection/us-states.csv",
            "journal/us_turnout_extract.py",
            "journal/us_income.py",
            "journal/02-selection/us-income.csv",
            "journal/02-selection/us-income-gaps.csv",
            "journal/02-selection/replication.log",
            "data/research/selection/units.csv",
            "papers/01-concentration/tables/early-index.csv",
            "papers/01-concentration/inputs/map.json",
            "papers/01-concentration/audit/units.pdf",
            "app/research/METHODS.md",
            "app/research/selection/methods.md",
            "data/research/evidence.csv",
            "scripts/acquisition/acquire.py",
            "scripts/acquisition/history.py",
            "data/unit_results.csv",
            "papers/01-concentration/tables/six-returns.csv",
        )
    else:
        yield from (
            "journal/check_table2.py",
            "journal/average_gap.py",
            "journal/03-inference/average.csv",
            "journal/survey_extract.py",
            "journal/local_gaps.py",
            "journal/03-inference/survey-ces.csv",
            "journal/03-inference/survey-utah.csv",
            "journal/03-inference/local-gaps.csv",
            "journal/03-inference/local-gaps-wvs.csv",
        )
        for name, files in {
            "unit-ei": ["inputs", "estimates"],
            "ei": ["inputs", "estimates"],
            "simulation": ["trials", "numerical"],
            "surveys": ["published", "sources", "profile"],
            "survey-update": ["results"],
            "mrp": ["results", "scores"],
        }.items():
            yield from (Path("downloads/research") / name).glob("*.zip")
            yield from (Path("app/research") / name).glob("*.md")
            for stem in files:
                yield f"data/research/{name}/{stem}.csv"
        for name in ("ei.py", "unit_ei.py", "survey_update.py", "ei_kernel.cpp"):
            yield "scripts/inference/" + name


def pack(number):
    os.chdir(ROOT)
    paper = next(Path("papers").glob(f"0{number}-*"))
    files = {Path(p) for p in dependencies(number)}
    files.update(Path("tools") / f for f in ("study.py", "publishing.py"))
    files.update(
        p
        for p in paper.rglob("*")
        if p.is_file()
        and "__pycache__" not in p.parts
        and not p.name.startswith(".")
        and p.name != "replication.zip"
    )
    with ZipFile(paper / "replication.zip", "w", ZIP_DEFLATED) as archive:
        manifest = []
        for path in sorted(files):
            body = path.read_bytes()
            archive.writestr(path.as_posix(), body)
            manifest.append(f"{sha256(body).hexdigest()}  {path.as_posix()}\n")
        archive.writestr("SHA256SUMS", "".join(manifest))
    print("Packed", paper, len(files), "files")


def reproduce():
    os.chdir(ROOT)
    studies = list(Path("papers").glob("0*/environment.txt"))
    if len(studies) != 1 or not Path("SHA256SUMS").is_file():
        sys.exit(
            "Run this command in one extracted study archive. Use make replicate in the repository."
        )
    paper = studies[0].parent
    number = int(paper.name[:2])
    if number in (1, 3):
        # Keep the original web paths used by the historical acquisition scripts.
        from shutil import copyfile

        from stage import layout

        for source, dest in layout():
            if source.is_file():
                target = Path("build") / dest
                target.parent.mkdir(parents=True, exist_ok=True)
                copyfile(source, target)
    if number == 1:
        cwd, folder = Path("build"), Path(".")
    else:
        cwd, folder = paper, Path("scripts")
    for job in JOBS[number]:
        print("Running", folder / f"{job}.py", flush=True)
        subprocess.run(
            [sys.executable, folder / f"{job}.py"],
            cwd=cwd,
            check=True,
            env=dict(os.environ, OPENBLAS_NUM_THREADS="1"),
        )
    extras = {1: ["alliance.py"], 2: ["selection.py", "us_panels.py", "us_income.py"], 3: ["check_table2.py", "average_gap.py", "local_gaps.py"]}
    for extra in extras[number]:
        print("Running", Path("journal") / extra, flush=True)
        subprocess.run([sys.executable, Path("journal") / extra], check=True)
    print("Reproduced paper", number, "in", cwd)


if __name__ == "__main__":
    if sys.argv[1:2] == ["--pack"]:
        for number in sys.argv[2:] or JOBS:
            pack(int(number))
    else:
        reproduce()
