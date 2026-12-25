# Who Gets Left Off the Map? Geographic Selection in Puerto Rico’s Elections, 2004–2024

VOTO PR   /   WORKING PAPER 02   •   RESEARCH REVISION 1.2.1

Abstract. How much electoral change would we recover by following only places with similar boundaries? We test an illustrative design against Puerto Rico’s ordinary-unit returns. From 2012 through 2024, 182 reconstructed units understate support for the Puerto Rican Independence Party by 18–23% of its ordinary vote share. The shortfall rises from 0.52 to 6.29 percentage points. Relative to the ordinary share it eases between those endpoints, while the magnitude of the log-odds gap grows by 26%. Averaging substitution orders attributes −4.45 points to municipal weights, −1.99 to selection within municipalities and +0.15 to omitted municipalities. Varying the overlap requirement from 80% to 99.5% changes the 2024 shortfall from 1.75 to 11.26 points. A stricter historical extension to 51 candidate units understates the 2004–2024 decline of the two established parties by 5.17 points. We find a similar distortion by applying fixed municipal weights without relying on early unit links. The cost of geographic comparability depends on the selection rule and the outcome scale.

Keywords   •   Electoral geography, selection bias, Puerto Rico, geographic harmonization, calibration weights, party competition

## 1. The political cost of following the same places

In 2012 a researcher with returns for 182 carefully selected electoral units in Puerto Rico would have estimated that the Partido Independentista Puertorriqueño (PIP) received 2.03% of the ordinary gubernatorial vote. The ordinary-unit count gives 2.56%. In 2024, following the same reconstructed places gives the party’s candidate 28.17%. The corresponding ordinary-unit count is 34.46%. A panel that was half a point low at the beginning of the study was more than six points low by its end. Its share of the votes available for analysis barely moved. The proportional shortfall actually eased between those endpoints, from 20.35% to 18.26% of the ordinary share. On a log-odds scale the discrepancy grew over the same period. The assessment of stability depends on what the analyst seeks to estimate.

The attraction of such a panel is easy to understand. A scholar investigating a changing relationship between education and party support wants to compare the same neighborhoods before and after an election. A boundary revision can move an apartment complex into a different reporting unit, producing an apparent political swing without any change in preferences. Selecting places with closely aligned maps addresses one source of error. It also makes map continuity a condition for entering the study. If the political geography of the excluded places evolves differently, that condition can alter the trend the researcher hopes to explain.

Puerto Rico provides a way to observe the discrepancy. We know the gubernatorial counts across ordinary reporting units even where the historical map is uncertain. A unit can therefore enter a cross-sectional benchmark without qualifying for longitudinal study. The usual problem of missing outcomes is partly reversed. We can observe election totals for places we cannot confidently follow. This permits a direct audit of how an apparently comparable panel describes an electorate observable in full.

The central finding concerns the way that error changes. Municipalities with no matched units are an obvious source of concern. Yet in 2024 the 51 municipalities represented in the four-election panel, taken in full, gave the PIP candidate slightly more support than Puerto Rico’s ordinary units as a whole. The large negative discrepancy emerges chiefly because the selected units give those municipalities very different weights. A coverage map that colors every represented municipality alike would conceal the most consequential feature of the sample.

We pursue three comparisons. First, we measure how the geographic distribution of votes interacts with changes in political competition. Second, we extend the historical window by comparing Census voting districts from 2000 and 2010 with later geography. The early extension is deliberately conditional. We also estimate a six-election municipal comparison that survives even if every early unit link is discarded. Third, we examine which conclusions change when the selected units are calibrated to observed demographics. This last exercise distinguishes a discrepancy in an aggregate share from a discrepancy in a regression coefficient.

The contribution is a way of evaluating a research design before generalizing from it. A panel can offer useful evidence about change in the places it follows. The additional claim that it recovers change across an entire jurisdiction has an observable implication whenever the annual returns survive. Researchers can check the trend directly, decompose its error and repeat the analysis at the coarsest geography whose identity they trust. This is a test of a deliberately restrictive design. We have no estimate of how often electoral researchers apply these screens.

## 2. Geographic continuity and political change

### 2.1 What harmonization buys

The modifiable areal unit problem concerns how the size and arrangement of territorial units affect statistical results (Openshaw 1984). Longitudinal research adds a further choice. When a boundary moves, the analyst can move the observations onto a common geography or restrict the analysis to places that pass a continuity test. Both approaches use geographic information. Each makes a different demand on the evidence.

A common-geography design redistributes quantities across boundaries. Logan, Xu and Stults (2014), for example, construct comparable census tract data across decades. For elections, the analogous operation can require assumptions about the distribution of votes within a split unit. A population crosswalk may closely approximate the location of residents while allocating the ballots of a concentrated political constituency poorly. The secret ballot leaves little direct evidence with which to recover the missing within-unit distribution. Areal interpolation instead allocates split source counts across destinations (Goodchild and Lam 1980, Gotway and Young 2002). If allocation weights exhaust each source, it preserves island totals exactly, giving zero aggregate discrepancy by construction. Its risk lies in local misallocation. A panel selected for geographic persistence reverses that tradeoff. Either strategy can change regression slopes through aggregation (Fotheringham and Wong 1991).

Restriction avoids allocating the votes of split units. The political quantity being estimated then depends on where matches survive. In the language of selection, geographic stability, the availability of records and the success of record linkage jointly determine inclusion. These processes can be related to settlement patterns and administrative practice. The data here do not tell us which of them caused a particular exclusion. In particular, a failed match can reflect a missing document, a recoded district or a real territorial change. Labeling the entire comparison group geographically unstable would assume the answer.

The problem resembles nonprobability sampling in an important respect. A large number of observations can leave substantial error when inclusion and the outcome are related (Meng 2018). In an electoral panel, the number of ballots can run into the hundreds of thousands while the consequential imbalance is concentrated in the relative representation of a few municipalities. Counting ballots as independent draws would give great apparent precision to the wrong comparison. Attrition studies distinguish a selective sample from the bias in a particular coefficient (Fitzgerald, Gottschalk and Moffitt 1998). Here the relevant inclusion rule is spatial, and the observed target permits a direct check on the extrapolation required in nonprobability inference (Elliott and Valliant 2017).

### 2.2 Why the error might grow

