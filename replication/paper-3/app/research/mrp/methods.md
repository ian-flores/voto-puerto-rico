# Voto PR • Geographic MRP validation

## Question

Can the 182 matched electoral units recover gubernatorial vote shares in the rest of Puerto Rico's ordinary electoral units? Each regression is fitted to one election. The multilevel model has municipality and electoral-unit levels. Poststratification cells are geographic units with aggregate demographics. There are no individual voter records or joint voter demographic cells. The model cannot estimate individual behavior or demographic subgroup preferences.

The poststratification weights are actual valid governor votes in each unit, including those whose party results are withheld. This tests retrospective recovery of shares given known vote volume. It does not test a turnout forecast or predict another election. The earlier selection audit already examined these returns, so the exercise is a retrospective holdout check, not a blind prospective evaluation.

## Data and split

Use selection/units.csv from the Voto PR selection audit. See selection/methods.md for election sources, Puerto Rico Community Survey allocation and code matching. Restrict to ordinary units with positive valid votes and all six predictors. Each fit uses the 182 four-election matches in 51 municipalities. No withheld party result enters fitting, prediction or calibration. The remaining units span all 78 municipalities. Predictors are percentages with a bachelor's degree or higher, in poverty, age 65+, owner occupancy and unemployment, along with log registration. Center and scale using training units only. The same specification is used for each year.

The primary validation years are 2020 and 2024. One zero-vote 2020 unit is excluded. This leaves 1,182 withheld units for 2020 and 1,109 for 2024. Earlier proxy analyses rely on 2010 voting districts. In 2012, 61 excluded units had 77,627 votes. In 2016, 50 excluded units had 58,201 votes. Comparisons for those years cover only eligible records. The matched historical boundaries remain experimental. No special reporting units enter the estimand.

## Model

The four categories are PIP, PNP, PPD and all other valid votes. Add 0.5 to each training count for log ratios, with the residual category as reference. Observed shares in scoring remain unsmoothed. Model the resulting three log ratios jointly as a multivariate normal regression. Each training unit is one observation. A municipality shares a random intercept vector across its units. The residual covariance is S. The intercept covariance is r² S. This proportionality is a simplifying assumption.

The coefficient matrix has a zero-centered matrix-normal prior with row covariance diag(100,1,1,1,1,1,1) and column covariance S. The prior for S is inverse Wishart with five degrees of freedom and scale 0.1 I. The SD ratio r has a unit half-Cauchy prior. Integrate over 301 equally spaced log-r points from −10 to 5 with the Jacobian included. Given each point the matrix-normal inverse-Wishart posterior is conjugate after integrating the municipality effects. The grid endpoint masses are in design.csv. There are 5,000 independent posterior predictive draws per year with fixed seeds, without MCMC.

For covered municipalities, draw the common intercept from its conditional distribution. For absent municipalities, draw from the fitted population distribution, sharing each draw across all their units. Add unit residuals and apply the softmax jointly with the reference category. For each draw sum predicted shares weighted by recorded valid votes. Report posterior predictive means and equal-tailed 95% intervals. These simulate area shares and condition on demographics and volume. They omit survey, matching, boundary and model uncertainty, residual spatial dependence and any additional ballot-count sampling. Real geographic errors can be correlated. Narrow aggregate intervals should be treated cautiously.

## Scoring and interpretation

All eligible compares a model prediction for every cell against actual results, including the 182 training cells. Withheld is the stricter test, scoring only unmatched units. Represented and absent partition the withheld records by whether any unit from that municipality trained the model. Municipal map values refer only to withheld units, not whole-town forecasts. The hybrid columns use actual matched votes plus predictions in all withheld cells. The raw baseline pools only matched votes. Entropy balancing reweights matched valid votes to reproduce the six vote-weighted predictor means of all eligible units, as in the selection audit.

The headline mean absolute error averages absolute percentage-point errors over six equally weighted party-year combinations. It is not an average across units. These six results are dependent and too few to establish general calibration. Aggregate coverage was 2/6, so the model should not replace known results. The unit-level MAE and RMSE in scores.csv weight by valid votes. Unit-level interval coverage counts each withheld unit once. Its raw benchmark assigns the single matched vote share to every withheld unit.

## Download

* results.csv contains the four aggregate targets. Columns raw, cal and hybrid apply only to all eligible units. Gap is MRP minus actual in percentage points.
* towns.csv and units.csv contain withheld predictions, actual shares and predictive bounds. Read geographic identifiers as text to retain zeros. Seen means at least one different unit from that municipality was used for training.
* scores.csv and design.csv contain error metrics and data coverage.
* input.csv is the selection-audit snapshot. Reproduction scripts expect the Voto PR source tree with public/research/selection/units.csv and votes.csv. Run OPENBLAS_NUM_THREADS=1 python mrp.py then OPENBLAS_NUM_THREADS=1 python check_mrp.py. The negative control replaces all withheld party counts, refits and checks predictions against the originals. It also checks the entropy-balancing benchmark and weighted aggregates.
