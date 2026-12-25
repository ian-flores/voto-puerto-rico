# Voto PR • Selection audit

## Question and population

How far do the 182 experimental four-election matches depart from each year's full set of ordinary electoral units? The benchmark is the observed ordinary-unit census. This comparison quantifies the discrepancy that would result from using the matches as a stand-in for all ordinary units. It does not identify the expected bias of a hypothetical selection process or the voting behavior of individuals.

Results come from the Voto PR unit_results.csv compilation of [Elecciones en Puerto Rico](https://electionspuertorico.org/datos/) and CEE results. Special reporting codes 70 and above are excluded in both groups. They lack comparable residential geography. Other candidates and write-ins are included in valid governor votes. Blank, null, over- and undervotes are excluded. The benchmarks differ from official all-channel results. Registration figures are the archived counts, which can change with administrative practices. They are not turnout.

The four-years.csv panel was joined to annual returns by year, municipality and that election's unit code. An unmatched unit is any remaining ordinary record that year. Historical units were neither reassigned to new codes nor assumed identical across years. The selected set has 182 units and 51 municipalities in each year. See research/METHODS.md for geographic filters. The 2012 and 2016 election-day boundaries remain unverified.

## Vote share and geographic composition

For each party, sum votes before dividing by all valid votes. In votes.csv, gap equals matched minus all ordinary units. vs_other equals matched minus unmatched. Both are in percentage points. The observed gaps are exact for the archived returns, conditional on this selection. No standard error is required to describe them.

The geographic breakdown is an accounting identity with a particular sequence of substitutions. M is the matched share. W is the weighted mean of full municipal ordinary shares using each municipality's share of matched votes. R is the full ordinary share in the 51 covered municipalities. A is the full ordinary share in all 78.

* Within = M − W. Which units were included within covered towns?
* Mix = W − R. How differently are those towns weighted?
* Omission = R − A. What changes when the other 27 towns are included?

These components sum to M − A. Contributions depend on the ordering. Offsetting components are possible. The coverage field geo_tv is 100 times half the sum of absolute differences between the matched and full distributions of valid votes across municipalities. Its range is 0 to 100. In places.csv, pct is the fraction of a town's ordinary votes in the panel, expressed as a percentage.

The random-sample reference range takes the 2.5th and 97.5th percentiles from 5,000 equal-probability draws of 182 ordinary units without replacement per election, pooling votes in each draw. This is a simple scale benchmark. It does not simulate four-year boundary matching or account for selection by geography. It is not a confidence interval for the observed gap.

## Demographic balance

For every year's ordinary units, allocate Puerto Rico Community Survey block group estimates for the preceding five-year window. For 2012 and 2016 use the municipality and same-code 2010 Census voting district as a geographic proxy only. This yields demographic estimates for 1,472 of 1,533 and 1,451 of 1,501 units respectively. Unlinked units still count in electoral comparisons. For 2020 and 2024 use the atlas's election-specific polygons for both groups, including matched units. This differs from the fixed 2010 footprints of the longitudinal study. The 2020 and 2024 assignments use 2010 and 2020 block points respectively. Unambiguous matches are normalized within block group. Adult population weights allocate degree and employment counts, using population where adult weights are unavailable. Other indicators use population weights.

Education is the bachelor's-or-higher share among adults 25+. Other rates cover poverty among people with status determined, age 65+, homeownership among occupied homes and unemployment among the civilian labor force. See footprint.py for the exact PRCS count definitions. These are estimated characteristics of areas, not demographic records of voters.

Balance.csv gives equal-weighted means of available unit values. Here gap is matched minus unmatched. SMD divides the gap by the square root of the average of the two group sample variances. There is no universal SMD cutoff for bias. Party entries ending in _pct average unit shares and differ from votes.csv's pooled shares. Within2024.csv subtracts each unit's town-wide mean from its value and averages the matched residuals.

## Calibration check

The target uses ordinary units with complete predictors and positive valid votes. This excludes the unlinked early records and a zero-vote unit in 2020. Begin with weights proportional to matched valid votes. Exponentially tilt them to reproduce target vote-weighted means of the five demographic indicators and log registered voters. The fit uses no party outcomes. Weights sum to one per year and the six mean constraints were checked to numerical precision. The Kish effective sample size is one divided by the sum of squared weights. This measures weight concentration, ignoring spatial dependence. The reweighted gap is relative to the complete-data target. No missing municipality acquires direct representation. This is a retrospective sensitivity check, not a validated correction or a forecast.

## Education slope checks

Regressions.csv compares separate annual equal-unit linear regressions of governor share in percentage points on all five predictors simultaneously, with an intercept. Each education coefficient is per five percentage points. The change row is the 2024 coefficient minus the 2012 coefficient. The gap is matched minus all complete cases. Its percentile interval uses 5,000 paired municipality bootstrap draws. The same 78 municipality draws with replacement apply to all groups and years, preserving dependence within towns and across elections. These intervals describe sensitivity to geographic composition under a cluster sampling approximation. They omit boundary and survey uncertainty and cross-town spatial dependence.

Mixed.csv repeats the 2024 linear mixed model from the advanced dashboard for each group, with a municipal random intercept and an added log of one plus 2023 mapped police records per 1,000 residents. The population threshold of 500 leaves 162 matched and 1,058 unmatched units. Coefficients and Wald intervals were converted to the same five-point education increment. The resulting slopes are not the Bayesian spatial contrasts or the 182-unit nested estimates. Similar slopes for some predictors do not establish that the earlier panel or all fitted quantities are unbiased.

## Reproduction

Use text for identifiers and preserve leading zeros. Units.csv includes the matched flag, native map year, vote counts, allocation numerators and denominators and complete-case flag. The reference key exists only for matched rows. Run selection_data.py and selection.py after the unit, reconstruction, and 2024 mixed-model stages in the atlas source tree. Both simulations use the seeded NumPy generator in selection.py. Run package.py to rebuild the full app download.