Imagine two municipalities with equal numbers of votes. A fixed panel draws three quarters of its votes from the first. If the party of interest receives 10% in both towns, the panel reproduces the overall share exactly. If support rises to 20% in the first and 60% in the second, the panel gives 30% against a benchmark of 40%. The panel has stayed fixed. What has changed is the political meaning of the imbalance it carried all along.

Three observable implications follow. First, stable vote coverage may accompany a widening discrepancy. Second, if the changing municipal distribution of party support matters, fixing the panel’s municipal weights at an earlier election should preserve a substantial part of the divergence. Third, if omitted municipalities drive the result, substituting the full returns of the represented municipalities should leave a large residual discrepancy. These are diagnostic implications developed in the course of the analysis. They are exploratory, and the tests share data.

There is a second reason to expect different results for different estimands. A sample concentrated in places with lower educational attainment can reproduce a linear gradient if the conditional relationship is common and the relevant range is observed. Its unconditional party share can still be wrong. Conversely, a correct aggregate can conceal different slopes if positive and negative errors cancel. This is why we compare levels, changes and adjusted gradients separately. The distinction is related to the dependence of survey weighting decisions on the model and the population quantity of interest (Gelman 2007).

### 2.3 Puerto Rico as a demanding case

The Partido Nuevo Progresista (PNP) and Partido Popular Democrático (PPD) together received more than 94% of ordinary gubernatorial votes in each election from 2004 through 2012. The range of outcomes available to other candidates was correspondingly limited at the island level. By 2024 their combined share was 58.31%. A geographically uneven expansion of support for competitors could expose distortions that were difficult to see during a period of concentrated competition.

Vézina (2014) places Puerto Rican nationalism in a distinctive institutional setting. Vélez Méndez (2021) examines the electoral incentives surrounding 2016 and 2020. Candidate entry and coordination complicate any interpretation of a party line as a constant measure of constitutional preference.

In 2024 the alliance involving the PIP and Movimiento Victoria Ciudadana (MVC) supported Juan Dalmau for governor. MVC’s program announcement identifies the shared candidacy (Movimiento Victoria Ciudadana 2024). The PIP line therefore measures an electoral coalition in a way that can differ from earlier elections. For this reason we also track the combined PNP and PPD share. Gains outside those parties could accrue to independents or several organizations. The two series have distinct political meanings even when their errors move in opposite directions.

Finally, Puerto Rico has a practical advantage for this exercise. The 78 municipalities provide a common administrative scale for all six elections. They let us examine the consequences of local geographic selection at a level where we do not need the historical outline of every unit. That fallback is especially valuable for 2004 and 2008. It makes the strength of the historical claim separable from the success of a particular crosswalk.

## 3. Returns, geography and historical reconstruction

### 3.1 Defining the electorate

The data combine gubernatorial returns compiled by Elecciones en Puerto Rico with Comisión Estatal de Elecciones (CEE) records and the Voto PR geographic archive. The analytical unit is the ordinary electoral unit within its election-specific precinct and municipality. A precinct can contain several electoral units. We combine the three-digit precinct number with the two-digit unit number, retaining the municipality identifier and year. A code alone has no permanent geographic meaning.

The benchmark includes units below 70 in these files. Higher-numbered reporting units have no registered electors of their own in the compiled records and can group ballots by voting procedure or counting arrangement. They lack a consistent residential footprint suitable for this comparison. We exclude them from both sides. Valid votes include named gubernatorial candidates and residual or write-in votes. Blank, invalid and unused vote categories are excluded. Counts are summed before forming shares unless the analysis explicitly assigns equal weight to units.

This definition has a substantial consequence in the two most recent elections. The 2024 ordinary denominator is 1,065,658 votes. Including the special reporting categories would raise it to 1,276,107. The ordinary PIP share of 34.46% is therefore unsuitable as an official all-channel result. Extending the target would combine two problems, the selection of ordinary geographic units and the allocation of ballots outside those units. The present paper isolates the first.

Voto PR working papers, revision 1.2.1. Paper 1, Electoral concentration and displacement in Puerto Rico, follows municipal ranks. Paper 2, Who Gets Left Off the Map?, tests the selection of places. Paper 3, From Places to Voters?, asks what those places reveal about individuals. Each uses the gubernatorial vote, including valid residual choices and excluding blank and invalid ballots.

@ledger

All includes every reporting unit. Ord includes codes below 70. Special is the percentage of all valid votes reported in higher codes, which combine several procedures. Elig retains ordinary units with positive counts in all four choice groups and an interior estimated graduate share. Code follows 182 reconstructed units across 2012–2024, extended by code alone before 2012. Direct uses 51 six-election candidates in 31 municipalities. The 182 units span 51 municipalities. In 2024, 180 pass the additional eligibility test.

The PIP column follows the ballot line. Juan Dalmau ran on that line alone in 2024. MVC endorsed him and fielded Javier Córdova Iturregui as a nominal candidate. His 1,522 votes remain separate, included in Other in Paper 3. Paper 1 uses municipal degree attainment at ages 25 and up, Paper 2 allocates that measure to units, and Paper 3 adds estimated graduates aged 18–24 to model adults aged 18 and up.

Paper 1, Tables 4–5, shows why this matters. In 2024 the PNP and PPD together took 84.73% in special codes and 58.31% in ordinary units. Counting only ordinary units changes the number of municipalities with falling historical share and rising top-two concentration from 29 to 38.

The 2004 and 2008 workbooks contribute 1,676 and 1,562 ordinary records. Including special categories for validation, the archived unit counts reconcile to the corresponding 220 precinct records. Comparison with the CEE retrospective table identifies 130 additional named votes in the archive for 2004 and 41 for 2008. Those figures refer to all channels. We retain the archived spatial allocation because the aggregate discrepancies cannot be assigned to specific residential units. The source audit accompanying the first paper gives the candidate breakdown.

### 3.2 Four elections and 182 reconstructed places

The starting panel links 2012, 2016, 2020 and 2024. The reconstruction begins with 2010 Census voting districts, same-key early returns and the project’s 2020 electoral polygons. It screens on both areal intersection over union and population overlap. Two polygons can have very different areas where few people live, or agree in area while disagreeing over a densely occupied block. The dual screen requires close agreement on both dimensions.

