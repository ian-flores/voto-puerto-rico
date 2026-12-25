# From Places to Voters?

**Education and the Limits of Electoral Inference in Puerto Rico** · Working Paper 03 · v1.2.1

[Read the paper](manuscript.pdf) · [Word draft](manuscript.docx) · [Replication package](replication.zip) · [Joint tests](results/joint.csv)

The study covers 2012–2024, with the voter inference and poll comparisons focused on 2024. The Census-based group shares are assumptions. No voter-level ballots are identified. Positive survey differences refer to intended support and broader education categories.

## Reproduce the study

In a fresh extraction, use Python 3.12 in a virtual environment and run these commands from the archive root.

```sh
sha256sum -c SHA256SUMS
python -m pip install -r papers/03-inference/environment.txt
python tools/study.py
```

The runner rebuilds the results, figures, HTML and Word working paper. It then runs `python journal/check_table2.py` from the archive root. This calculates the separate minima for journal Table A12 by bisection, independently fits the six joint minima in journal Table 2 using graduate ballot fractions and verifies the two-unit illustration. Its inputs are `data/research/unit-ei/inputs.csv` and the regenerated `papers/03-inference/results/joint.csv`. All output is printed in percentage points. The runner then calls `journal/average_gap.py`, which writes the average local differences quoted in the journal article to `journal/03-inference/average.csv`. Last, `journal/local_gaps.py` estimates differences between graduates and other voters in the same place from two public-domain American surveys and writes `journal/03-inference/local-gaps.csv`, the source of journal Table A13. `journal/survey_extract.py` rebuilds the two extracts from the Harvard Dataverse files. Its `--wvs` option rebuilds the Puerto Rico row in `local-gaps-wvs.csv` from a copy of the World Values Survey file, whose terms prohibit redistribution.

Journal Table 1 uses `results/places.csv` and `results/bounds.csv`. Journal Table 3 uses the original posterior estimates in `results/fits.csv` and the municipal extensions in `results/municipal.csv` at scale 1 and seed 4242. The longer working paper has separate display numbers. For a tagged PDF, install LibreOffice and Liberation fonts and run this command from the same directory.

```sh
python -c "from tools.publishing import pdf, Path; pdf(Path('papers/03-inference'))"
```

To run the individual steps in the repository or archive, enter `papers/03-inference` with those dependencies installed.

```sh
OPENBLAS_NUM_THREADS=1 python scripts/analysis.py
python scripts/figures.py
python scripts/render.py
```

Figures use Matplotlib. Printed numbers in manuscript.md should be reviewed if inputs change. The standalone HTML links to the full companion app for interactive tools.

The default analysis computes the identification and optimization results from the supplied margins. It recomputes simulation comparisons using saved trial outputs and reads archived Bayesian estimates. It does not rerun the original fitting pipeline. For that work, extract the included upstream packages individually under downloads/research and follow the methods in each. The compiled electoral-unit likelihood requires g++. The simulation package contains the generator and fitting code. The separate counts archive stores synthetic ballots. The surveys package and sources.csv document poll provenance. The MRP package is an ancillary geographic analysis with its own population.

## Output guide

- bounds.csv and places.csv report conditional limits, sorting, the one-choice tipping point and descriptive slopes. Levels are all (all-channel municipal returns), town (eligible votes reaggregated to municipalities) and unit (eligible ordinary units). Rate is relative graduate representation. Leverage is the sum of the local weights in Section 4.
- restrictions.csv limits absolute within-unit contrasts for one choice at a time. Joint.csv minimizes the common ceiling for simultaneous targets. Rows labeled cluster and flat use the posterior means with and without a local slope. Other rows test zero pooled gaps and three crosswalks to the November poll. Percentages and contrasts are on a 0–100 scale or in points.
- checks.csv audits feasible allocations for the main targets. Every optimizer run checks probability limits, row totals, returned margins and target attainment. A separate subset inequality excludes each ceiling reduced by 0.001 percentage point.
- fits.csv and update.csv extract the archived election-only and survey-informed comparisons. Error zero switches the survey off. Simulation.csv aggregates the election-only trial results. Coverage and wrong are fractions. Paired.csv contains differences of per-election absolute errors and Monte Carlo standard errors.

## Second review and sensitivity checks

- [Predictive slopes](results/slope-check.csv) compare the actual four vote-weighted education gradients with 6,000 new elections per specification. The tail columns include ties. The simulated slopes sum to zero within each election.
- [Paired refits](results/refit-pairs.csv) and [summaries](results/refit-summary.csv) use the first 100 draws of each series. A reversal means a negative contextual mean and a positive no-slope mean on the PIP line. Each interval width refers to the central 95% posterior interval within one election. The summaries describe variation across elections. The 48 original stress tests remain separate in stress.csv.
- [Composition](results/composition.csv) compares the baseline, two within-town imputations and 100 paired PRCS perturbations. The joint draws vary three block-group counts and two municipal counts. They hold geometry and turnout fixed. Public margins of error do not supply a joint covariance matrix. This is sensitivity analysis, with no calibrated survey or voter-level likelihood.

