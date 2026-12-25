# What can municipal totals tell us?

The question is whether groups of voters within the same municipality differed in their support for governor candidates. Municipal vote shares and resident demographics alone do not identify those differences. These estimates describe how assumptions change the conclusions. They are unsuitable as individual predictions or measurements of individual voting.

## Data

Each fit uses the 78 municipalities in one election. The omission check uses 77. Results come from the municipal returns compiled in Voto PR. Source fields in the bundled municipalities CSVs link to the historical results or name the CEE XML. PIP, PNP and PPD are gubernatorial choices. Other collects remaining valid choices. Candidate options changed, especially with the 2024 alliance between PIP and MVC. Blank and invalid ballots are excluded.

[Puerto Rico Community Survey five-year summary files](https://www2.census.gov/programs-surveys/acs/summary_file/) ending in 2011, 2015, 2019 and 2023 provide table B15001 for ages 18 and older. The extraction sums bachelor's and graduate degrees across both sexes and five age bands. We checked the corresponding 25+ percentages against the earlier explorer. Each fit compares one partition separately.

| Group | Comparison |
| --- | --- |
| Bachelor's degree or higher | All adults without a bachelor's degree |
| 18–34 | 35 and older |
| 65 and older | 18–64 |
| Female | Male, using Census sex categories |

These are overlapping analyses, with no joint adjustment across partitions. The estimates of adult residents include people outside the electorate. They supply composition proxies, never exact counts of group ballots. Culebra had more valid ballots than estimated resident adults in 2012, 2020 and 2024. Both timing and geography can affect this comparison. We report results with and without Culebra. No individual records are used.

## What the margins permit

Let x be the assumed fraction of valid votes cast by group A within a municipality, y the observed four-choice vote distribution and V valid votes. In the default scenario x is the group's share of adult residents. If r is its relative rate of contributing a valid vote, x = r f / (1 − f + r f) for resident share f. We test r = 0.75, 1 and 1.25.

For a choice with observed proportion y_j, the feasible group A share lies between max(0, (y_j + x − 1) / x) and min(1, y_j / x). The island bounds average each endpoint using V x weights. These are marginal bounds for that choice, conditional on assumed group size. They are not a probability interval.

## Bayesian model

We use a two-group, four-choice continuous-share model with exact municipal margins. Let H be a three-row orthonormal Helmert contrast matrix. For municipality i, choice probabilities are

    B_i = softmax(a_i H)
    A_i = softmax((a_i + d) H)
    y_i = x_i A_i + (1 − x_i) B_i

Municipal log-ratio vectors a_i follow independent multivariate normal distributions with common covariance S and mean X_i C. X contains an intercept and, by default, the local group fraction centered and scaled in 10 percentage point units. This term lets support in both groups change with municipal composition. The no-trend model removes this term. The shared log-ratio contrast d has independent normal coordinates with mean zero and standard deviation 0.75. Sensitivity fits use 0.35 and 1.5. This shared contrast is a strong pooling assumption. It permits varying probability differences across municipalities but constrains the differences in log odds.

S follows an inverse Wishart prior with 5 degrees of freedom and scale 0.1 I. Conditional on S, the coefficient rows have independent zero-mean normal priors with covariances 100 S for the intercept and S for the slope. We integrate out C and S analytically. At given d, q_ij = logistic(c_i + (d H)_j) is the fraction of choice j allocated to A. We solve for c_i so the sum of y_ij q_ij equals x_i. This determines both group distributions and a_i exactly. The density in observed log-ratio coordinates includes the inverse Jacobian. Its forward determinant is the sum of y_ij q_ij (1 − q_ij) divided by x_i (1 − x_i).

We integrate over d with 8,192 scrambled Sobol points per fit, evenly split between the prior and a Gaussian centered on the posterior mode with estimated inverse Hessian scaled by 1.25 squared. We weight using the full mixture density. The ess field is the inverse sum of squared normalized weights, a concentration diagnostic. It does not certify identification or validate the model.

## Interpreting estimates.csv

Percentages and differences use percentage points on a 0–100 scale for shares. Point estimates are posterior means with 2.5th and 97.5th weighted percentiles. Group and rest shares pool across municipalities using V x and V (1 − x) weights. island_gap subtracts those two estimates. within_gap subtracts the two shares locally first, then weights municipalities by V. The latter is the dashboard's primary comparison. The estimates describe separate elections. They cannot recover voter transfers.

The context scenario is the default. Reference omits the local composition slope. Low and high vary relative representation. Tight and wide vary the prior on d. Omit excludes Culebra. Each of the last five changes one feature of the default at a time. Survey sampling errors, spatial dependence, heterogeneous log-odds contrasts and unmeasured local factors are outside the intervals. None of the scenarios can resolve the lack of observed voter group margins.

## Reproduction

Open public/research/ei.html to inspect the bundled static results. With NumPy, SciPy and pandas installed, run `python ei.py` followed by `python check_ei.py` from the extracted directory. The checks cover the margins, Jacobian, a synthetic example with known contrasts, and a second randomized integration for 2024 education. A single simulation checks implementation under the assumed model. It cannot validate actual group votes.

Optional source refresh with `python ei_inputs.py` requires curl, Beautiful Soup, Excel readers and network access. It uses the bundled returns.csv and downloads Census files. Run the estimation and checks again after a refresh.