The first screen at 98% yields 391 possibilities. Of these, 316 have a preliminary 2024 counterpart. The reconstruction then checks the 2016 precinct boundary and municipality label against the MGGG map, uses a second population base, incorporates local evidence where available in Canóvanas and checks 2010 directly against 2024. The successive exclusions among the 316 are 15 for precinct checks, 14 for the additional population test, two for local evidence and 103 for the direct comparison. The resulting 182 places span 51 municipalities.

The 2024 link can use a different native code. The reference identifier stays fixed throughout. An observed 2012 or 2016 return bearing the expected code does not certify the election-day polygon. A temporary boundary change between the observed map dates could escape detection. The designation “four-election panel” always means a reconstructed candidate set. The selection audit remains meaningful because its membership and the votes attached to those records are observable even when geographic identity is uncertain.

@coverage

### 3.3 Reaching back to 2004 and 2008

All 182 reference keys occur within the expected municipality in both early workbooks. This initially promising result is also a warning. When compared with the earlier Census geography, only five of those keys appear under exactly the same number in the same municipality in 2000. All five have zero areal overlap with the corresponding same-number 2010 district. Code reuse and geographic continuity are different propositions. This exercise cannot date when renumbering occurred, and it does not establish that the 2004 records use the 2000 numbering scheme.

We downloaded both vintages of Census voting districts for all 78 municipalities from the 2010 TIGER/Line release. The relevant vintages are identified by the file suffixes vtd00 and vtd10. The earlier features used here carry the Census pseudo-district flag P. The later features carry flag A. The distinction constrains the interpretation of even a near-perfect overlap. Census representations provide geographic evidence around the elections, while the election workbooks provide the counts.

For each 2010 district we search the 2000 polygons in the same municipality and choose the largest intersection-over-union score. This search ignores the old number. We then require the score and a separate population measure each to reach 0.98. The population calculation places 2010 Census block internal points inside the earlier polygon and compares that assignment with the published 2010 block-to-district code. The numerator is the population assigned to both. The denominator is the larger of the two assigned populations. The common population base holds settlement fixed for the comparison. It cannot describe the precise distribution of voters in 2004.

Of the 182 possibilities, 63 pass both tests. No two survivors in the same municipality claim the same earlier district. A final check compares the chosen 2000 shape directly with the linked 2024 polygon, using the same thresholds and 2010 block points on both sides. This step eliminates 12 more cases. In Adjuntas, for example, the earlier 50-1 shape overlaps 55-1 in 2010 at 99.20% by area and 100% by population. The direct comparison with 2024 achieves only 97.58% by area. Apparent continuity through adjacent comparisons can conceal cumulative drift.

The resulting six-election panel contains 51 candidate units in 31 municipalities, or 306 unit-election records. We attach the early returns using the later reference key present in the 2004 and 2008 workbooks. The old polygon number is used exclusively for the geographic test. This attachment is an assumption. In the absence of election-date unit maps, a different allocation of numbers within a municipality could have assigned an early return to another place. The six-election panel consequently serves as a sensitivity analysis. The all-unit totals and the fixed municipal comparisons below do not require this attachment.

@screen

### 3.4 Geography before precision

The strictest direct check answers a narrow question. Do two endpoint representations enclose almost the same territory and the same 2010 population? That question is distinct from whether the intervening returns were counted within those borders. We also compare changes in registration around the early links. A ratio outside 0.80 to 1.25 from 2004 to 2008 or from 2008 to 2012 flags a discontinuity. The limits are reciprocal so that swapping the two years leaves the classification unchanged.

Registration can change because of migration, enrollment or roll maintenance. Similar counts can also belong to different places. For those reasons we report this diagnostic separately and retain the full geographic sample for the principal calculation. Forty-nine of the 51 candidates pass. The paper’s historical inference should be read in descending order of confidence, from annual totals through municipal weighting to the individual candidate links.

All 51 old boundaries carry the Census pseudo-district flag P. Every old identifier differs from the later one. In Adjuntas the early election records already use precinct 55 while the old Census map uses 50. The polygon comparison tests geography, leaving the electoral code attachment uncertain. For the 51, registered counts correlate at 0.983 between 2004 and 2012, against 0.926 for the remaining 131. For 2008 and 2012 the respective correlations are 0.996 and 0.997. Permuting 2012 counts 5,000 times within municipality and subset gives means of 0.724 and 0.538 for this second comparison. The 21 and 16 singletons cannot move. Both groups show considerable continuity by size. The screen adds little discrimination on this criterion.

## 4. Measuring what the panel gets wrong

### 4.1 Levels and changes

Let A denote a candidate’s share of all valid ordinary votes in one election, expressed on a scale from zero to 100. Let M denote the corresponding share among matched units and U the share among the remaining units. If f is the fraction of ordinary votes in the matched units, then A = fM + (1 − f)U. The selection discrepancy D = M − A is therefore (1 − f)(M − U). The matched-versus-unmatched contrast and the error from using the matched share as an islandwide estimate differ by a known factor.

For a change from election s to election t, the discrepancy is Dₜ − Dₛ. This simple subtraction matters for interpretation. A persistent six-point error in levels need not distort a change at all. A one-point error at the beginning and a six-point error at the end will distort the estimated change by five points. We use percentage points for both calculations and retain unrounded counts through the last step.

The observed quantities are finite-population discrepancies under a specified inclusion rule. We use “selection bias” in this descriptive sense. No probability distribution over administrative decisions is observed. A confidence interval constructed by treating the millions of ballots as independent draws could not quantify uncertainty about whether an old map is correct. The analysis instead separates variation across geographic definitions from a resampling exercise for regression comparisons.

### 4.2 Decomposing the discrepancy

For every represented municipality j, write mⱼ for the share in its selected units and aⱼ for the share in all its ordinary units. Let wⱼ denote its fraction of the panel’s votes and rⱼ its fraction of votes among all represented municipalities taken in full. Define W as the weighted average of aⱼ using wⱼ. Define R as the same average using rⱼ. These two counterfactuals give an exact identity.

D = (M − W) + (W − R) + (R − A).

The first term replaces the selected units’ shares with full local shares while retaining the distribution of the panel. It measures within-municipality selection. The second restores the relative sizes of the represented municipalities. It measures their mix. The third adds the municipalities absent from the panel. It measures omission. Every term uses observed totals. None identifies how a person would vote under another map.

