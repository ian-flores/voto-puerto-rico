# Preprint colors and figures

The six PDFs in `docs/papers` contain the current text, layout, bookmarks and figure descriptions. The ten vector charts use the data and plotting routines in `replication`. The renderer runs copies of those routines in a temporary directory and leaves the archived studies intact.

Use Python 3.13 and `rsvg-convert` from librsvg. From the repository root, run

```sh
python3.13 -m venv .venv
.venv/bin/python -m pip install -r papers-src/requirements.txt
.venv/bin/python papers-src/render.py ../paper-review
```

Review the six output files before replacing the matching PDFs in `docs/papers`. Run `npm test` after replacing them to check the site and reader.

The print palette uses charcoal for text, sand for tables and ochre for emphasis. The maps show changes and weight ratios, so they retain their own categories and legends. The article and appendix page numbers in `FIGURES` identify where to place each chart. Update them if a manuscript is repaginated.
