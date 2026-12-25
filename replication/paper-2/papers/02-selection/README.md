# Who Gets Left Off the Map?

**Geographic selection in Puerto Rico’s elections, 2004–2024** · Working Paper 02 · v1.2.1

[Manuscript](manuscript.pdf) · [Editable Word draft](manuscript.docx) · [Replication archive](replication.zip) · [Six-election records](results/six.csv)

The 182 reconstructed matches span four elections. A stricter comparison identifies 51 **experimental** six-election candidates in 31 municipalities. Their historical links are uncertain. The fixed municipal calculation uses all ordinary returns and requires no early unit links.

## Reproduce the study

In a fresh extraction, use Python 3.12 in a virtual environment and run these commands from the archive root.

```sh
sha256sum -c SHA256SUMS
python -m pip install -r papers/02-selection/environment.txt
python tools/study.py
```

The runner rebuilds the results, figures, HTML and Word working paper. It then runs `python journal/selection.py` from the archive root to regenerate the journal decomposition and check the municipal correction against annual calibration. It also runs `python journal/us_panels.py` and `python journal/us_income.py` for the American comparisons. The archived run log is `journal/02-selection/replication.log`.

## Journal tables and figures

All CSVs below are under `papers/02-selection/results/` unless otherwise indicated. For the main panel use the 182 matches and ordinary votes. The four-election panel starts in 2012. The separate extension uses 51 candidates.

| Display | Output and calculation |
| --- | --- |
| Table 1 | `scale.csv`, code panel PIP rows from 2012 through 2024, and uniform draw quantiles from `random.csv` |
| Tables 2 and 3 | `journal/02-selection/decomposition.csv` at the archive root. For Table 2 filter threshold 0.98. For Table 3 filter PIP. The file preserves all six cutoffs for four outcomes and both orders. |
| Table 4 | `fixed.csv`, 2012 weights of the four-election panel |
| Table 5 | `link-bounds.csv`, changes to 2024 holding selected municipal counts fixed |
| Table 6 | `journal/02-selection/us-states.csv` at the archive root, cutoff 0.98. `journal/us_panels.py` computes it from `journal/02-selection/us-counties.csv`. |
| Table 7 | `calibration.csv`, annual and transferred PIP weights. Compare the 2024 corrected share in `shares.csv` (main PIP, standardized) with the full share and annual error. |
| Figure 1 and Figure 2 | `figures/coverage.png` and `figures/gap.png`, from the municipal vote distribution, panel gaps and fixed weights |
| Tables A1 and A2 | `shares.csv`, historical screens and direct sample. See also `six.csv`. |
| Tables A3, A4 and A5 | `balance.csv`, `slopes.csv` and `interpolation.csv`, respectively |
| Tables A6 and A7 | `journal/02-selection/us-states.csv`, all three cutoffs |
| Table A8 | `journal/02-selection/us-income-gaps.csv`, areas All and Without CA, cutoff 0.98. Rows with a state code give the within-state gaps. |
| Figures A1 and A2 | `figures/trend.png` and `figures/weights.png`, from panel shares and calibration |

The municipal estimate changes weights first and equals matched minus mix_selected. The averaged mix in Table 2 splits the interaction between the two orders. The original working paper follows its own display numbering.

## Additional rendering options For a tagged PDF, install LibreOffice and Liberation fonts and run this command from the same directory.

```sh
python -c "from tools.publishing import pdf, Path; pdf(Path('papers/02-selection'))"
```

To run the individual steps in the repository or archive, enter `papers/02-selection` with those dependencies installed.

```sh
OPENBLAS_NUM_THREADS=1 python scripts/analyze.py
OPENBLAS_NUM_THREADS=1 python scripts/robustness.py
python scripts/figures.py
python scripts/render.py
```

Figures and tables use the computed results. Narrative numbers in manuscript.md require review after input changes. The offline web copy index.html includes navigation to the wider application.

The optional `python scripts/geography.py /path/to/cache` refresh downloads 157 Census files. It uses the frozen endpoint polygons in inputs/endpoints.zip and overwrites inputs/bridge.csv and inputs/sources.csv. The latter records URL and SHA-256 for each source. The offline runs do not require that refresh. Run `sha256sum -c SHA256SUMS` at the top of a fresh extraction to verify the distributed files before changing them.

## Replication appendix