The allocation depends on order. As a check, we calculate B by weighting the selected local shares mⱼ with rⱼ. The alternative path is (M − B) + (B − R) + (R − A). Under this ordering the first term measures the mix and the second measures within-municipality selection. They can change substantially because the municipalities with the least coverage can also have the least representative selected units. We report both paths where interpretation depends on them.

An additional calculation holds municipal weights at their 2012 panel values and applies them to the full ordinary municipal shares of each election. Subtracting the islandwide share gives a discrepancy due to using this one geographic distribution across time. The calculation makes no use of 2004 or 2008 unit identity. It can be carried out by a researcher with only the 2012 sample weights and annual municipal totals for ordinary votes. Because membership was determined using later maps, this is a retrospective diagnostic.

### 4.3 How much error can a geographic imbalance produce?

Let qⱼ be municipality j’s fraction of all ordinary votes. Extend w to all municipalities by giving absent ones zero weight. Total variation distance is half the sum of the absolute differences between wⱼ and qⱼ. It is the fraction of the panel’s municipal probability mass that would have to move to reproduce the full distribution. It does not use party labels.

The absolute difference between W and A cannot exceed this distance times the range of municipal party shares. To see why, split the weight differences into positive and negative groups. Each group has the same total absolute mass, equal to the distance. Assigning the largest share to every overweight municipality and the smallest to every underweight one produces the largest possible positive discrepancy. Reversing these assignments yields the negative bound. Actual shares can produce considerable cancellation.

This inequality separates the magnitude of geographic imbalance from the political variation available to interact with it. It bounds the component that uses full local shares. The within-municipality component can reinforce or offset that quantity. A large bound alone offers little evidence of error. Its value here is in explaining why a small early discrepancy is weak reassurance about future elections.

### 4.4 Demographic calibration and education gradients

For 2012–2024 we use five-year Puerto Rico Community Survey estimates ending in the year before each election. Block-group counts are allocated to units using Census block points and population weights, with adult weights for degree and employment counts where available. The first two elections in this analysis use 2010 district proxies. The later two use election-specific polygons. Each ratio is calculated after aggregating its numerator and denominator. These are neighborhood estimates. They cannot reveal whether an individual graduate voted for any candidate (Robinson 1950).

For each election we begin with weights proportional to the valid votes of the matched units. We multiply each weight by the exponential of a linear combination of covariates and normalize to one. We solve for coefficients such that the weighted covariate means equal those in the complete ordinary-unit target weighted by valid votes. This follows the calibration approach of Deville and Särndal (1992) and the entropy-balancing formulation of Hainmueller (2012). The constraints use the bachelor’s-or-higher share among adults aged 25 and over, poverty, age 65 or older, homeownership, unemployment and log registration. No party vote enters the constraints.

Complete records with positive votes number 1,472, 1,451, 1,364 and 1,291 in chronological order. All 182 selected units qualify every year. We compare both raw and adjusted estimates to this same complete-data target. Early calibrated discrepancies consequently differ slightly in their benchmark from the main estimates. We also carry forward the 2012 ratio of adjusted to original weight for each reference unit, multiply it by each subsequent vote count and renormalize. This transfer test asks how much of the adjustment can be obtained without updating the demographic constraints.

We summarize weight concentration by the reciprocal of the sum of squared normalized weights (Kish 1965). This is the number of equally weighted observations that would yield the same concentration. The interpretation as statistical information would require further assumptions about dependence and heterogeneity. In particular, it does not account for units sharing a municipality.

Finally, we estimate annual ordinary least squares regressions of candidate share on an intercept and the five demographic variables, weighting each complete unit equally. The coefficient of interest gives the change in fitted vote share associated with a five-point increase in the education measure, conditional on the other four variables. The selected and full regressions share observations. We therefore draw 78 municipalities with replacement 5,000 times and apply the same multiplicities to both fits and all years. The central 95% of paired differences measures sensitivity to municipal composition. It omits uncertainty from survey estimation, geographic linkage and dependence across municipalities.

## 5. What changes when the map stays fixed?

### 5.1 A similar fraction of votes across very different elections

The 51 six-election candidates account for 63,208 of 1,958,881 ordinary votes in 2004 and 34,621 of 1,065,658 in 2024. Their share of ordinary votes moves between 3.23% and 3.34% over six elections. The larger four-election panel accounts for between 10.98% and 11.19%. That stability is genuine. The inference that geographic selection therefore matters equally little at both ends of the series fails for both panels.

@series

In 2004 the two historically leading parties together took 97.81% in the 51 candidates and 97.06% across ordinary units. The difference rose to 1.40 points in 2008 and then receded slightly in 2012. The substantial widening comes in 2016, when the panel gives the pair 84.46% against 80.43%. By 2020 the difference is 6.07 points. In the final election it falls slightly to 5.92.

@trend

Taken over twenty years, the panel records a decline of 33.58 points against an ordinary-unit decline of 38.76. Working from the unrounded counts, the panel understates the decline by 5.17 points. The shorter series leads to a similar inference. From 2012 to 2024 the 182 matches understate the decline by 5.14 points. The close agreement of these two errors should be interpreted cautiously. Every six-election candidate belongs to the four-election panel, so the calculations share both cases and outcomes. Paper 1 reports a 34.39-point decline across all valid ballots. The gap between the two benchmarks comes from the changing weight and composition of special reporting units.

The direction of the time trend survives the restriction. The timing and magnitude are less secure. In the 182-unit panel the error for the historical pair changes by only 0.05 points from 2020 to 2024. For the PIP line the discrepancy widens by 2.88 points over precisely those years. The same panel recovers the most recent change in one measure almost exactly while missing a consequential part of another. Analysts cannot validate a design once for every outcome.

### 5.2 A close election exposes a different risk

The 2004 contest supplies a useful stress test. In the ordinary returns the PPD leads the PNP by roughly 0.08 points. Taking all 182 codes that recur in the early archive instead gives the PNP a lead of 1.66 points. The 51 candidates that pass the endpoint checks give the PPD a lead of 0.30 points. A close approximation to the combined share of the two large parties is compatible with getting their order wrong.

