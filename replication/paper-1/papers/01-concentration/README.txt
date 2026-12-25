Voto PR | Working Paper 01 | v1.2.1
Electoral concentration and displacement in Puerto Rico from 2004 to 2024

Superseded for submission. The journal article compares 2020 and 2024 with the PIP and MVC votes counted together in both years, and its interpretation replaces the one here. The rise in the ratio of third to second place reported below depends on counting MVC separately in 2020. When the two lines are grouped the ratio falls.

Research draft. Read papers/01-concentration/manuscript.pdf offline. Links to the wider app need the companion distribution.

In a fresh extraction, use Python 3.12 in a virtual environment. Run these commands from the archive root.

sha256sum -c SHA256SUMS
python -m pip install -r papers/01-concentration/environment.txt
python tools/study.py

The runner stages the supplied inputs under build/public. It runs context_panel, context_bayes, paper_six, paper_economy, paper_tests, paper_competition, paper_review, paper_figures, paper and paper_word in that order. Find the regenerated HTML in build/public/research/paper.html and the Word draft in build/public/research/paper1/. Edit papers/01-concentration/paper-template.txt before running the command. For an optional tagged PDF, install LibreOffice and Liberation fonts and run this command from the archive root.

python -c "from tools.publishing import pdf, Path; pdf(Path('build/public/research/paper1'))"

Revision 1.2 adds a municipal reconciliation for 2012. From build/, python paper_municipal_2012.py optionally fetches the original Elecciones en Puerto Rico municipal publication. The response used here has SHA-256 e65825b3536e790a3fa9881d4c6b22bcb42f2ab5304014ba60010aaf5ed38193. The 624 fields agree with the precinct sums. Both tabulations use the same archive. The separate CEE validation for 2012 remains islandwide.

The remaining notes refer to the staged paths inside build/.

The audit starts with audit.csv and Census county polygons simplified to 0.001 degrees for plotting. To rebuild both from remote sources, run python paper_audit.py first. That optional script uses a ../work cache. Precinct-to-municipality IDs come from the accompanying precinct files. For the audit the precinct files supply a geographic lookup. For the competition analysis they supply all ballot option counts. Historical vote counts come from Elecciones en Puerto Rico, datos/{year}/Precintos.xls for 2012 and 2016, datos/2020/escrutinio/Colegios.zip and datos/2024/escrutinio/estatal.csv. The 2024 municipal benchmark uses CEE data. Audit code excludes blank and invalid categories. Residual means GOB_OTR. The named alternative also removes GOB_OTR. No manual transfers or denominator imputations.

paper-municipalities.csv gives shares in percent and changes in percentage points. Components gives 2024 less 2020. Decomposition uses symmetric endpoint weights. Clustering uses a binary symmetric graph with each shared boundary stored once in neighbors.csv. The fixed permutation seed is 507. Sensitivity uses municipality-clustered intervals, geographic block deletion and a separate 2020–24 fit. The eight block IDs are in validation/blocks.csv. The main posterior summaries and assumptions are in context/. Estimates are ecological and exploratory.

SHA256SUMS fingerprints the files as distributed. Generated plots and PDFs can vary in internal timestamps, fonts and metadata. The full app archive includes source acquisition programs and additional model documentation.

Version 0.3 adds competition.csv (municipalities plus id 0 for Puerto Rico), divergence.csv (2024 minus 2020), summary.csv, rank.csv and spatial.csv. Old is H and leaders is L, both in percent. Enc is the effective number computed using listed options. Grouped combines MVC and PIP in 2020 and 2024. Named_top excludes residuals. Opposite denotes falling H and rising L. Weight is each municipality's fraction of the 2024 vote. Boolean fields are true or false. The precision of narrative reporting is lower than that of the CSVs. Four figures are provided in PDF, PNG and SVG. The inclusive denominator is used throughout unless specified. In steps requiring additional Python packages, the file environment.txt is in public/research/paper1.

Version 0.4 review materials
The adversarial review is in review.pdf. Run paper_review.py after paper_tests.py, paper_competition.py and paper.py's municipal CSV input (paper-municipalities.csv, included). The review uses the included public/unit_results.csv, whose extraction is described by acquire.py in the full application. The script paper_baseline.py optionally refreshes baseline-precincts.csv from the 2004 and 2008 Elecciones en Puerto Rico website. All analysis runs offline from the packaged input files. No external network access is required to retain the included baseline.

challenges.csv reports the two-change threshold in percentage points and vote share as percent of the matching 2024 denominator. classifications.csv joins mode and threshold in the column name. Territory ranks use islandwide leaders for each election. Subsets gives counts and concentrations within unit type. Extended and baseline-named hold municipal percentages. Graph-tests uses 0 for mainland adjacency and positive values for the symmetric union of k nearest neighbor edges. Conditional uses the number of joint divergent edges among municipalities where H fell. Specifications uses municipality-clustered confidence intervals. Equal_earlier fits 2012 to 2020, fixed_denominators divides changes in BLS counts by starting population, and no_ratios omits workplace ratios except a focal jobs indicator. Simple retains all baseline controls. The paper's primary results use all municipal votes.

Version 0.5 extends the returns and common economic analysis to 2004–2024. The older audit.csv and context models cover 2012–2024 only. paper_six.py combines the archived early precinct and unit extracts with the later panel. See six-returns.csv, six-audit.csv, early-index.csv and official.csv. Read units.pdf for administrative labels, CEE discrepancies and the scope of full-text review. The earlier review.pdf is historical. paper_economy.py estimates five municipal transitions with the inputs in early-economy.csv and the later context data. See economic-sources.json. Optional remote refresh scripts paper_units.py and paper_econ_fetch.py require network access. Neither is needed to replicate results.

Revision 1.0 records the 46 displacements, adds coverage.csv and comparisons.csv and separates the municipal covariates into a supplement. CEE transcriptions in cee-retrospective.csv and cee-municipal.csv include source links and pages. The blank Lares entry is intentional. The 2020 pages omit that municipality. Ledger.csv is the shared cross-paper denominator table. Run make series in the repository to check it.

Revision 1.1 compares the 77 rows in cee-candidates-2020.csv (source URL in cee-municipal.csv) with the PNP, PPD and PIP precinct sums. Reconciliation-2020.csv also reports all named votes and flags Lares, computed by subtracting the printed rows from the CEE totals in cee-retrospective.csv. The source transcription retains its blank. The simulation uses a symmetric covariance square root so sign conventions for eigenvectors no longer affect the stream of predictive errors.
