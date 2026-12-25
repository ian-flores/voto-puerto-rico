"""One manuscript renderer for Voto PR. Templates supply content and data tables."""

from html import escape
import re
import subprocess
import tempfile
from bs4 import BeautifulSoup
from pathlib import Path
from docx import Document
from docx.shared import Pt, Inches, RGBColor
from docx.oxml import OxmlElement as E
from docx.oxml.ns import qn


def word(page, dest, number):
    base = page.parent
    s = BeautifulSoup(page.read_text(), "html.parser")
    doc = Document()
    for k, size, font, col in [
        ("Normal", 11.5, "Liberation Serif", "16222B"),
        ("Title", 23, "Liberation Serif", "000000"),
        ("Heading 1", 16, "Liberation Serif", "115851"),
        ("Heading 2", 13, "Liberation Serif", "115851"),
        ("Caption", 10, "Liberation Sans", "193F45"),
    ]:
        st = doc.styles[k]
        st.font.size = Pt(size)
        st.font.name = font
        st.font.color.rgb = RGBColor.from_string(col)
        st.paragraph_format.space_after = Pt(7)
        st.paragraph_format.line_spacing = 1.22
        for b in st.element.xpath(".//w:pBdr"):
            b.getparent().remove(b)
    section = doc.sections[0]
    section.left_margin = section.right_margin = Inches(0.95)
    section.top_margin = section.bottom_margin = Inches(0.85)
    f = section.footer.paragraphs[0]
    f.add_run(
        f"VOTO PR     /     WORKING PAPER {number:02}     •     v1.2.1                                  "
    ).font.size = Pt(9)
    field = E("w:fldSimple")
    field.set(qn("w:instr"), "PAGE")
    f._p.append(field)

    def caption(t):
        p = doc.add_paragraph(t, "Caption")
        p.paragraph_format.keep_with_next = True

    for a in s.select(".links,aside,#series ~ p,#series,.screen"):
        a.decompose()
    for a in s.select(
        "main > h1, main > p, main > h2, main > h3, main > figure, footer > h2, footer > p"
    ):
        t = a.get_text(strip=False).strip()
        if a.name == "h1":
            title = doc.add_paragraph(style="Title").add_run(t)
            title.font.size = Pt(23)
            title.font.name = "Liberation Serif"
            title.font.color.rgb = RGBColor.from_string("000000")
        elif a.name in ["h2", "h3"]:
            p = doc.add_heading(t, 1 if a.name == "h2" else 2)
            if t in ("9. Conclusion", "10. Conclusion", "References"):
                p.paragraph_format.page_break_before = True
        elif a.name == "p":
            if not t or t.startswith("Municipal returns"):
                continue
            p = doc.add_paragraph(t)
            p.paragraph_format.widow_control = True
            if a.parent.name == "footer":
                for link in a.select('a[href^="https"]'):
                    p.add_run(" " + link["href"]).font.size = Pt(9)
            if (
                a.parent.name == "footer"
                or "doi.org" in t
                or "www.mvc" in t
                or "cdn.atlasintel" in t
            ):
                p.paragraph_format.keep_together = True
        elif a.name == "figure":
            caption(a.figcaption.text)
            if a.table:
                rows = a.select("tr")
                tab = doc.add_table(rows=0, cols=len(rows[0].select("th")))
                tab.autofit = False
                sizes = None
                if number == 3 and a.figcaption.text.startswith("Table 7."):
                    sizes = [0.76, 1.16, 0.98, 0.81, 1.90, 0.99]
                for i, row in enumerate(rows):
                    cells = tab.add_row().cells
                    if i == 0:
                        tab.rows[i]._tr.get_or_add_trPr().append(E("w:tblHeader"))
                    for j, c in enumerate(row.select("th,td")):
                        if sizes:
                            cells[j].width = tab.columns[j].width = Inches(sizes[j])
                        p = cells[j].paragraphs[0]
                        p.paragraph_format.keep_with_next = i < len(rows) - 1
                        p.paragraph_format.space_before = Pt(3)
                        p.paragraph_format.space_after = Pt(3)
                        run = p.add_run(c.text)
                        run.bold = not i
                        run.font.name = "Liberation Sans"
                        run.font.size = Pt(9)
                        bg = E("w:shd")
                        bg.set(
                            qn("w:fill"),
                            "CDE7E2" if not i else ("F0F6F6" if i % 2 else "FFFFFF"),
                        )
                        cells[j]._tc.get_or_add_tcPr().append(bg)
            else:
                file = (
                    (base / a.img["src"]).with_suffix(".png")
                    if a.img
                    else base / "paper1/declines.png"
                )
                pic = doc.add_picture(str(file), width=Inches(6.55))
                pic._inline.docPr.set(
                    "descr", a.img["alt"] if a.img else a.figcaption.text
                )
            for note in a.select("p,.note"):
                if not note.text.strip():
                    continue
                doc.paragraphs[-1].paragraph_format.keep_with_next = True
                doc.add_paragraph(
                    note.text.replace("Vector PDF", "").strip(), "Caption"
                )
    doc.core_properties.title = s.h1.text
    doc.save(dest / "manuscript.docx")