This comparison is deliberately confined to the ordinary returns. It is neither a recount nor an estimate of the official margin. Its methodological relevance is that two plausible approaches to carrying the panel back through the archive produce opposite rankings. A procedure evaluated only on its ability to reproduce the sum of the two shares would miss that difference. The full ordinary count is available and should be used whenever the ranking itself is the research question. In 5,000 uniform draws of ordinary units without replacement, the 2004 leader changes in 47.76% of samples of 51 and 48.32% of samples of 182. A reversal by itself offers little evidence of geographic selection.

### 5.3 How the measure of error changes the comparison

The PIP shortfall in the 51 candidates is below one point in absolute value in each of the first four elections. It reaches 3.83 points in 2020 and 6.10 in 2024. The larger panel yields a closely related sequence. In 2024 the 182 matches give the PIP 28.17%, compared with 35.23% in the remaining units. Their difference is 7.07 points. Since the matches themselves contribute nearly 11% of the full denominator, the discrepancy against the ordinary-unit count is smaller, at 6.29 points.

For matched share M and ordinary share A, the point gap equals A times (M/A − 1). The scale table also subtracts log odds to remove dependence on the choice of percentage units. The six code-linked comparisons in the series table show a persistent tilt stretching back to 2004 if the codes are accepted. The 51-unit estimates are more variable, with a smaller proportional shortfall by 2024.

@tilt

At the 98% overlap threshold, the four relative differences in election order are −20.4%, −17.7%, −22.9% and −18.3%. The log-odds differences are −0.233, −0.198, −0.299 and −0.293. Their magnitude grows by 25.9% between 2012 and 2024, with the largest discrepancy in 2020. Neither series changes monotonically.

The two measures differ because the odds also depend on votes for everyone else. With shares expressed as fractions, the log-odds gap equals log(M/A) + log[(1 − A)/(1 − M)]. When PIP support is near 2%, the second term is small. When support reaches a third of the ordinary vote, the same proportional shortfall carries a larger penalty on the odds scale. A roughly one-fifth deficit is therefore a useful description of relative shares alone.

@gap

Each year we draw 5,000 sets without replacement, pooling valid ballots. A uniform draw matches the number of selected units. A second design preserves the number selected in each municipality, fixing zero representation as well. The 2024 municipal design averages −4.49 points. The observed −6.29 lies below its central range, with only one draw at or below it. Thus selection within municipalities matters even after accounting for their representation. These are descriptive benchmarks for this design. They assign no probability to the actual historical linkage.

## 6. Where the discrepancy comes from

### 6.1 Representation inside the represented territory

In 2024 the four-election matches cover parts of 51 municipalities. The other 27 contain 23.84% of ordinary votes. It would be reasonable to expect a large omission term. Yet the joint PIP share in all units of the represented municipalities is 34.61%, compared with 34.46% islandwide. Omitting almost a quarter of the vote shifts this particular mean upward by just 0.15 points.

@decomposition

The largest movement occurs when the full municipal shares are averaged in proportion to the distribution of matched votes. That substitution takes the PIP share from 34.61% to 29.48%. Choosing the matched units within those municipalities then takes it to 28.17%. The first substitution alone accounts for −5.13 points. The next contributes −1.31. The slightly positive omission term offsets part of the two negative differences.

San Juan illustrates the distinction between presence and influence. Four of its 109 ordinary units enter the panel. They contain 3,373 of the municipality’s 107,264 ordinary votes. San Juan consequently supplies 2.88% of panel votes while accounting for 10.07% of ordinary votes islandwide. Measuring each town’s mix contribution relative to the represented-territory mean assigns San Juan −1.38 points. The total does not depend on the centering constant, but individual contributions do.

We delete each represented municipality in turn from both the panel and the benchmark. The 2024 PIP discrepancy ranges from −7.07 to −5.35 points in the four-election panel and from −7.30 to −5.25 in the six-election candidates. No single represented municipality accounts for the result. These ranges describe a sequence of changed target populations. They are useful influence diagnostics and have no sampling interpretation.

### 6.2 Changing the order of substitution

Restoring the relative sizes of the represented municipalities before replacing their selected shares raises the four-election PIP estimate to 31.94%. The mix component is then −3.77 points, and the within-municipality component is −2.67. The mix remains the larger of the two, although the difference is much smaller.

For the 51 candidates, the ordering affects which term is largest. With full local shares the mix component is −5.10 points and the within component is −1.97. With selected local shares the mix component falls to −2.68 and the within component grows to −4.40. Omitting the unrepresented municipalities adds 0.97 points under either ordering. The smaller panel therefore supports a more limited conclusion. Both unequal representation and within-town differences matter, and allocating their interaction to one mechanism can change the apparent ranking.

This distinction has practical consequences. Poststratifying to the true size of each represented municipality is feasible using the official totals. In the larger panel it would still leave a difference of about −2.52 points against the islandwide benchmark. A geographically complete list of municipalities would be useful, but the existing data show why expanding the list alone cannot guarantee representative observations inside each place. Averaging the two orderings gives a symmetric allocation for 2024 of −4.45 points to mix and −1.99 to the within-municipality difference, plus +0.15 from omission.

### 6.3 Holding the municipal weights fixed

We can isolate the effect of municipal representation without assuming that any individual unit persisted from 2004 or 2008. We freeze the municipal distribution of votes in the 182 matches at its 2012 values, including zero weights for absent municipalities. We then compute the PIP share implied by that distribution using the full ordinary municipal shares in each election. In 2004 and 2008 the resulting errors are −0.40 and −0.28 points. In 2012 and 2016 they remain close to those values. They reach −2.72 in 2020 and −4.99 in 2024.

@fixed

The fixed and election-specific weights give similar aggregate discrepancies. Both draw on the same selected places and the same municipal returns, so their agreement provides little independent evidence about selection. Fixing the weights answers a narrower historical question. Even if we discard every early unit link, the later panel’s municipal distribution alone would have become increasingly consequential as voting patterns diverged.

The fixed-weight calculation for the historical pair yields an excess of 0.43 points in 2004 and 5.17 in 2024. The estimated twenty-year decline would therefore be understated by 4.74 points with this weighting alone. It cannot establish where particular households lived or whether particular units persisted. The corresponding 2012 weights of the 51 candidates alone imply a pair excess of 0.49 points in 2004 and 4.14 in 2024, or a 3.65-point distortion in change.

