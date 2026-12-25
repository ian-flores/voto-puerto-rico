# Electoral units and ecological inference

## Main finding

Electoral units add some information about feasible voting patterns. They also make a restrictive model look very precise. In 28 of 32 comparisons in 2020 and 2024 the 95% interval was narrower using units than when pooling the same data by municipality. Yet every feasible range included zero. In nine cases the two municipal-effects models produced intervals excluding zero in opposite directions. Comparisons share ballots and are dependent.

The 2024 PIP education comparison is instructive. Among 1,285 eligible ordinary electoral units, two models that differ only in their local composition term estimate opposite pooled gaps (−29.5 and +46.4 percentage points). The aggregate margins allow −42.6 to +83.5 points assuming the estimated group sizes. None of these numbers measures individual preferences. The PIP candidate also had MVC support in 2024.

## Population and geography

Governor returns and matching flags come from the Voto PR selection audit. See ../selection/methods.md for election sources and geographic assumptions. Special units are outside this analysis. Year-specific ordinary units with usable adult composition and strictly positive counts in each of PIP, PNP, PPD and remaining valid choices enter the likelihood. Zero cells cannot be logged. Exclusion can favor larger or more politically diverse units. Published island-wide results include votes outside this sample. The municipal comparison here uses exactly the eligible ordinary-unit ballots, so it differs from the separate all-municipality explorer.

| Election | Ordinary units | Education sample | Included valid votes |
| --- | ---: | ---: | ---: |
| 2012 | 1,533 | 1,435 | 1,741,112 |
| 2016 | 1,501 | 1,436 | 1,490,688 |
| 2020 | 1,365 | 1,363 | 1,073,386 |
| 2024 | 1,291 | 1,285 | 1,065,210 |

All four education samples cover 78 municipalities. The young comparison excludes one additional unit in 2024 because its estimated group fraction is zero. The matched scenario applies the same eligibility rules to the 182 experimental four-election links. These are separate annual fits. The matched sample can differ slightly by year after filtering.

2012 and 2016 use approximate 2010 Census voting districts. Treat them as exploratory. 2020 uses the PR2020TV map and 2024 uses public ArcGIS electoral-unit polygons. Census blocks supply adult allocation weights within block groups. The earlier three elections use 2010 blocks and 2024 uses 2020 blocks. The survey and ballot populations need not coincide. The population check removes units with more valid votes than estimated adults. This difference can arise from timing, geographic approximation and survey error.

## Demographics

[Puerto Rico Community Survey](https://www2.census.gov/programs-surveys/acs/summary_file/) five-year estimates end in 2011, 2015, 2019 and 2023. B01001 provides adult denominators and ages 18–34, ages 65+ and female counts. The comparisons are ages 35+, ages 18–64 and male respectively. Sex follows the Census categories. All groups are estimated separately.

Block-group B15002 (2011) or B15003 (later) supplies bachelor's or higher counts among those 25+. The block-group education tables used here lack the corresponding breakdown for ages 18–24. We multiply each unit's estimated residents aged 18–24 by the municipal degree rate for that age band from B15001 and add this to the 25+ degree count. The age25 scenario assigns everyone under 25 to the comparison group. It does not remove their votes.

## Matching the margins

For unit i let V be valid votes, x the estimated group fraction of valid votes and y the observed party fraction. The baseline assumes x equals the adult resident fraction. Municipal aggregation sums party votes and V x separately before dividing each by total V. This ensures both scales have exactly the same observed choices, overall group size and vote volume.

The possible number of group votes for a party is between V max(0, x+y−1) and V min(x,y). Sum the endpoints across areas and divide by the group's total estimated ballots to obtain its feasible support bounds. For pooled group share A, overall observed vote share Y and overall group fraction X, the pooled support gap is (A−Y)/(1−X). Transforming both endpoints gives the model-free gap bounds conditional on group sizes. Pooling discards restrictions, so the coarser range can never be narrower. These are per-choice bounds. Individual endpoints need not be jointly attainable for all parties.

## Bayesian fits

See ../ei/methods.md for the logistic-normal mixture, exact margin constraint, priors and change-of-variables determinant. The response has four categories. One common vector of relative log odds links the two groups across areas. This strong restriction can produce false precision, especially with many observations. Intervals condition on the inputs, model and assumed group composition. They omit survey uncertainty, geographic crosswalk error and unmodeled spatial dependence.

* town and unit use the same contextual specification. The unit model treats units as conditionally independent. Both include an intercept and local group fraction centered and scaled by ten percentage points.
* cluster adds a shared municipal random intercept vector with covariance equal to the unit residual covariance. The resulting row covariance is I + Z Zᵀ where Z contains municipal indicators. This assumes equal variance components. We chose this as a sensitivity specification. The variance ratio is fixed.
* flat keeps municipal effects and removes the local composition slope. This substantially changes how the model assigns differences between places to demographic groups.
* low and high multiply the group's relative rate of contributing a valid ballot by 0.75 or 1.25. wide doubles the prior standard deviation on group contrasts to 1.5. screen, matched and age25 change the sample or group definition as described above. Each varies one feature of cluster.

The primary estimand is the pooled gap, first group minus comparison group, in percentage points. within_gap instead averages local differences with valid vote weights. The latter changes interpretation with the geographic scale. The dashboard compares pooled gaps. Spread is the vote-weighted standard deviation of the assumed local group percentage. The over column counts baseline eligible rows exceeding the estimated adult population for that group and year.

We integrate over three free contrasts with scrambled Sobol importance sampling using the prior and a mixture of local Gaussian proposals centered at numerical modes. The pilot starts from zero and several separated high-density candidates. For the difficult 2012 older fit we add a grid of starts. The C++ routine solves the margin constraint with safeguarded Newton steps. The outputs report draws, effective weight counts and the number of local proposals. Multiple modes and missed modes remain possible. These numerical diagnostics cannot establish the assumptions.

## Reproduction

Open public/research/unit-ei.html in the extracted folder for the offline dashboard. Within the extracted root, use Python with NumPy, SciPy, pandas and a C++ compiler named g++. The optional input reconstruction also uses the mapping dependencies in requirements.txt.

1. Run `python unit_ei_inputs.py` to reconstruct inputs from the bundled block-group allocations, municipal education counts and selection data. The supplied inputs.csv can also be used directly.
2. Run `python unit_ei.py` followed by `python unit_ei_flat.py`. The first compiles the likelihood kernel.
3. Run `python check_unit_ei.py` and `python unit_ei_report.py`.

The checks compare the kernel against independent NumPy likelihood and allocation calculations, including a dense municipal covariance test. They rerun the 2020 and 2024 education comparisons with a different scramble and more starts. The report checks matched margins, probability bounds and interval ordering. These checks test implementation and numerical stability. There is no independent voter-level ground truth.