def table(elements, tag, title, headers, rows, note):
    def cells(row, el):
        return "<tr>" + "".join(f"<{el}>{str(x)}</{el}>" for x in row) + "</tr>"

    elements[tag] = (
        f"<figure><figcaption>{title}</figcaption><div><table>"
        + cells(headers.split("|"), "th").replace("<th>", "<th scope=col>")
        + "".join(cells(r, "td") for r in rows)
        + f"</table></div><p>{note}</p></figure>"
    )


def fig(elements, tag, title, note):
    elements[tag] = (
        f'<figure><figcaption>{title}</figcaption><img src="figures/{tag}.png" alt="{escape(title + chr(32) + note)}"/><p>{note}</p></figure>'
    )


def save_html(html, target):
    page = BeautifulSoup(html, "html.parser")
    for i, f in enumerate(page.select("figure"), 1):
        if not f.figcaption:
            continue
        label = f"caption-{i}"
        f.figcaption["id"] = label
        if f.table:
            f.table["aria-labelledby"] = label
            # Allow keyboard scrolling on narrow viewports.
            parent = f.table.parent
            if parent.name == "figure":
                parent["tabindex"] = "0"
            if parent.name == "div":
                parent["role"] = "region"
                parent["aria-labelledby"] = label
                parent["tabindex"] = "0"
        for header in f.select("th"):
            header["scope"] = "row" if header.parent.td else "col"
    for heading in page.select("h1,h2,h3"):
        if "id" not in heading.attrs:
            heading["id"] = re.sub(r"[^a-z0-9]+", "-", heading.text.lower()).strip("-")
    target.write_text(str(page))


def render(number, title, nav, elements):
    page = (
        '<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>'
        + escape(title)
        + "</title>"
    )
    page += (
        "<style>body{margin:0;color:#19344a;background:#fcfcfa;font:19px/1.61 Georgia,serif}main{max-width:760px;margin:auto;padding:4vh 5vw}h1{font:normal clamp(34px,5vw,52px)/1.12 Georgia}h2,h3,nav,figcaption{font-family:system-ui;line-height:1.3}h2{margin-top:2em;font-size:1.45em}h3,figcaption,a{color:#07645f}h3{font-size:1.09em}nav{display:flex;flex-wrap:wrap;gap:16px;font-size:15px}figure{margin:2em 0;background:white;padding:15px;border-top:2px solid #08756d;break-inside:avoid}figure div{overflow:auto}figure p{font:14px/1.45 system-ui}figcaption{font-weight:600;font-size:17px}table{border-collapse:collapse;width:100%;font:15px system-ui;margin-top:15px;text-align:right}th,td{padding:7px}th:first-child,td:first-child{text-align:left}th{background:#d1ebe7}tr:nth-child(odd){background:#eef6f5}img{max-width:100%}p{overflow-wrap:anywhere}main>p:first-of-type{font:600 13px system-ui;letter-spacing:.08em;color:#07645f}@media print{nav{display:none}body{font-size:11pt}main{padding:0}h1{font-size:24pt}}</style><main><nav>"
        + nav
        + "</nav>"
    )
    for line in Path("manuscript.md").read_text().strip().split("\n\n"):
        line = line.strip()
        if line.startswith("@"):
            page += elements.pop(line[1:])
            continue
        tag = "p"
        if line.startswith("#"):
            k, t = line.split(" ", 1)
            tag = "h" + str(len(k))
            line = t
        line = re.sub(
            r"((?:doi\.org|www\.mvc\.pr|cdn\.atlasintel\.org|electionspuertorico\.org|elecciones2024\.ceepur\.org)/[^\s,]+(?<!\.))",
            r'<a href="https://\1">\1</a>',
            escape(line),
        )
        page += f"<{tag}>{line}</{tag}>\n"
    assert not elements
    save_html(page + "</main></html>", Path("index.html"))
    word(Path("index.html"), Path("."), number)


def pdf(folder):
    """Tagged PDF from the same Word master for all three manuscripts."""
    with tempfile.TemporaryDirectory() as tmp:
        subprocess.run(
            [
                "soffice",
                "-env:UserInstallation=" + Path(tmp).as_uri(),
                "--headless",
                "--convert-to",
                'pdf:writer_pdf_Export:{"UseTaggedPDF":{"type":"boolean","value":"true"}}',
                "--outdir",
                str(folder),
                str(folder / "manuscript.docx"),
            ],
            check=True,
        )