The total variation distance between panel and full municipal vote weights in the larger panel is 0.507 in 2012 and 0.518 in 2024. Over the same period the range of municipal PIP shares grows from 3.17 to 34.06 points. The bound on the municipal composition error consequently rises from 1.61 to 17.63 points. Actual composition errors are −0.40 and −4.98. The error as a fraction of its bound changes from approximately one quarter to just over one quarter in magnitude. The expanding range of political outcomes helps explain how a relatively constant imbalance acquires much larger consequences.

## 7. Can demographic adjustment recover the electorate?

### 7.1 What the geographic screen selects

The selected units differ from their neighbors on several measured characteristics. In 2024 the average selected unit has a bachelor’s attainment rate of 21.17%, compared with 26.54% among unmatched units. The selected mean poverty rate is 50.03%, almost six points higher. Homeownership is higher too. The coexistence of these differences makes a one-dimensional account of the omitted electorate inadequate.

@balance

The educational imbalance predates the large divergence in PIP vote shares. In 2012 the corresponding attainment means are 15.21% and 20.04%. The standardized difference is −0.48, compared with −0.45 in 2024. A broadly similar educational disparity can matter differently when the association between education and political support changes. This observation motivates the calibration exercise. It cannot, on its own, identify education as the mechanism responsible for the changing vote discrepancy.

The unit-size difference is also substantial. In 2024 an average selected unit has 1,191 registered electors, against 1,597 elsewhere. A small unit counts just as much as a large one in the demographic means reported here. Pooled candidate shares give larger voting populations greater influence. Calibration begins with this latter distribution. The same observations therefore answer two related questions, about typical places and about where votes are cast.

### 7.2 Balance at a price

Annual calibration reduces the 2024 PIP discrepancy from −6.29 to −2.30 points. The PNP discrepancy falls from +2.67 to +0.65 and the PPD discrepancy from +3.50 to +1.37. The improvement extends across these three lines in that election. It is possible to improve an electoral estimate materially using only information on geographic units and their populations.

@weights

The residuals are consequential. The weighted 2024 PIP estimate is 32.16%. A study that presented demographic balance as sufficient evidence of representativeness would miss more than two percentage points of observed support. Exactly fitting the six specified means leaves the joint distribution, nonlinearities and unmeasured local features unconstrained. Moreover, the 27 municipalities with no observations receive no direct representation under any set of weights on the 182 matches.

The weights themselves become concentrated. The effective count under annual calibration declines from 79.87 in 2012 to 60.93 in 2024. The largest 2024 unit weight is 5.08%, more than nine times an equal unit weight. A small number of local returns can thus matter substantially to the adjusted estimate. Dependence within municipalities supplies another reason to avoid interpreting the concentration measure as a count of independent observations. The starting effective count was already 133.85 units. Summing weights by municipality before taking the reciprocal sum of squares gives 30.42 effective municipalities before calibration and 19.07 after it. Capping weights at 2% before renormalizing raises the effective counts to 75.65 and 21.87 but increases the absolute error to 3.42 points and leaves a maximum imbalance of 0.14 standard deviations. These are measures of concentration (Kish 1992), with no allowance for correlated outcomes.

@calibration

The earlier multipliers yield a smaller absolute PIP error in 2024 than the contemporaneous fit, −1.61 compared with −2.30. For the PPD the corresponding errors are +1.41 and +1.37, reversing that ranking. The older multipliers also produce a slightly lower effective count of 59.73 for 2024. Because the election outcomes are already known and the panel was selected with later maps, it would be easy to overstate the predictive significance of this comparison. It demonstrates that better balance on the latest set of margins does not ensure the smallest error for every outcome.

There is a useful failure case even within the starting year. The raw 2012 PPD discrepancy against the complete-data target is just +0.03 points. Calibration increases it to +0.33. An analyst selecting the adjustment rule from performance on that one outcome might reject an approach that substantially reduces the later PIP discrepancy. Evaluating several party lines and several elections exposes this dependence on the choice of validation target.

On the same 2024 target of 1,291 ordinary units, the companion multilevel regression and poststratification exercise (Voto PR, MRP methods and results, revision 1.2, research/mrp.html) estimates 32.55% against 32.16% from calibration and 34.46% observed. The multilevel interval ends at 34.33%. Only two of six aggregate intervals cover their targets across parties and elections. Paper 3, section 8.1, distinguishes this observable validation from the problem of recovering hidden voter groups.

### 7.3 A different answer for the education gradient

In the 2024 complete ordinary-unit regression, a five-point increase in attainment is associated with 2.32 additional points of PIP share, holding the other measured neighborhood characteristics fixed. In the panel the estimate is 2.72. The difference is +0.40 points, with a paired municipal resampling interval running from −0.46 to +1.26. In contrast, the raw discrepancy in the PIP level is large and negative.

@slopes

The 2020 coefficient comparison is less reassuring. The PIP education coefficient among selected units is 0.74 against 1.29 in the complete benchmark. The difference is −0.55 and the central resampling range lies below zero. This is one of several exploratory contrasts. We use it to identify a specification that deserves scrutiny, with no familywise claim across elections or parties. The sign of the coefficient error reverses by 2024 even though both elections exhibit a negative discrepancy in aggregate PIP support.

A regression with an intercept fits the sample mean at the sample covariate means. An imbalance in covariates can move those means without proportionately moving a slope. Conversely, selecting places with a different conditional relationship can change an estimated slope even when the outcome mean is accurate. Here the regression uses equal units while the pooled share uses votes, so the two results also reflect different weighting. A comparison of these quantities is a test of how far a conclusion travels across research questions. It is not a decomposition of the vote discrepancy into an education effect. On a ten-point scale the adjusted 2024 full-sample coefficient is 4.64. Paper 3, section 5.1, reports 5.97 using vote weights, an unadjusted regression, an adult denominator including ages 18–24 and a positive-cell screen. Changing all those ingredients together precludes attributing the difference to any one of them.

### 7.4 What would a population crosswalk lose locally?

We can measure the cost of allocating votes to smaller areas in a setting where we know the answers. For each election, we set aside the ordinary-unit counts after summing them by three-digit precinct code. We then distribute each precinct’s valid votes and PIP votes among its units in proportion to estimated residents aged 25 and older, the denominator of the education measure. The exercise uses only units with a positive valid count and an education estimate. This excludes 61 units in 2012, 50 in 2016, one with zero votes in 2020 and none in 2024. We aggregate and redistribute exactly the same set of votes in each year.

