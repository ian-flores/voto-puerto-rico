# Which model recovers a known education gap?

## What was tested

We generated 200 synthetic Puerto Rico governor elections. Each has four fictional ballot choices, two education groups, 1,285 ordinary electoral units in 78 municipalities and 1,065,210 valid votes. The simulation inherits 2024 unit sizes, geography, estimated adult education composition and the existing eligibility filter. It generates every vote choice anew. No A–D label corresponds to a real candidate. The comparison is specific to education and the tested data-generating assumptions.

The target for a choice is its percentage of votes among simulated adults with a bachelor's degree or higher minus its percentage among other simulated adults, both pooled across the island's included units. It is the realized gap in the synthetic ballots. Place of residence can affect this gap even if the groups vote identically within each unit.

Each of four scenarios contributes 50 runs with equal weight. The same seeds across scenarios keep local shocks comparable. No single ranking is valid for every possible electorate. For instance, with moderate survey weight, the unit model without a local trend had 1.03 points of error in the consistent-preference scenario and 25.62 points when a local trend was present.

## Synthetic ballots

For each unit, x is the estimated adult degree fraction from ../unit-ei/inputs.csv. The number of graduate ballots is binomial with the actual valid vote count and probability x, except in the mixed scenario. For each group we draw integer counts from a multinomial distribution for A–D.

Baseline log scores start at the logarithms of (0.34, 0.39, 0.19, 0.08). Independent normal shocks with standard deviation 0.22 enter for each municipality and each unit, by choice. Softmax normalizes the scores. The graduate group gets an additional contrast of (0.53, −0.32, −0.14, 0) on odd runs and its negative on even runs, except as specified below.

* Consistent preference uses this shared contrast in all municipalities.
* No group preference sets the contrast to zero. Sampling and residential sorting can still produce nonzero pooled gaps.
* Local trend adds (2.2, −1.6, −0.6, 0.5) times the centered local degree fraction to both groups' log scores.
* Unequal turnout and local effects retains the trend and adds municipal normal shocks of standard deviation 0.45 to the graduate contrast. The log odds of graduate representation increase by log(1.25) plus a unit shock of standard deviation 0.22. The models continue to assume the original local composition.

The paired illustration uses the first consistent-preference run. Within each unit we exchange A votes from graduates for B votes from other adults. We swap half the smaller of those two cell counts, rounded down. This preserves every ballot-choice margin and each group's size within every unit. The hidden A gap changes from +17.81 to −13.55 points. This illustration is outside the scored trials.

## Models and survey

The four estimators share the likelihood, priors and constrained allocation described in ../ei/methods.md, ../unit-ei/methods.md and ../survey-update/methods.md. Each fit receives only totals by choice, estimated education margins, vote volume, geography and the optional simulated survey. Hidden counts are reserved for scoring and generating the poll. For zero choice cells, add 0.5 to each of that unit's four choices and renormalize to its original volume. This affected 21 of 257,000 unit-election rows. Municipal estimates pool those same margins by valid votes. Unit models include municipal random intercepts. A trend adds centered local education composition as a baseline predictor. The global group contrast remains shared in every fit.

The synthetic poll is a separate draw of 560 higher-education and 440 other responses. The first category mixes graduates and nongraduates using the realized graduate ballot fraction divided by 0.56. The remaining respondents follow the aggregate nongraduate distribution. This intentionally favors the app's nested education assumption in the unbiased scenarios. The model instead uses the estimated graduate fraction divided by 0.56. None of the survey responses comes from AtlasIntel.

No poll omits the survey likelihood. Moderate and strong weighting assume marginal gap discrepancy standard deviations of 15 and 8 percentage points. The biased stress test takes the same poll gap vector and adds 12 points to A while subtracting 12 from B, retaining the strong weight. This is a perturbation of the reported gap, not a change to the ballots. One poll serves all four fits of a given election. Each fit uses common integration proposals across survey settings. A survey can guide numerical proposals even when its likelihood weight is zero, with importance weights correcting for that proposal.

## Scoring and checks

For each model and survey setting there are 200 elections and 800 choice estimates. Four choices in an election share ballots. The total 12,800 rows in trials.csv are repeated comparisons. Mean absolute error is the average absolute difference between posterior mean and realized gap. RMSE is the square root of average squared error. Bias averages signed errors, which cancel by construction across all four choices. Coverage counts actual gaps inside the central 95% posterior interval. Width averages interval lengths. Wrong direction requires the entire interval to be on the opposite side of zero from the truth. Coverage near 100% can reflect very wide intervals.

scores.csv reports Monte Carlo standard errors for mean absolute error using 50 seed-level averages, keeping the choices and scenarios for each seed together. These describe variability across synthetic runs, excluding error from assumptions about real voters. Differences between models should be examined within scenarios. The dashboard highlights the smallest point estimate without a significance test.

We use 1,024 scrambled Sobol draws with adaptive increases for low effective weight count. numerical.csv compares two runs per scenario under a second scramble, 4,096 starting draws and more optimization starts. The largest change in a mean was below 0.34 percentage point and the largest interval endpoint change was under 1.49 points. These checks do not rule out missed modes. The simulation report verifies every known gap from the original random seeds, category sums, interval ordering and the paired illustration's margins.

## Using the files

The standalone page is public/research/simulation.html. To serve it locally from the extracted root, run python -m http.server 8080 --directory public and open http://localhost:8080/research/simulation.html. The existing app navigation links require the full app.

counts.zip contains synthetic_counts.csv, one row per synthetic unit and run, including the eight hidden vote counts. Run numbers begin at 1. The rep field in trials.csv and numerical.csv starts at 0. The synthetic_unit index is an internal row number, not a CEE code. The no_preference scenario is called null inside the generator. Geographic input definitions are documented in ../unit-ei/methods.md.

For reproduction use Linux with g++, Python, NumPy, pandas and SciPy. Run python simulation.py, python check_simulation.py and python simulation_report.py in order. The first step builds the kernel and writes trial caches in a work/simulation directory beside the extracted root. Use --resume only when continuing an interrupted run with the same generator and inputs.
