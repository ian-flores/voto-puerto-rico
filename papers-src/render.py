"""Render the ten public charts from the archived studies and restyle the tagged PDFs."""

import re
import subprocess
import sys
from decimal import Decimal
from pathlib import Path
from tempfile import TemporaryDirectory

import pikepdf

ROOT = Path(__file__).resolve().parents[1]
PAPERS = ROOT / "docs" / "papers"
STUDIES = ("01-concentration", "02-selection", "03-inference")

# Match plots by document and page to catch layout changes during a rebuild.
FIGURES = {
    1: {
        "article": {5: "timeline", 7: "map", 10: "divergence"},
        "appendix": {3: "coverage"},
    },
    2: {"article": {5: "coverage", 9: "gap"}, "appendix": {4: "trend", 6: "weights"}},
    3: {"article": {7: "bounds"}, "appendix": {1: "scatter", 10: "refit"}},
}

INK, GRAPHITE, OCHRE = "#242321", "#393733", "#925d1c"
ACCENT, RULE, HEADER = "#84571f", "#cec7bb", "#eee8dc"

# Use the published plotting routines, including their bins, labels and markers.
# Substitute only the color literals and the format of the temporary output.
PAINT = {
    1: {
        "#1c333c": INK,
        "#b14f1e": OCHRE,
        "#005e58": GRAPHITE,
        "#7f3219": "#794816",
        "#c86737": "#ba843e",
        "#f3c293": "#e3c998",
        "#e6e9e8": "#eeeae1",
        "#81c8c1": "#908b82",
        "#006260": GRAPHITE,
        "#708182": "#928b80",
        "#9ca6ac": "#aca596",
        "#526878": "#58554f",
        "#993e1b": ACCENT,
        "#ad481b": OCHRE,
        "#883a1b": OCHRE,
        "#415660": "#58554f",
        "#e0eeee": HEADER,
        "#096c63": GRAPHITE,
    },
    2: {
        "#19344a": INK,
        "#08756d": OCHRE,
        "#b44621": "#938c80",
        "#dbe3e6": "#e7e1d7",
        "#c86a39": OCHRE,
        "#eac69b": "#dbb982",
        "#7cc2b5": "#918c82",
    },
    3: {
        "#19344a": INK,
        "#08756d": GRAPHITE,
        "#b44621": OCHRE,
        "#dbe3e6": "#e7e1d7",
        "#bbded9": "#e4d6be",
    },
}


def figures(number, scratch):
    study = ROOT / "replication" / f"paper-{number}"
    source = study / "papers" / STUDIES[number - 1]
    folder = scratch / "papers" / source.name
    folder.mkdir(parents=True)
    if number == 1:
        out = folder / "public/research/paper1"
        out.mkdir(parents=True)
        for path in [*source.glob("tables/*.csv"), source / "inputs/map.json"]:
            (out / path.name).symlink_to(path)
        code = (source / "scripts/paper_figures.py").read_text()
        code = code.replace("['svg','pdf','png']", "['svg']")
    else:
        out = folder / "figures"
        (folder / "results").symlink_to(source / "results")
        (scratch / "data").symlink_to(study / "data")
        if number == 2:
            (folder.parent / "01-concentration").symlink_to(
                source.parent / "01-concentration"
            )
        code = (source / "scripts/figures.py").read_text().replace("'.png'", "'.svg'")
        # On the weights map, use ochre below parity and graphite above it.
        if number == 2:
            code = code.replace("(teal,'2 or more')", f"('{GRAPHITE}','2 or more')")
    code = re.sub(r"#[0-9a-f]{6}", lambda m: PAINT[number].get(m[0], m[0]), code)
    plot = folder / "plot.py"
    plot.write_text(code)
    subprocess.run([sys.executable, plot], cwd=folder, check=True)
    charts = {}
    for pages in FIGURES[number].values():
        for key in pages.values():
            target = out / (key + ".pdf")
            subprocess.run(
                ["rsvg-convert", "-f", "pdf", "-o", target, out / (key + ".svg")],
                check=True,
            )
            charts[key] = target
    return charts


def rgb(hex_color):
    return " ".join(f"{v / 255:.8f}" for v in bytes.fromhex(hex_color[1:])).encode()


# The first paper uses the body ink for section titles. Use the heading tag
# to give titles the same emphasis across the series.
PAGE_PAINT = {
    "#141414": INK,
    "#113f46": ACCENT,
    "#53666c": GRAPHITE,
    "#e7eff0": HEADER,
    "#cfd8dc": RULE,
}
COLOR = re.compile(rb"(?<![\d.])([0-9.]+ [0-9.]+ [0-9.]+) (rg|RG)\b")


def style_page(content):
    def recolor(match):
        source = "#" + bytes(round(float(x) * 255) for x in match[1].split()).hex()
        color = PAGE_PAINT.get(source, source)
        return rgb(color) + b" " + match[2]

    content = COLOR.sub(recolor, content)
    return re.sub(
        rb"(/H[1-6]<</MCID \d+>>BDC\s+q )" + re.escape(rgb(INK)) + rb" rg",
        rb"\g<1>" + rgb(ACCENT) + b" rg",
        content,
    )


def embed(pdf, chart):
    # The page's existing transformation maps a unit square to the image box.
    with pikepdf.open(chart) as vector:
        form = pdf.copy_foreign(vector.pages[0].as_form_xobject())
    x, y, width, height = map(Decimal, form.BBox)
    if x or y:
        raise ValueError(f"Unexpected origin in {chart.name}")
    form.Matrix = pikepdf.Array(
        [round(1 / width, 12), 0, 0, round(1 / height, 12), 0, 0]
    )
    return form


def publish(source, target, names, charts):
    with pikepdf.open(source) as pdf:
        placed = []
        for index, page in enumerate(pdf.pages, 1):
            content = page.Contents.read_bytes()
            images = re.findall(rb"(/Im\d+) Do\b", content)
            if len(images) != int(index in names):
                raise ValueError(f"Unexpected figures on {source.name} page {index}")
            if images:
                key = names[index]
                page.Resources.XObject[images[0].decode()] = embed(pdf, charts[key])
                placed.append(key)
            page.Contents.write(style_page(content))
        if placed != list(names.values()):
            raise ValueError(f"Unexpected figure count for {source.name}")
        pdf.save(target, deterministic_id=True)
        print(target.name, *placed, flush=True)


def main():
    if len(sys.argv) != 2:
        raise SystemExit("Usage: python papers-src/render.py OUTPUT_DIRECTORY")
    output = Path(sys.argv[1]).resolve()
    if output == PAPERS:
        raise SystemExit("Use a separate directory to review the new PDFs.")
    output.mkdir(parents=True, exist_ok=True)
    for number, parts in FIGURES.items():
        with TemporaryDirectory() as temp:
            charts = figures(number, Path(temp))
            for part, keys in parts.items():
                name = f"paper-{number}-{part}.pdf"
                publish(PAPERS / name, output / name, keys, charts)


if __name__ == "__main__":
    main()