- The early records in ../01-concentration/tables/early-index.csv come from [2004](https://electionspuertorico.org/datos/2004/Unidades.xls) and [2008](https://electionspuertorico.org/datos/2008/Unidades.xls). The companion source audit is in ../01-concentration/audit/units.pdf. The standardized 2012–2024 input is ../../data/research/selection/units.csv. See the included reconstruction and selection methods for upstream screens and demographic allocation.
- [Census 2000](https://www2.census.gov/geo/tiger/TIGER2010/VTD/2000/) and [2010](https://www2.census.gov/geo/tiger/TIGER2010/VTD/2010/) voting districts are from the same TIGER/Line release. The geographic script uses 2010 PL 94-171 counts, the published VTD assignment and internal block points. The 2000 P flag means pseudo voting district. The 2010 A flag denotes an actual voting district in the Census classification.
- Earlier four-election checks include [MGGG precincts](https://github.com/mggg-states/PR-shapefiles/tree/0f5051f03722d99b99739f2d9b5d96a9acbdbe42), the [2020 polygon archive](https://electionspuertorico.org/datos/2020/PR2020TV.zip) and [third-party ArcGIS layers](https://www.arcgis.com/home/item.html?id=1c70329c8c3446ef8dd275b6c33d92b6). The latter are proxies with unverified election dates. The WKB files store the 182 repaired, dissolved endpoint shapes generated by geo_units(2024) in the shared acquisition code. Filenames use native codes. The municipal map uses the simplified polygons from Paper 1.
- The id field is municipal GEOID. Treat key, reference and oldkey as five-digit strings, padding with zeros on the left. The first three digits identify the precinct and the last two the unit. In six.csv, key is the election-specific return identifier. Reference is the linking identifier. In candidates.csv, oldkey is the best spatial counterpart from 2000, never a ballot assignment. The early join uses the later reference number, conditional on municipality. The matched 2000 geometry cannot verify that assumption.
- In bridge.csv and candidates.csv, iou and overlap compare 2000 with 2010. The in00, in10 and shared counts use the 2010 population. The same_iou field tests literal code agreement where available. Direct fields compare 2000 with the latest proxy for the 182 eligible candidates. Areas use longitude and latitude. Unit counts include every ordinary record regardless of demographic coverage.
- In shares.csv, main is the original four-election panel, code extends its keys mechanically, numeric labels vary the added 2000–2010 threshold and direct adds a 98% endpoint check to the intermediate 98% panel. Results/six.csv contains only the direct set. The separate intermediate.csv contains 63 candidates. In fixed.csv and bounds.csv, four denotes the original 2012 municipal composition or four-election panel, bridge denotes the intermediate set and direct denotes the final 51. In bounds.csv, composition uses contemporary weights.
- The registration ratios compare consecutive counts up to 2012. Continuity and direct_stable apply the registration rule to the intermediate and direct panels respectively. Deletions remove one represented municipality from both totals. Towns reports centered mix contributions. Balance uses available observations. Calibration uses complete cases, and transfer holds the 2012 weight multipliers fixed. Draws reports equal-probability sampling benchmarks. Slopes reports paired municipal bootstrap percentiles. The seed is 72024.

## American precincts

`journal/02-selection/us-counties.csv` gives 2016 and 2020 presidential votes by county for all precincts and for precincts matched at 90%, 95% and 98% overlap. `journal/us_extract.py` builds it one state at a time from about 1 GB of [2016](https://doi.org/10.7910/DVN/NH5S2I) (version 98) and [2020](https://doi.org/10.7910/DVN/K7760H) (version 49) files by the Voting and Election Science Team, licensed CC BY 4.0, and 1.3 GB of [2020 Census PL 94-171 files](https://www2.census.gov/programs-surveys/decennial/2020/data/01-Redistricting_File--PL_94-171/). The offline run starts from the county file. Columns `county_weights` and `fixed_weights` in `us-states.csv` apply the panel’s annual or 2016 county weights to full county returns.

`journal/02-selection/us-income.csv` gives votes and adults by county and income group. `journal/us_turnout_extract.py` builds it from the same files, the [2010 Census PL 94-171 files](https://www2.census.gov/census_2010/01-Redistricting_File--PL_94-171/) and the [2016–2020 ACS income table](https://www2.census.gov/programs-surveys/acs/summary_file/2020/prototype/5YRData/acsdt5y2020-b19013.dat). Decile limits are national and quintile limits are set within each state.

## Sensitivity checks

Run `make replicate2` in the repository to reproduce the analysis independently from the paper archive. The 182-key screen is recomputed from archived evidence and a table of every reciprocal population link at or above 80%. To update the latter from source polygons, run `make build` and `python papers/02-selection/scripts/edges.py /path/to/acquisition/cache` at repository root. The sweep varies all numeric gates in the four-election screen, holding census block assignments and jurisdiction checks fixed. The projected comparison recomputes the three statewide area fractions. The historical bridge is a separate test.

See `results/scale.csv` for the order-averaged decomposition, `random.csv` for each election’s sample quantiles and ranking flips, and `channels.csv` for the municipal all-channel comparison.

## Second review

[Table 7a data](results/interpolation.csv) come from the last section of `scripts/robustness.py`. We withhold observed unit returns, sum by precinct on the same sample, redistribute using residents aged 25 and older and check conservation for each precinct. Distances are total variation in percentages. The local mean absolute share error and simple education slopes use observed valid votes as weights. The benchmark measures what is lost when collapsing observed units. It cannot verify the boundaries on election day.

## Uncertainty about early geographic links

[Table 8a](results/link-bounds.csv) reruns each early comparison allowing any distinct ordinary units in the same municipalities. Each town keeps the number of selected units in the experimental 51-unit panel. The 2024 endpoint stays fixed. The algorithm repeatedly sorts candidate units by votes for the target minus the current share times all valid votes. At convergence the sum of the selected residuals is zero and no alternative can improve the fraction. This gives sharp bounds under the count restriction, with a changing vote denominator. The exercise cannot establish which historical polygons were actually in force.

The archive includes the Paper 1 municipal panel, early index, map and audit used here. The repository archive test checks all these copies against their originals.