@interpolation

Every precinct total is preserved. In 2024, however, reconciling the estimated PIP counts to their observed locations would require moving 10.97% of those votes between units. For valid votes the corresponding fraction is 7.12%. These distances equal half the sum of absolute count errors divided by the corresponding total. They measure misallocation of estimated counts, without implying that any particular ballot moved.

When both counts use the same weights, the predicted PIP share is the precinct share in every receiving unit. The loss of within-precinct variation is therefore mechanical. The size of the loss depends on actual electoral geography. In 2024 the vote-weighted mean absolute share error is 5.26 points. For each five-point increase in educational attainment, the descriptive slope falls from 2.73 to 1.50 points. We use the same observed valid-vote weights and a single predictor with an intercept on both sides. The adjusted regressions in Section 7.3 give equal weight to each unit.

This benchmark quantifies the loss from one coarse allocation rule on known destinations. A boundary change that divides only part of a source unit may preserve more variation. The experiment cannot measure the error of an actual historical overlay without verified boundaries. It also explains why perfect aggregate agreement alone would tell us little about local accuracy.

## 8. Challenges to the interpretation

### 8.1 A threshold chosen by the investigator

The 98% rule is a research convention. We vary the added 2000–2010 conditions while holding fixed the original four-election matches. At 90%, 95%, 98% and 99%, the intermediate panels contain 95, 86, 63 and 52 units. Their respective PIP discrepancies in 2024 are −5.95, −6.91, −6.27 and −6.26 points. The sequence is nonmonotonic. A rule that admits fewer units can improve geographic comparability while leaving the aggregate error almost unchanged.

That comparison holds the original selection fixed. We also rerun the original four-election screen. Each threshold applies simultaneously to 2010–2020 area and reciprocal population overlap, containment in the precinct, the local check where available, 2020 population overlap on both historical and contemporary maps, the reciprocal 2020–2024 link and the direct 2010–2024 population and area tests. Listing, municipality and label checks stay fixed. We rebuild endpoint links before applying the direct tests. At 98% this reproduces every original key.

@sweep

The 2024 gap is highly sensitive to the initial screen. Relaxation increases coverage and reduces the shortfall in this range. The table does not establish that the additional links are valid. At the strictest setting just nine municipalities contribute, so the large discrepancy describes a very small electorate.

Removing the two candidates flagged by registration changes leaves a 2024 PIP discrepancy of −5.97 points and an excess of 5.75 points for the historical pair. The corresponding early pair excess is 0.73 points in 2004. This comparison reduces concern that one or two large registration shifts drive the historical result. It offers little protection against a persistent coding error shared by units of similar size.

How much of the result depends on identifying any particular early unit? We discard all early links for the 51 candidates, retaining only the number of places selected in each of their 31 municipalities. Within each municipality we allow any subset of that size among ordinary units. We keep the 2024 selection fixed. This asks what errors in linking whole units could do even if every early code were wrong.

To find the largest feasible share, take a trial share r and rank each unit by its candidate votes minus r times its valid votes. Select the highest scores up to each municipal count. The pooled score changes sign at the maximum attainable share. We iterate using the selected vote ratio until it stops changing. Reversing the ranking gives the minimum. This permits the denominator to change with the selected units. The endpoints are attainable separately for each outcome.

@linksensitivity

For the historical pair the linked estimate understates the 2004–24 decline by 5.17 points. The smallest understatement across the alternative assignments is 3.94 points. Thus, even complete uncertainty about early unit identities within these municipal counts leaves the direction unchanged. These bounds depend on those counts and on the later selection. They do not identify the original boundaries or cover arbitrary changes in how split units were drawn. The actual overlay error would require verified election-day maps.

### 8.2 A changing geography of special ballots

A second challenge concerns which ballots enter ordinary units. The increase in separately reported votes around 2020 coincides with the widening discrepancy. If the shift to special reporting differed across territories and parties, ordinary returns could change unevenly even with little change in total local support. Because the comparison uses the same ordinary denominator on both sides, a common mechanical change in scale cancels. A geographically uneven compositional change need not cancel.

The special-unit share in 2024 was 16.75% in precincts containing a match and 16.08% elsewhere. The corresponding PIP shares of special votes were 11.15% and 13.05%. Special ballots lack reliable residential assignments below the precinct. At municipal scale, however, we can rerun the fixed-weight comparison on all channels. The PIP discrepancies from 2004 through 2024 are −0.40, −0.28, −0.39, −0.34, −2.61 and −4.91 points. The pair excess moves from 0.43 to 5.16 points. The municipal distortion survives this denominator change.

### 8.3 Measurement and historical uncertainty

The map for the latest election is itself a reconstruction from 114 third-party ArcGIS views. The project uses it as a 2024 proxy. Its exact election-day vintage is unconfirmed. The 2020 comparison uses the corrected territorial file in the returns archive. The 2016 precinct check constrains location inside a larger area, and the local Canóvanas evidence covers only a fraction of Puerto Rico. Agreement among these sources improves the geographic case while leaving administrative uncertainty.

We recompute the three islandwide area comparisons in the four-election sweep in Puerto Rico State Plane coordinates (EPSG 32161). Counts and gaps agree at all six thresholds. The local Canóvanas score stays fixed. This comparison leaves point-based population assignments, the early bridge and source boundary errors untested.

Survey measures introduce another layer of uncertainty. Five-year averages smooth changing local conditions, and block-group estimates carry sampling error that is not propagated through the calibration or regressions. The early-year coverage of the demographic linkage is incomplete. A sensitivity exercise using alternative population surfaces and survey replicate estimates would address questions that the present municipal resampling cannot answer. These limitations apply to the adjusted results. The unadjusted vote discrepancies require no allocation of survey characteristics.

### 8.4 What the exercise can establish

There are two ways to challenge the finding that percentage-point error increased. One could challenge which units really persisted. The direct screen, alternative thresholds and registration comparisons address parts of that concern. More decisively, the fixed municipal exercise eliminates dependence on the early unit links for its narrower claim. One could also challenge whether persistence should be the goal. For a study explicitly about stable places, selective coverage is a feature of the population definition. The error arises when the corresponding estimates are used to describe a different electorate.

