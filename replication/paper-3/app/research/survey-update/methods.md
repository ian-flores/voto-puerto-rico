# Survey-informed sensitivity analysis · Puerto Rico governor, 2024

## Interpretation

We ask how the estimated group gap in support for each governor choice changes if a November pre-election poll carries some information about that gap. The update preserves the observed election returns in every area. Individual votes remain unknown. Model-based uncertainty can be narrow even when a structural assumption reverses the conclusion.

The displayed gap is support among the first group minus support among the second, in percentage points. We pool estimated votes separately within each group before subtracting. This differs from averaging local gaps. On the earlier municipal dashboard the featured statistic is the average within-municipality gap. Use the island_gap column for a like-for-like comparison.

The default uses all municipal votes, a local composition trend, equal relative voting rates, a nested education definition and an assumed 15-point error. These are illustrative choices. No empirical estimate of that error or unique best model is available from the published tables.

## Survey evidence

The [AtlasIntel November 1–4 survey](https://cdn.atlasintel.org/f9c0a258-1f9c-4d58-9656-353e497d81f0.pdf#page=8) covered 4,914 likely voters. See pages 4, 7 and 8 and ../surveys/review.md. We use the November education and gender cross-tabs separately. We do not multiply their likelihoods together. The February hypothetical ballot is excluded. There are no comparable verified joint tables for earlier elections here. Age cutoffs do not line up with the model.

Within each group, divide each response share by the sum of named candidates plus write-ins. Drop undecided, abstention and blank or invalid responses. This approximates a valid-choice denominator. We retain PIP, PNP and PPD and combine PD, MVC and write-ins into Other to match the election models. The raw Dalmau education difference is 41.5% minus 26.5%, or 15.0 points. After rescaling, it is 15.32 points. The published percentages are rounded. Rescaling cannot correct for late changes of mind or turnout.

## Voters and groups

Let f be the first group's local adult fraction, and r its relative rate of casting a valid vote compared with the second group. Each local ballot share x is r f / (1 − f + r f). We test r of 0.75, 1.00 and 1.25. Each assumption triggers a new geographic fit. X is x averaged with local valid votes as weights. This is a scenario for differential representation. It does not estimate absolute turnout.

For education, the election comparison is adults with a bachelor's degree or higher versus all other adults. The survey reports higher education versus primary or secondary schooling. The higher category accounts for 56.2% of the poll profile, about 56.08% after the valid-choice adjustment using the rounded response totals. Call that adjusted fraction H.

* Nested assumes graduates form a subset of the survey's higher group. Assume X also describes the graduate fraction in the survey's valid-choice population and that higher-education nongraduates vote like all other nongraduates. The expected poll gap is then c times the graduate gap, with c = X / H. This is an assumption about the crosswalk, not an observed graduation rate among respondents.
* Mid uses c = (1 + X / H) / 2.
* Direct sets c = 1 to test equal gaps under different definitions.

For the female-minus-male comparison, the poll's gender labels and the Census sex categories are treated as approximate counterparts. Only direct mapping is used. Neither analysis adjusts for the other demographic characteristic.

## Bayesian calculation

For the municipal analysis use Appendix ../ei/methods.md. For ordinary electoral units use ../unit-ei/methods.md. Each geographic fit models four choices jointly. Both specifications include a baseline intercept. The trend adds local group composition as a predictor of baseline support. Units also share municipal random effects. The municipal sample has 78 municipalities and 1,276,107 valid votes. The unit sample has 1,285 eligible ordinary units and 1,065,210 valid votes. The survey describes the island as a whole. Using it for the ordinary subset requires an additional assumption that its gap is informative about this subset.

For each draw let D be the four pooled election gaps and P the four rescaled poll gaps. Both sum to zero. The added log likelihood, up to constants, is

    −0.5 × 0.75 × sum((P − c D)²) / s²

This is an isotropic Gaussian on the three-dimensional zero-sum subspace. The projection onto that subspace has diagonal 0.75. The factor 0.75 therefore makes s the marginal standard deviation of each gap discrepancy in percentage points. Each candidate's posterior uses all four choices simultaneously. We use s = 8, 15 and 25 to span stronger to weaker survey influence. These are hypothetical total discrepancies covering sampling, measurement, definition, population and intention-to-vote differences. The model assumes zero mean discrepancy and conditional independence given the modeled gaps and scenario. Systematic poll bias could violate these assumptions. Subgroup sample sizes and design effects are unavailable. We do not use 4,914 as a subgroup count or apply a headline poll margin of error.

The election-only baseline omits the entire survey term. It is coded error = 0 as a switch, never a zero-variance observation. Each update reuses the same draws as its baseline, with proposals covering election-only and strong-survey modes. The data are reused across scenarios. Scenarios are alternatives, not independent experiments. The app does not select or average models based on agreement with the poll.

## Reading the files

results.csv contains 768 rows including common baselines repeated across education mappings. level is ei for municipalities and unit-ei for ordinary electoral units. trend is 1 when the composition term is included. first, second and observed are percentages. gap, low and high give the posterior mean and central 95% interval in percentage points. reported is the raw poll gap, poll is the rescaled gap and coefficient is c. positive is the percent of posterior weight above zero. Values close to 0 or 100 are conditional on model assumptions and limited by numerical resolution. ess is an importance-weight concentration diagnostic, unrelated to survey sample size.

The integration uses 8,192 scrambled Sobol points per geographic fit with multiple Gaussian proposals and the prior. Checks verify all four probabilities sum to one in each group, recombination reproduces observed vote shares, and baseline means agree with the prior implementations to within 0.3 point. A second scramble with 16,384 points changed mean gaps by at most 0.045 point. The largest change in an interval endpoint was below 0.88 point. These are numerical checks, not tests against actual individual votes.

## Reproduction

Open public/research/survey-update.html for the offline dashboard. Rebuilding requires Python with NumPy, SciPy, pandas and g++ on Linux. Run python survey_update.py, python check_survey_update.py --rerun and python survey_update_report.py from the extracted directory. The underlying Census allocations and survey transcriptions are documented in the included methods and review files.
