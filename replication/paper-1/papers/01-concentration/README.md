# Electoral concentration and displacement in Puerto Rico from 2004 to 2024

[Read the paper](manuscript.pdf) · [Edit the manuscript](manuscript.docx) · [Reporting-unit audit](audit/units.pdf) · [Replication archive](replication.zip)

Superseded for submission. The journal article compares 2020 and 2024 with the PIP and MVC votes counted together in both years, and its interpretation replaces the one here. The rise in the ratio of third to second place reported below depends on counting MVC separately in 2020. When the two lines are grouped the ratio falls.

The six-election panel covers 78 municipalities. The ten-indicator Bayesian analysis starts in 2012. The early CEE discrepancies and limits of the special-unit classifications are documented in the audit.

- [Tables](tables/) include the [municipal panel](tables/six-returns.csv), [precinct audit](tables/six-audit.csv) and [economic models](tables/economic-models.csv).
- [Figures](figures/) include PNG, SVG and PDF versions.
- [Scripts](scripts/) generate the analysis and render the [HTML template](paper-template.txt). The [shared context models](../../scripts/context/) supply the later-period estimates.

Run `make replicate` at the repository root to check the current source against the snapshot. To reproduce the archived draft independently, extract the replication ZIP and follow the [instructions](README.txt) from the extracted directory. The ZIP preserves repository paths. The runner stages the web files under `build/public`.

For the journal article, [alliance.py](../../journal/alliance.py) rebuilds Table 3 and the [grouped comparison](../../journal/01-concentration/alliance.csv) of PIP and MVC votes for all ballots and ordinary units. The runner includes it.

The [2020 CEE cross-check](tables/reconciliation-2020.csv) covers three individual candidates and all named votes. Lares is the only row derived by subtraction.

The [2012 comparison](tables/reconciliation-2012.csv) covers six candidates, Otros and valid votes in each municipality. The [municipal rows](tables/published-2012.csv) and precinct files come from the same publisher. The independent CEE check for 2012 covers the islandwide named total.