These qualifications suggest a reporting practice for researchers working with uneven historical archives. Publish the inclusion rule and a list of native identifiers. Benchmark every outcome for which complete annual totals exist. Separate the consequences of missing jurisdictions from unequal weights among those retained. Then state which conclusions would survive if historical linkage were trusted only at a larger geographic scale. In this case the last step preserves a substantive result that a debate over individual polygons might otherwise obscure.

## 9. Conclusion

A panel can remain about one fifth below the ordinary PIP share while its point error grows more than tenfold. Growth in the party’s base explains much of the increase in points. Even on the log-odds scale the gap was about a quarter larger in magnitude in 2024 than in 2012. The degree of underrepresentation depends on how aggressively places are screened. Six-election candidates understate the historical pair’s ordinary-unit decline by 5.17 points, conditional on the early attachments. With the same municipal counts, every possible assignment of early units understates that decline.

An analyst with no early neighborhood maps could still recover the central geographic insight. Giving the municipalities their observed election-specific shares and a fixed distribution of weights from the later panel produces a much larger discrepancy at the end of the period. Places that once voted similarly enough for unequal representation to matter little came to differ sharply in their support for the available candidates.

Demographic weighting improves the 2024 estimates, yet balance on the selected characteristics leaves visible errors and concentrates influence. The education regressions tell a more variable story across elections. The appropriate unit of validation is therefore a particular estimate, for a particular period and target population. Where complete returns survive, researchers can make that validation part of the evidence they publish alongside the map.

## References

Deville, Jean-Claude, and Carl-Erik Särndal. 1992. Calibration estimators in survey sampling. Journal of the American Statistical Association 87, 376–382. doi.org/10.1080/01621459.1992.10475217

Elliott, Michael R., and Richard Valliant. 2017. Inference for nonprobability samples. Statistical Science 32, 249–264. doi.org/10.1214/16-STS598

Fitzgerald, John, Peter Gottschalk and Robert Moffitt. 1998. An analysis of sample attrition in panel data. Journal of Human Resources 33, 251–299.

Fotheringham, A. S., and D. W. S. Wong. 1991. The modifiable areal unit problem in multivariate statistical analysis. Environment and Planning A 23, 1025–1044. doi.org/10.1068/a231025

Gelman, Andrew. 2007. Struggles with survey weighting and regression modeling. Statistical Science 22, 153–164. doi.org/10.1214/088342306000000691

Goodchild, M. F., and N. S. Lam. 1980. Areal interpolation. A variant of the traditional spatial problem. Geo-Processing 1, 297–312.

Gotway, C. A., and L. J. Young. 2002. Combining incompatible spatial data. Journal of the American Statistical Association 97, 632–648. doi.org/10.1198/016214502760047140

Hainmueller, Jens. 2012. Entropy balancing for causal effects. A multivariate reweighting method to produce balanced samples in observational studies. Political Analysis 20, 25–46. doi.org/10.1093/pan/mpr025

Kish, Leslie. 1965. Survey Sampling. New York, Wiley.

Kish, Leslie. 1992. Weighting for unequal Pi. Journal of Official Statistics 8, 183–200.

Logan, John R., Zengwang Xu, and Brian J. Stults. 2014. Interpolating U.S. decennial census tract data from as early as 1970 to 2010. A longitudinal tract database. The Professional Geographer 66, 412–420. doi.org/10.1080/00330124.2014.905156

Meng, Xiao-Li. 2018. Statistical paradises and paradoxes in big data (I). Law of large populations, big data paradox, and the 2016 US presidential election. Annals of Applied Statistics 12, 685–726. doi.org/10.1214/18-AOAS1161SF

Movimiento Victoria Ciudadana. 2024. Objetivos programáticos en conjunto de la Alianza de País. September 18. www.mvc.pr/objetivos_program_ticos_en_conjunto_de_la_alianza_de_pa_s

Openshaw, Stan. 1984. The Modifiable Areal Unit Problem. Concepts and Techniques in Modern Geography 38. Norwich, Geo Books.

Robinson, W. S. 1950. Ecological correlations and the behavior of individuals. American Sociological Review 15, 351–357. doi.org/10.2307/2087176

Vélez Méndez, J. E. 2021. El efecto a largo plazo del sistema de mayoría. Revista Mexicana de Estudios Electorales 5(26), 135–181. doi.org/10.54505/rmee.v5i26.338

Vézina, Valérie. 2014. The role of the political system in shaping island nationalism. A case-study examination of Puerto Rico and Newfoundland. Island Studies Journal 9, 103–122. doi.org/10.24043/isj.296

Voto PR. Working paper 01, revision 1.2.1. Electoral concentration and displacement in Puerto Rico from 2004 to 2024. Research companion, research/paper.html.

Voto PR. Working paper 03, revision 1.2.1. From Places to Voters? Education and the Limits of Electoral Inference in Puerto Rico. Research companion, research/paper3/index.html.

## Data and replication

The accompanying archive contains the early and later return extracts, reference and native identifiers, Census overlap statistics, tabulation code, figure code and a manifest of source URLs and checksums. The statistical analysis runs offline from these extracts. The geographic refresh retrieves Census files and uses a frozen extract of the 182 ArcGIS endpoint geometries. Updating the latter depends on service availability and the vintage of the views. These two operations have different reproducibility requirements.

Election counts come from Elecciones en Puerto Rico, datos/2004 through datos/2024, and CEE general election records. The CEE comparison uses Informe Estadístico de las Elecciones Generales 2024, PDF page 273. The special-unit definitions and early discrepancies are detailed in the Voto PR Paper 1 reporting-unit audit.

The Census inputs are the U.S. Census Bureau’s 2010 TIGER/Line Voting District files for the 2000 and 2010 vintages, the 2010 Census redistricting file for Puerto Rico (Public Law 94-171), and the Puerto Rico Community Survey five-year summary files used by the selection audit. The code records the geographic filters separately from the observed votes. The appendix to the replication archive identifies the MGGG precinct source, election archive, ArcGIS layer example and native table fields.

No individual voter records enter the analysis. The results describe counts and estimated characteristics of areas. The manuscript is a working draft and has not undergone independent peer review.