Run `make replicate3` for the offline analysis and document checks. For the slower numerical reruns use the following at the repository root after `make build`, or in the extracted archive root after running `python tools/study.py` there to stage the four kernel sources in `build/`. Use g++ on Linux. Run these sequentially because the scripts compile to the same library. The municipal and composition scripts can run independently of the first two. After refitting, rerun analysis.py, figures.py and render.py as described above.

```sh
export OPENBLAS_NUM_THREADS=1
python papers/03-inference/scripts/predictive.py
python papers/03-inference/scripts/precision.py
python papers/03-inference/scripts/slope_check.py
python papers/03-inference/scripts/refit_composition.py
python papers/03-inference/scripts/municipal.py
```

The predictive script estimates modes, summarizes 400 elections per specification and runs 48 stress tests. The precision script reports posterior modes. The slope script uses new scrambles and seeds 87412 and 87413. It writes predictive-slopes.csv and refits.csv in inputs/. The composition script writes composition-refits.csv. The model identifiers cluster and flat denote contextual and no-slope with municipal effects. The original fits.csv is a subset of data/research/unit-ei/estimates.csv.

To refresh the survey extract from the [2023 five-year Census summary files](https://www2.census.gov/programs-surveys/acs/summary_file/2023/table-based-SF/data/5YRData/), run the following inside the repository’s papers/03-inference/ directory using local copies of the indicated tables. The extracts needed for offline refits are included. The optional extraction step uses the repository allocation.csv file.

```sh
python scripts/extract.py /path/to/acsdt5y2023-b15003.dat
python scripts/acs_inputs.py /path/to/acsdt5y2023-b15003.dat /path/to/acsdt5y2023-b01001.dat /path/to/acsdt5y2023-b15001.dat
```

## Third review

- [Tables 8a and 8b](results/municipal.csv) compare contextual and no-slope baselines with and without the vote-weighted municipal mean of graduate share. A zero scale omits the mean. Positive scales multiply its conditional prior standard deviation. Each of ten fits uses 4,096 proposals and 3,000 predictive elections. The two seeds are 4242 and 29471. Script municipal.py checks the original likelihood against the compiled kernel and writes inputs/municipal-fits.csv and inputs/municipal-slopes.npz. The arrays index predictive election, slope (overall, within, between) and choice (PIP, PNP, PPD, other).
- [Coverage](results/refit-coverage.csv) counts the realized contrasts inside nominal 95% intervals by generating model, fitted specification and choice. Trend 1 denotes the contextual fit. The Monte Carlo standard error describes variation across 100 simulated elections.
- [Poll counterexample](results/poll-identification.csv) assigns different weights to hypothetical respondents within the same published cells. The standard errors illustrate why a design variance cannot be recovered from those cells. They are unsuitable as estimates for the actual survey.

## Fourth review · revision 1.2.1

[Table 8c and its underlying statistics](results/municipal-diagnostics.csv) use the same 3,000 predictive elections per fit as Tables 8a–8b. The ten fits include the two original models, their municipal extensions and six sensitivity runs. The table shows seed 4242 at scales 0 and 1. Table 7 reports the separate 6,000-draw slope experiment. Table 9 reports the four-generator stress tests.

- Each row identifies a model, municipal prior scale, seed and statistic. The **decile** rows report mean vote shares in fractions across units in each graduate-share decile. The ten groups run from lowest to highest attainment. Within each group each unit has equal weight.
- The **shape** rows report skewness and excess kurtosis for residuals from three ordinary least squares regressions of Helmert log ratios on the corresponding baseline predictors. We refit the regressions in each simulated election. These use population moments with Fisher's definition of excess kurtosis.
- The low, median and high columns give predictive percentiles 2.5, 50 and 97.5. An outside flag of 1 means the observed value lies outside that pointwise range. These checks use the same election and are dependent. They do not provide a joint test or identify how graduates voted.

Run the standard offline analysis to recompute the observed statistics, quantiles and counts. The optional municipal.py run also regenerates inputs/municipal-diagnostics.npz alongside the slope draws. Both files use the same keys and draw order. In each 3,000-row diagnostics array, the first 40 columns run through PIP, PNP, PPD and other within each decile. The remaining six columns hold skewness and then excess kurtosis in coordinate order.
