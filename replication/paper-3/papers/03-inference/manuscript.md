# From Places to Voters? Education and the Limits of Electoral Inference in Puerto Rico

VOTO PR   /   WORKING PAPER 03   •   RESEARCH REVISION 1.2.1

Abstract. In Puerto Rico’s 2024 gubernatorial election, Juan Dalmau’s vote share rose by 5.97 points per ten-point increase in the share of adults with university degrees across 1,285 ordinary electoral units. Did graduates themselves support him more? If ballots mirrored adult residence and neighbors voted alike, residential sorting alone would produce a pooled graduate advantage of 4.97 points. Local differences capped at 5.42 points could erase it. Two Bayesian models miss the steep gradient between municipalities while reproducing the shallower gradient within them. Adding municipal education to both models brings the observed overall gradient inside both predictive intervals. The estimated graduate gaps remain sharply opposed at −29.34 and +45.91 points. In simulations the original contextual model more often reproduces the disagreement, yet its 95% intervals cover the known gap in only 81 of 100 elections generated from that model. Even when both models reproduce average vote shares across education deciles, they reach opposite conclusions about how graduates voted.

Keywords   •   Ecological inference, Puerto Rico, education, partial identification, electoral geography, survey measurement

## 1. What can an electoral map tell us?

A map of Puerto Rico’s 2024 gubernatorial election invites a question about individual voters. Across the ordinary electoral units studied here, a ten-percentage-point increase in the estimated share of adults with a bachelor’s degree corresponds to almost six additional percentage points of support for Juan Dalmau. An analyst looking at the map might reasonably ask how much more likely graduates were to vote for him than nongraduates. The returns contain a precise answer to the geographic question and leave considerable room for disagreement about the voter question.

The difficulty is concrete. A single unit can report its entire candidate tally while a census table tells us how many residents hold a degree. Neither source links the two records. A graduate who lives in a place where Dalmau is popular can have a higher probability of voting for him in an islandwide comparison even if degree holders and other voters behave identically within that place. And if support differs inside the unit, the difference can reinforce the geographic pattern or run against it.

This paper asks how large the hidden differences would have to be for competing political accounts to fit the same map. We begin with a benchmark that gives both education groups the observed vote distribution in each unit. We then calculate how far the local groups must depart from each other to produce a proposed difference across the island. Because gaining support for one candidate means losing support somewhere else, we impose the restrictions for all ballot choices together. The exercise produces a threshold in percentage points that can be compared with a substantive argument about voting behavior.

The 2024 results make the stakes unusually clear. One Bayesian analysis estimates a graduate advantage of 46.36 points for Dalmau. Another, using the same units and votes, estimates a disadvantage of 29.48 points. Both yield narrow conditional intervals. The crucial difference is whether local educational composition may predict the baseline support shared by both groups. Neither estimate is directly tested by the precision with which the model reproduces the observed counts. Both models do so by construction.

We test two implications with aggregate data. First, can simulated elections recover the geographic gradient? The original models miss its steepest part, the association across municipalities. Both recover the overall gradient once we allow support in both education groups to vary with municipal education. Their individual estimates still point in opposite directions. Second, can the original models reproduce the disagreement itself? The contextual model does so much more often, but its intervals understate the error in recovering simulated gaps. These tests separate the ability to describe places from the ability to identify which voters supported Dalmau.

Published survey tables provide an independent type of evidence. In the final AtlasIntel pre-election survey, respondents in the higher-education category reported more support for Dalmau than respondents with primary or secondary schooling. The difference was 15 points. The boundary between these categories does not correspond neatly to completion of a bachelor’s degree, and the survey recorded intentions. Taking that measurement problem seriously changes the amount of individual sorting needed to reconcile the poll and the returns.

We make three contributions. The first is an empirical account of how the education gradient across Puerto Rican places changed between 2012 and 2024. The second is an audit of claims about voters that reports the smallest local contrasts they require. The third is a test of whether models fitted to the returns can reproduce both the geographic gradient and the disagreement between estimates. The central distinction is between an association we can observe, a set of allocations consistent with it and a claim about which allocation occurred.

## 2. Political geography and the missing table

### 2.1 Education in a changing contest

The Partido Nuevo Progresista (PNP) and Partido Popular Democrático (PPD) long occupied the leading positions in Puerto Rican gubernatorial contests. By 2024 Dalmau, the candidate on the Partido Independentista Puertorriqueño (PIP) line, finished ahead of the PPD candidate. A comparison of returns over time has to account for changes in the political offer as well as changes in the composition of places.

Puerto Rico’s relationship with the United States gives constitutional status a distinctive place in party competition. Vézina (2014) situates the expression of nationalism within the institutional organization of the party system. An education gradient in support for a particular candidate need not carry the same meaning as an education gradient in support for independence. A voter choosing a gubernatorial candidate can assess administration, policy, coalition strategy and the alternatives on the ballot alongside status.

In 2024 the PIP candidacy also represented the alliance with Movimiento Victoria Ciudadana. The joint program announced by MVC identifies Dalmau as the gubernatorial candidate (Movimiento Victoria Ciudadana 2024). In 2020 voters could choose separate PIP and MVC candidates for governor. The apparent growth of an education gradient on the PIP line can therefore reflect a change in which political constituencies had reason to support that candidacy. Throughout the paper, PIP refers to the gubernatorial ballot line at each election. The current candidate’s name is used for the 2024 analysis.

Several processes could produce the same pattern on a map. Graduates might differ in preferences from their immediate neighbors. Places with more graduates might also differ in the opportunities for campaign organization or in the prospects facing younger residents. Migration can change who lives in those places. The empirical design does not assign a causal effect to schooling or distinguish these mechanisms. Its purpose is to show how much of the pattern would still be present if one of them, a local difference between education groups, were removed.

### 2.2 What ecological inference adds

Robinson (1950) showed how sharply correlations across areas can differ from relationships among individuals. The enduring question is how much useful information survives aggregation. Goodman (1953) explained how ecological regression can recover group behavior under restrictions on the relationship between composition and group-specific rates. Duncan and Davis (1953) instead asked what the observed margins alone allow. Their approaches suggest different reporting obligations. A fitted model needs a defense of its restrictions. An arithmetic bound needs a clear account of which margins are known.

King (1997) brought the geometry of the missing table into a statistical treatment of variation across places. Wakefield (2004) develops the implications of alternative probability models for ecological inference. In a multiparty setting, the missing entries are additionally linked across choices. The analysis of larger tables by Rosen et al. (2001) illustrates the importance of treating these shares as a common allocation problem. A collection of separate binary models could assign a group more than all its ballots if their fitted shares were combined without constraints.

The equal-preference benchmark is the neighborhood model of Freedman et al. (1991), whose voting-rights example likewise produced conflicting conclusions. Firebaugh (1978) and Achen and Shively (1995) show why composition effects matter. Our thresholds belong to the partial-identification approach of Cross and Manski (2002) and Cho and Manski (2008). Jiang et al. (2020) bound contextual relationships under linear restrictions. Here we cap local group differences directly and compare four simultaneous choices. Greiner and Quinn (2010) combine exit polls and ecological data. Our pre-election cross-tabs support a weaker comparison because neither the education category nor the voting population aligns exactly.

The Puerto Rican application has an additional complication. Even the number of ballots cast by graduates is unknown. The proxy is a count of residents, assembled from a different period. The arithmetic restrictions in this paper consequently describe what is possible under specified assumptions about participation and residence. An independent record of group turnout would improve the margins. It would still leave the allocation of candidate votes within each group unresolved.

### 2.3 Three questions with different evidence

The first question concerns places. In areas with a higher concentration of university graduates, how much higher is a candidate’s share? Both quantities are available at the geographic level, subject to uncertainty in the demographic estimates. This relationship can be calculated and checked against observed returns.

The second concerns the pooled difference between two groups of voters, regardless of location. The target is a difference in proportions. Each group contributes its own geographic distribution to that comparison. It is the quantity most closely related to an islandwide survey cross-tabulation if both instruments measure the same education categories, population and decision.

The third concerns differences between neighbors. It asks whether the two groups vote differently within a common electoral unit. Such a quantity requires an explicit way of averaging across units. Weighting local contrasts by the number of ballots gives one answer. Weighting them by the extent to which both groups are represented gives another. We use the weights that connect local contrasts to the pooled gap. None of these quantities describes what a voter would have done after receiving a different education.

## 3. Sources, geography and the voting population

### 3.1 Three sets of returns

The returns cover the gubernatorial elections of 2012, 2016, 2020 and 2024. They come from Elecciones en Puerto Rico and the Comisión Estatal de Elecciones through the Voto PR archive. The response has four mutually exclusive categories. PIP, PNP and PPD retain their named candidates. Other collects the remaining valid choices, including write-ins. This last category changes composition across years. Blank and invalid ballots do not enter the denominator.

The all-channel municipal series covers 78 municipalities and includes 1,276,107 valid votes in 2024. It is the appropriate aggregate benchmark when comparing the survey’s islandwide figures with the election. The unit analysis requires a residential geography. It excludes separately reported administrative categories, whose ballots cannot reliably be assigned to residential units. The 1,291 ordinary units contain 1,065,658 valid votes in 2024.

For a common comparison with the log-ratio models, we retain records with positive counts in each of the four categories and a defined graduate fraction strictly between zero and one. The 2024 analysis retains 1,285 units and 1,065,210 votes. The six exclusions within ordinary units remove 448 votes. The much larger change of denominator comes from the reporting categories. Dalmau’s share is 30.73% of all valid votes and 34.47% of votes in the retained ordinary units. A model that exactly recovers one proportion need not recover the other.

We construct a third series by aggregating only the eligible ordinary votes to their 78 municipalities. We sum the estimated graduate ballots and the observed choice counts before recalculating fractions. The resulting comparison changes geographic resolution while keeping constant the votes, the choice totals and the estimated total ballots of each group. An independent calculation using municipal census proportions would change two things at once.

@sample

Voto PR working papers, revision 1.2.1. Paper 1, Electoral concentration and displacement in Puerto Rico, follows municipal ranks. Paper 2, Who Gets Left Off the Map?, tests the selection of places. Paper 3, From Places to Voters?, asks what those places reveal about individuals. Each uses the gubernatorial vote, including valid residual choices and excluding blank and invalid ballots.

@ledger

All includes every reporting unit. Ord includes codes below 70. Special is the percentage of all valid votes reported in higher codes, which combine several procedures. Elig retains ordinary units with positive counts in all four choice groups and an interior estimated graduate share. Code follows 182 reconstructed units across 2012–2024, extended by code alone before 2012. Direct uses 51 six-election candidates in 31 municipalities. The 182 units span 51 municipalities. In 2024, 180 pass the additional eligibility test.

The PIP column follows the ballot line. Juan Dalmau ran on that line alone in 2024. MVC endorsed him and fielded Javier Córdova Iturregui as a nominal candidate. His 1,522 votes remain separate, included in Other in Paper 3. Paper 1 uses municipal degree attainment at ages 25 and up, Paper 2 allocates that measure to units, and Paper 3 adds estimated graduates aged 18–24 to model adults aged 18 and up.

Paper 1, Tables 4–5, shows why this matters. In 2024 the PNP and PPD together took 84.73% in special codes and 58.31% in ordinary units. Counting only ordinary units changes the number of municipalities with falling historical share and rising top-two concentration from 29 to 38.

### 3.2 Estimating educational composition

The Puerto Rico Community Survey five-year files ending in 2011, 2015, 2019 and 2023 supply the demographic measures. The municipal extraction uses B15001 to count adults aged 18 or older with a bachelor’s or graduate degree. This choice includes young adults who could vote. It differs from the standard educational attainment measure for residents aged 25 and older used in the companion analysis of places.

At the finer scale we use block-group adult counts from B01001 and degree counts among adults aged at least 25 from B15002 in the first period and B15003 thereafter. The smaller-area files used here do not give the required breakdown among those aged 18 to 24. We multiply the estimated number in that age group by the municipality’s age-specific degree rate and add the result to the older degree count. A sensitivity calculation assigns all residents under 25 to the comparison group while retaining their ballots.

The geographic allocation uses Census block internal points and adult population weights within block groups. The first two elections use 2010 voting districts as proxies. The 2020 analysis uses the territorial map archived with those results, and the latest analysis uses public ArcGIS polygons whose election-day vintage remains uncertain. The allocation uses 2010 blocks for the first three elections and 2020 blocks for the last. Because the map and the survey population can both be approximate, we treat the earlier unit comparisons as exploratory.

The unit series is a sequence of cross-sections. Requiring the same polygons to persist would change the population being described. The companion study of selection finds that the 182 reconstructed four-election units underrepresent Dalmau’s ordinary vote in 2024 by 6.29 points. Here only 180 of those units satisfy the education model’s eligibility conditions. We use that restricted set as a sensitivity analysis and retain the broad annual cross-sections for the principal calculations.

### 3.3 From residents to ballots

Write f for the graduate fraction of adult residents in an area. The reference calculation sets the fraction x of valid votes cast by graduates equal to f. To vary the assumption we give graduates a relative rate r of contributing a valid ballot and set x = rf / (1 − f + rf). We examine r equal to 0.75, 1 and 1.25. These scenarios allow the groups to differ in representation. They do not supply a complete turnout model.

Differences in citizenship, eligibility, registration, mobility and voting method could all affect x. The rate might vary across places as well as groups. Eleven eligible units in the latest analysis have more valid votes than the estimated number of adult residents. That conflict is possible when counts and geographic crosswalks come from different sources. We repeat the fitted comparison without those units. The reference calculations use continuous shares. They do not attempt to assign fractional people to a voter file.

The earlier elections of 2004 and 2008 enter the first two papers through archived returns. They lack the corresponding sequence of comparable pre-election five-year survey inputs used here. Carrying the education distribution backward would supply by assumption part of the political change the paper seeks to understand. We therefore restrict this study to the later four elections.

## 4. How large must hidden differences be?

### 4.1 Separating residential sorting from local differences

Let i denote an area and j a ballot choice. Let wᵢ be the area’s fraction of all included votes, xᵢ the assumed graduate fraction among its ballots and yᵢⱼ the observed choice share. The unknown support rates among graduates and other voters are Aᵢⱼ and Bᵢⱼ. Write dᵢⱼ for their difference. Both groups’ distributions must sum to one. The observed mixture fixes their levels once a local contrast has been chosen.

Aᵢⱼ = yᵢⱼ + (1 − xᵢ)dᵢⱼ       and       Bᵢⱼ = yᵢⱼ − xᵢdᵢⱼ.

Let X = Σᵢ wᵢxᵢ. The pooled difference Dⱼ subtracts the choice share among all nongraduate voters from that among all graduate voters. Substituting the two expressions and collecting terms yields an exact identity, with fractions converted to percentage points only after calculation.

Dⱼ = Sⱼ + Σᵢ aᵢdᵢⱼ.

Sⱼ = Σᵢ wᵢ(xᵢ − X)yᵢⱼ / [X(1 − X)].

aᵢ = wᵢxᵢ(1 − xᵢ) / [X(1 − X)].

The first term is the gap if the groups vote identically inside each area. We call it the residential sorting component. The label refers to the geographic distribution of the two groups. It does not imply intentional residential choice. The second term measures departures from this benchmark. A large area in which nearly everyone belongs to one group supplies relatively little leverage for a local comparison. A similarly large area where the two groups are equally numerous supplies more.

The weights aᵢ sum to one minus the vote-weighted variance of x divided by X(1 − X). Consequently the geographic regression slope times this normalized variance equals S. A positive slope across units gives a positive sorting component. A positive pooled voter gap follows only if the weighted local differences do not offset it. The identity also explains why the same electorate can give different sorting components at different resolutions. Pooling nearby units absorbs part of their geographic variation into a larger area’s internal contrast.

### 4.2 From feasible ranges to a tipping point

For one choice, both A and B must lie between zero and one. Suppressing the subscripts, the lowest possible d is the negative of the smaller of y/(1 − x) and (1 − y)/x. The highest is the smaller of (1 − y)/(1 − x) and y/x. These restrictions reproduce the familiar accounting bounds for a two-by-two table. The remaining choices can be combined into a single complement when considering a single candidate.

Suppose a researcher is willing to assume that no local support difference for that candidate exceeds c in absolute value. Intersect each feasible interval with [−c, c]. Because every aᵢ is positive, the lowest attainable pooled gap uses every lower endpoint and the highest uses every upper endpoint. These endpoints are sharp for the single choice. When a candidate is allocated to the groups, the remaining ballots can be divided proportionally among the other choices to preserve their observed totals.

We define the tipping point as the smallest c for which this pooled interval contains zero. If all local probability limits are slack, it equals the absolute sorting component divided by the sum of the aᵢ. In the general case we solve for the first crossing of the relevant endpoint. The tipping point measures the size of a restriction sufficient to preserve a sign. It supplies no probability that the restriction holds.

### 4.3 Requiring all four choices to agree

A survey supplies a vector of gaps. Preserving only one entry might require implausible reallocations among the remaining choices. We therefore solve a second problem. For a specified vector T of four pooled gaps, minimize the maximum absolute local difference over every area and choice. Require the local differences to sum to zero within each area, keep them within their probability limits and impose Σᵢ aᵢdᵢⱼ = Tⱼ − Sⱼ for each choice. These are linear restrictions after adding one variable for the common ceiling.

The minimum is a lower bound on the largest local contrast required by that account. For example, a minimum of 13 points means every allocation reproducing the target must have at least one group contrast that large. It also means there exists an allocation that achieves the target without any larger contrast. The solution is generally not unique. The minimum says nothing about how many areas experience the maximum or the educational preferences of a particular neighborhood.

We verify the optimum using a separate inequality. For any subset of choices, the total local difference over that subset cannot exceed either the sum of its upper limits or the negative sum of the complementary lower limits. The tighter restriction applies in each area. Multiply by aᵢ and sum across areas. A proposed target exceeding this limit is impossible. For four choices there are fourteen nonempty proper subsets. At each reported optimum the program verifies a feasible allocation and checks that reducing the ceiling by 0.001 percentage point violates at least one subset inequality. This provides an independent numerical check on the claimed minimum without interpreting the fitted local allocations as estimates.

The triangle inequality immediately gives a lower bound. Let T be a proposed vector of pooled differences. Any common cap must reach maxⱼ |Tⱼ − Sⱼ| / Σᵢ aᵢ. For a single positive sorting component the zero target therefore requires Sⱼ / Σᵢ aᵢ. If the constant local contrasts (Tⱼ − Sⱼ) / Σᵢ aᵢ obey every local probability bound, they sum to zero and attain the lower bound. Where they fail, the linear program redistributes differences across places subject to the observed counts.

## 5. The observed geography of educational attainment

### 5.1 The association on two scales

The association across electoral units is positive in all four elections. We estimate a descriptive line with an intercept, weighting by valid votes. In 2012, a ten-point difference in the local degree fraction corresponds to 0.56 additional points on the PIP line. In 2016 the estimate is 0.45. It rises to 3.53 in 2020 and 5.97 in 2024. The last two elections stand apart from the first two even though the earlier geography is less secure.

@scatter

The latest relationship changes with geographic scale. When the same votes and estimated graduate counts are pooled into municipalities, the fitted slope rises to 8.56 points per ten points of attainment. With all voting channels and municipal demographics it rises to 9.58. The first increase is entirely a consequence of changing the grouping. The second also changes the electorate and the way education is measured. A municipal regression would give a stronger impression of educational differentiation than the unit regression even before any claims about voters.

With the same vote weights, regressing the log odds of the local PIP share on composition gives odds multipliers of 1.26, 1.24, 1.31 and 1.31 per ten points. These are ratios of fitted local odds. The increase on the percentage-point scale partly reflects a higher starting share. The last two odds gradients are virtually equal.

The 2024 unit slopes on the PNP and PPD lines are −2.81 and −2.73 points for the same ten-point difference. The slope for the remaining valid choices is −0.43. Because shares sum to one and the regressions use the same weights, their slopes sum to zero apart from rounding. The map describes a reallocation of relative support across the field. It does not trace transfers of voters from one party to another.

### 5.2 What equal local preferences would look like

In the 2024 ordinary-unit sample, the reference allocation assigns 27.28% of valid votes to graduates. Assigning each education group the same vote distribution inside every unit gives a pooled Dalmau advantage of 4.97 points among graduates. The corresponding PNP and PPD contrasts are −2.34 and −2.27. A researcher observing only the pooled group totals of this hypothetical election could report an apparently meaningful education gap even though the construction imposed identical local preferences everywhere.

An example makes the mechanism clear. Suppose two equally large units give a candidate 20% and 50% support. Graduates account for 10% of ballots in the first unit and 40% in the second. With no within-unit difference, four fifths of graduate votes come from the second unit, compared with two fifths of other votes. Pooled support is 44% among graduates and 32% among others. The twelve-point difference is entirely geographic.

A different pattern appears when we aggregate the same Puerto Rican ballots into municipalities and impose equal preferences there. The benchmark drops from 4.97 to 2.50 points. The slope is steeper across municipalities, but the municipal composition values are less dispersed. The change in dispersion dominates. Equal voting rates within a broad municipality allow none of the smaller-scale sorting that occurs across its neighborhoods under the fine-scale benchmark.

@geography

### 5.3 How much disagreement would erase the pooled gradient?

With only the election margins and the reference education fractions, the 2024 unit data permit a pooled Dalmau difference between −42.60 and +83.55 points. Pooling the identical ballots to municipalities widens the interval to −47.40 through +88.54. The smaller areas eliminate some allocations because candidates cannot receive more graduate votes in a unit than either the number of graduate ballots or the number of candidate votes available there. The gain in information is genuine. Both ranges still contain large positive and negative values.

Consider instead a five-point ceiling on the absolute difference in Dalmau support inside each unit. The pooled gap must then lie between +0.39 and +9.55 points. Increasing the ceiling to ten points expands the range to −4.20 through +14.14. A local disadvantage of 5.42 points throughout the units can exactly offset the favorable residential distribution. The other three ballot categories can simultaneously be allocated so their pooled education differences are zero as well.

@bounds

The ceiling is a uniform restriction. A researcher who thinks most areas have small differences while a few have large differences is making another assumption. The calculation offers a way to challenge an asserted conclusion. To defend a positive pooled gap solely by limiting local contrasts, one needs evidence that rules out sufficiently large adverse differences. Nothing in these returns establishes a five-point limit. Likewise the existence of an allocation that cancels the gap is not evidence that voters actually behaved that way.

The tipping point for the PIP line is only 0.51 points in 2012 and 0.42 in 2016. It grows to 3.22 in 2020 and 5.42 in 2024. The geographic association therefore becomes harder to overturn with very small local differences. The political meaning of the outcome changes over this period, and the difference in thresholds should not be interpreted as an estimate of growing individual polarization.

Changing participation uniformly has a modest effect on the threshold. At relative graduate representation of 0.75, graduates account for 22.36% of estimated ordinary ballots and the threshold is 5.52 points. At 1.25 the corresponding values are 31.52% and 5.33 points.

The location of the participation difference matters more. Assign a unit at empirical percentile p of Dalmau support the ratio 1 ± 0.25(2p − 1). With ratios decreasing in support the sorting component is 3.56 and the threshold 3.80. With increasing ratios they become 6.18 and 6.91. These scenarios illustrate how participation could covary with political geography. The returns alone cannot estimate this relationship.

We also perturb graduate counts in 500 draws. For 2023 ACS table B15003 we combine margins of error for cells 22–25 by root sum of squares, divide by 1.645 and draw independent normal errors by block group. The same error follows the adult allocation fractions into all receiving units. Holding adult totals and the 18–24 imputation fixed, we clip proportions to [0.001, 0.999]. The middle 95% of thresholds runs from 5.26 to 5.74 points. This exercise omits covariance between ACS cells, errors in denominators and boundaries, and uncertainty in the participation model. It describes only sensitivity to the degree numerator.

Section 6.3 extends the exercise to the adult denominator and the imputed education of younger residents. It asks whether changes in composition that leave the tipping point near five can still move the model estimates.

## 6. Why two precise estimates disagree

### 6.1 A common model for four choices

To study how statistical structure narrows these ranges, we use a continuous-share Bayesian ecological model. For each area, three orthogonal log-ratio coordinates determine the four baseline support probabilities among nongraduates. Adding a common three-dimensional contrast before normalizing gives the graduate distribution. The shared contrast implies a common shift in relative log odds across areas. Local probability differences can vary with baseline support.

Let H be a three-row orthonormal Helmert matrix. In row-vector notation the two distributions are softmax(bᵢH) and softmax((bᵢ + δ)H). Each proposed δ determines how much of each observed candidate vote goes to the graduate group. The computation solves for a local scalar intercept so that these allocations sum to the assumed graduate ballot total. The mixture of the resulting group distributions exactly equals the observed candidate distribution in every area. The density accounts for the Jacobian of this transformation.

The baseline coordinates follow a multivariate normal model. In one specification their mean contains only an intercept. In the other it also includes the local graduate fraction, centered and measured in ten-point increments. This additional term permits a tendency toward a candidate in more educated places that can affect both groups. The unit models used for the primary contrast include a shared municipal random intercept with the same covariance as the unit residual. The equal variance assumption is fixed. A comparison model omits municipal clustering.

The prior standard deviation for each coordinate of δ is 0.75, doubled in a sensitivity fit. The residual covariance has an inverse-Wishart prior with five degrees of freedom and scale 0.1 times the identity. Conditional coefficient covariances are 100 times the residual covariance for the intercept and once that covariance for the contextual slope. The computation integrates the regression and covariance terms analytically and uses scrambled Sobol importance sampling over the remaining contrasts. The accompanying code documents the proposal mixtures and numerical checks.

Both primary fits use identical four-choice margins and educational composition. Both include municipality effects with the same covariance specification. They differ in whether the baseline mean can follow local composition. In the model without that term, a systematic relationship between education and candidate share has a natural route through the group contrast. In the contextual model the relationship can also pass through the baseline. The two routes can work in opposite directions.

### 6.2 The sign reversal

With municipal effects and no local composition predictor, the ordinary-unit model estimates a pooled Dalmau difference of +46.36 points. Its central 95% posterior interval runs from +43.35 to +49.20. Including the local composition predictor changes the posterior mean to −29.48, with an interval from −31.98 to −26.51. The difference between the posterior means is 75.84 points. The data in both fits include exactly 1,065,210 ballots.

@models

@choices

The contrast remains when averaging differences inside units using ballot weights. Those estimates are +45.00 and −35.67. Thus the sign reversal cannot be explained simply by accidentally comparing an islandwide gap with an average local gap. It concerns the way the models divide variation between shared geographic context and educational differences.

Coarsening the identical votes produces a much less decisive result. The contextual municipal fit gives +9.05 points with a central interval from −29.86 to +47.04. At the finer resolution the contextual estimate without municipal effects is −25.51. The comparison of independent unit and municipal fits changes both resolution and effective sample size. Only the comparison of unit fits with and without municipal effects holds resolution fixed.

@intervals

Changing the relative participation rate in the clustered contextual fit gives −30.78 and −28.43 at the two alternative rates. Doubling the contrast prior scale gives −30.09. Removing the eleven units where votes exceed estimated adults gives −29.34. Assigning no graduates among residents under 25 yields −29.12. These checks might suggest a stable conclusion if the analyst never varied the baseline composition term. They test several ingredients of one explanation while leaving the critical restriction in place.

The full vector exposes a problem. The contextual fit assigns 19.40% of graduate support and 2.67% of nongraduate support to Other. The no-slope fit assigns 68.18% of graduate support to Dalmau. These extreme allocations motivate checks of model fit. Paper 2, section 7.3, reports an adjusted ecological slope of 4.64 points per ten points of attainment. Like our unadjusted 5.97, it concerns places and cannot adjudicate these allocations.

The 2020 estimates are especially unstable. In PIP, PNP, PPD and Other order, the contextual mean is (−12.4, −15.8, −20.0, +48.3). At relative participation 0.75 it becomes (+51.8, −16.1, −7.5, −28.2). The main fit has two detected modes with PIP gaps of −16.77 and +41.11, carrying approximately 93% and 7% of the mass when importance draws are assigned to the nearest mode in contrast coordinates. The lower-participation fit concentrates near +51.94. In 2012 a wider prior changes +8.9 to −3.0, and in 2016 lower participation changes +4.8 to −1.9. The accompanying modes file reports four-choice locations, log density differences and estimated masses for each specification. Undetected modes remain possible.

For a size sensitivity we let conditional unit precision scale with valid votes divided by their mean, keeping the municipal variance fixed. The modal PIP gaps move from −29.73 to −27.94 and from +46.31 to +45.02. These are modes under a continuous likelihood. They do not incorporate ballot sampling or count discreteness.

Restricting the fit to 180 eligible historical matches gives +1.03 points with a central interval from −22.10 to +38.38. That comparison changes the geographic target and the amount of information simultaneously. The result cannot isolate the effect of sample size. It shows why a study of matched places and a study of the full cross-section may reach different conclusions even under a common statistical specification.

### 6.3 Uncertainty in educational composition

How sensitive is the disagreement to errors in the education counts? We change the estimated educational composition of the 2024 electorate 100 times and refit both models to each version. We use the 2019–23 Puerto Rico Community Survey to divide each block group into graduates aged 25 and over, other residents aged 25 and over (B15003) and residents aged 18–24 (B01001). We also split each municipality’s 18–24 population by degree status (B15001). For each count we combine the component 90% margins of error by root sum of squares, divide by 1.645 and add a separate normal error with that standard deviation. We set negative counts to zero. Each block group’s draw follows its fixed allocation weights into every receiving unit. Each municipality’s new graduate rate applies to all its younger residents. We recompute adult totals and degree fractions together, limiting fractions to [0.001, 0.999]. Both specifications use the same draw, geography and observed returns.

The tipping point stays close to the reference in the middle 95% of draws, ranging from 5.30 to 5.61 points. Yet the median geographic slope falls from 5.97 to 5.41. The two fitted gaps also move toward zero. All 100 pairs retain the opposing signs, with median estimates of −24.39 and +39.10 points. The smaller magnitudes are consistent with adding noise to a predictor. The ranges in Table 3b describe variation across scenarios. They cannot serve as confidence intervals or corrections for measurement error. We lack the joint sampling covariance across cells and geographic levels, and the exercise assumes that votes continue to follow the perturbed residential composition.

We also vary where a municipality’s young graduates live while preserving its imputed total across eligible units. Within each municipality we center Dalmau’s vote share using residents aged 18–24 as weights. We scale the deviations so that the largest absolute change in the imputed degree rate equals half the smaller of the two group fractions, leaving constant shares unchanged. Moving the degree rate with or against local support isolates a geographic assumption that a municipal sampling error shared by all units cannot test.

@composition

The two redistributions change the tipping point by about a tenth of a point in either direction. In this exercise, errors in where we place young graduates matter less for the fitted gaps than perturbing the counts in all age groups. The shared municipal constraints and the limited size of the younger graduate population restrict the scope for movement.

### 6.4 How much local separation do the estimates require?

We apply the four-choice optimization to the complete vector of posterior mean gaps from each primary fit. The negative contextual fit requires at least one absolute local difference of 41.02 points. The positive fit requires at least 45.16. These minima allow every possible allocation satisfying the margins, including allocations outside the fitted model family. Reimposing a particular shared log-odds contrast could only restrict that set further.

For the contextual target the analytical floor is 37.58, leaving 3.44 points to the joint constraints. The no-slope floor is 45.14, within 0.02 points of the optimum. For zero, direct and midpoint targets the floor is exact to reported precision. For the nested survey target the increment is about 0.001 points. Most comparisons can therefore be understood from the sorting component and total weight alone. The large requirements of the fitted models help diagnose implausible allocations.

## 7. What the polls can resolve

### 7.1 Stated preferences and election returns

AtlasIntel (2024a, 2024b) published two 2024 Puerto Rican gubernatorial cross-tabulations with education categories. The February 15–22 survey reported 2,200 respondents. Under its third ballot scenario, Dalmau received 33.5% among respondents reporting higher education and 14.8% among those with primary or secondary schooling. In the November 1–4 survey of 4,914 likely voters, the corresponding percentages were 41.5 and 26.5. The direction is consistent across the two waves. They share a pollster, differ in ballot scenarios and do not track the same individuals.

@polls

The November survey recorded overall Dalmau support of 34.9%, versus 30.73% in the full election returns. Its proximity to the ordinary-unit share of 34.47% does not make it a survey of ordinary-unit ballots. Aggregate agreement with a subset can occur while the subgroup comparisons differ. Conversely, an overall polling error does not tell us which education group accounts for it.

The published cross-tabs do provide individual-level evidence about stated preferences. They answer a question the geographic returns cannot answer directly. But the poll classifies 56.2% in educación superior, and the published labels do not establish a bachelor’s completion threshold. The reference education model assigns only 26.66% of all-channel municipal ballots and 27.28% of eligible ordinary ballots to graduates. Treating the labels as interchangeable would conceal a consequential measurement decision.

AtlasIntel used online Random Digital Recruitment. Its February methodology describes calibration on education and other attributes. The November profile reports weighted group shares but does not provide the respondent weights needed to reconstruct uncertainty. Calibration cannot rule out differential participation within education strata. Using the November profile and valid-response fractions to approximate group counts from 4,914 respondents gives a nominal 95% half-width of 3.09 points for the normalized PIP difference under independent sampling. Multiplying variance by two or four gives 4.38 or 6.19 points. These are hypothetical sampling calculations. Unknown design effects, nonresponse and an imperfect correspondence between education groups limit what the direction of the cross-tab establishes.

A constructive example shows why the published percentages cannot identify the variance. We allocate the 4,914 cases to the education and response cells in proportion to their published mass, rounding by largest remainder. First, each case in a cell receives an equal fraction of its mass. Next, we set aside one quarter of each cell’s mass for one case and distribute the rest equally within that cell. Both allocations exactly preserve the education totals and response shares used here. Under an independent-case linearization, each group’s variance is the sum of squared normalized case weights times squared deviations from its mean. Adding the two group variances gives standard errors of 1.58 and 9.46 points for the same 15.32-point normalized gap. These are counterexamples, not estimates of the actual weights. Calculating the poll’s design variance would require respondent weights and design information or replicate weights.

### 7.2 Translating the education categories

We remove undecided, abstention and invalid or blank responses from each November education row and renormalize the named choices and write-ins. We pool Proyecto Dignidad, MVC and write-ins in Other. The four higher-minus-school differences are then +15.32 points for Dalmau, −14.05 for Jenniffer González, −2.63 for Jesús Manuel Ortiz and +1.35 for the remaining choices. Rounding explains the small discrepancy from a zero sum in the printed values.

Let H denote the survey’s higher-education fraction after this valid-choice adjustment, approximately 0.561. For a direct comparison we equate the survey gap vector and the proposed election gap vector. In a second formulation, graduates are a subset of the higher group, their overall fraction equals the assumed ballot fraction X, and higher-education respondents without a degree resemble everyone else without a degree. Under those assumptions the survey difference equals X/H times the graduate difference. A third scenario places the multiplier halfway between X/H and one.

The nested translation illustrates how much is at stake. For the ordinary-unit target, the same Dalmau survey difference now implies a graduate advantage of 31.48 points. For the all-channel municipal target it implies 32.22. If nongraduates with some higher education differed politically from those with secondary schooling, even these transformations could be misleading. The survey cannot identify that missing contrast.

@joint

Taking all four survey gaps literally under the direct mapping requires a maximum local difference of at least 12.77 points among the eligible units. Under the intermediate mapping the minimum rises to 18.06. The nested version requires 28.94. Here a candidate other than Dalmau can determine the smallest common ceiling. For the direct comparison the negative González gap requires a departure from her sorting benchmark of roughly 11.70 points. The positive Dalmau difference needs a departure of about 10.35. Concentrating exclusively on the headline candidate would understate the demands of the complete survey account.

The nested comparison is particularly sensitive to who casts a ballot. Reducing relative graduate representation to 0.75 raises the minimum required local difference to 36.15 points. Increasing it to 1.25 lowers the minimum to 24.80. The election-only tipping point varied little under these same assumptions. The extra sensitivity arises because the participation assumption now determines how a broad survey category is translated into the narrower graduate category.

### 7.3 Allowing error in the survey comparison

The exact targets above are deliberately demanding. A second exercise treats the poll as an imperfect measurement of the pooled education gaps. For each draw of the four election gaps D, the expected survey vector is cD, where c is the chosen multiplier. An isotropic normal discrepancy on the three-dimensional zero-sum space gives a log weight proportional to −0.75 times the sum of squared residuals divided by twice the squared error scale. The factor 0.75 makes the marginal standard deviation of each component equal to the stated scale.

We use hypothetical discrepancies of 8, 15 and 25 points. They include possible differences in group definition, electorate, stated intentions and voting, in addition to sampling variability. These are sensitivity parameters. The poll’s total sample of 4,914 cannot serve as the sample size for each subgroup. The published information used here does not provide the joint survey design needed for a calibrated likelihood. Treating discrepancies as centered on zero is itself an assumption.

Under the nested mapping and a 15-point scale, the all-channel municipal contextual estimate moves from +8.85 to +17.05. Its interval still spans −15.12 to +46.12. A stronger eight-point scale moves the estimate to +24.66 with a lower endpoint of +0.96. In the unit analysis the contextual mean changes only from −29.46 to −29.30 at the 15-point scale, while the specification without the slope remains near +46.33. The small differences between these election-only baselines and the earlier estimates reflect separate numerical integrations.

A weak response to contradictory evidence can be a warning about the assumed precision of the geographic model. Thousands of local margins can strongly favor one allocation inside a restricted family even when an external measurement points elsewhere. The survey helps assess the plausibility of that family. It does not establish the unobserved election-day education table.

## 8. What can be validated?

### 8.1 Predicting an omitted place

A natural response to the disagreement is to test each model against data it has never seen. For geographic prediction this is straightforward. Voto PR’s multilevel regression and poststratification exercise trains on the 182 historically matched electoral units and withholds the remaining 1,109 ordinary units in 2024. A municipal random intercept and area characteristics predict the distribution of vote shares. Known vote totals weight each omitted unit’s contribution to the combined estimate. The prediction task conditions on turnout volume.

The withheld electorate gave Dalmau 35.23% of its votes. The geographic model estimates 33.14%, a discrepancy of −2.10 points. The upper endpoint of its central predictive range is 35.07%, just below the observed share. This is a meaningful test because the withheld returns exist. It also illustrates why reporting both an estimate and its performance on the intended target is valuable. Paper 2, section 7.2, compares the same project’s multilevel and calibrated estimates against all ordinary votes. The all-unit checks covered two of six aggregate outcomes (Voto PR, MRP methods and results, revision 1.2, research/mrp.html).

Even a perfect result would leave the missing table unresolved. A prediction of 35 votes for a candidate out of 100 can be exactly correct while assigning every one of those 35 votes to the wrong education group. The poststratification cells in this exercise are places. No hidden group-by-choice cells enter the score. We therefore use geographic validation to evaluate a claim about places and turn to synthetic populations to study the recovery of a known voter difference.

### 8.2 Elections with known allocations

The simulation uses the sizes, estimated educational composition and municipal nesting of the 1,285 eligible units in 2024. It generates four fictional ballot choices, A through D. None is assigned to a real candidate. Each of four scenarios supplies 50 elections. In every election the estimator receives aggregate returns and assumed group fractions. The underlying group counts are reserved for scoring.

The common starting probabilities are 0.34, 0.39, 0.19 and 0.08. Independent municipal and unit normal shocks with standard deviation 0.22 enter the log scores. In the first scenario, graduates receive an additional log-score contrast of (0.53, −0.32, −0.14, 0), with its sign alternating across runs. The second removes the contrast entirely. In the third, both groups receive a local shift equal to the centered degree fraction times (2.2, −1.6, −0.6, 0.5), in addition to the common graduate contrast.

The fourth retains the contextual shift, adds municipal variation to the graduate contrast and raises relative graduate representation by a factor of 1.25 with a unit-specific log-odds shock. The estimators still use the original composition. The first three scenarios generate graduate ballot counts by binomial sampling with the resident education fraction as the probability. The fourth uses the perturbed probability. Group-specific choice counts then follow multinomial draws. When a choice has zero votes, the fitting procedure adds 0.5 to all four counts in that unit and rescales to its original volume. This affects 21 of 257,000 unit-election records.

We summarize the election-only runs, keeping the survey experiments separate. For each replicate we average the absolute differences between posterior means and realized pooled gaps across the four choices. We then compare the two unit specifications on that same election. The four party errors share votes and are not independent replications. We report the standard error of the paired difference across the 50 replicate averages within each scenario. This describes Monte Carlo variation under the specified generator.

@simulation

When the common contrast model is well aligned with the generator, the unit specification without a local slope has a mean absolute error of 1.03 points, against 6.68 when the slope is included. The paired difference is −5.64 points with a Monte Carlo standard error of 0.33. The ranking reverses in the local-trend scenario. The errors become 25.65 and 7.79, a difference of +17.86 with a standard error of 0.42. Every paired difference in that scenario favors the contextual model.

@errors

The interval comparison is equally important. In the local-trend scenario the model without a slope covers the known gap in 11% of choice comparisons. In 37.5% its entire interval lies on the wrong side of zero. In the mixed scenario these rates are 10.5% and 41.5%. By contrast, the contextual unit fit covers 100% in the local-trend scenario and 98% in the mixed scenario. Very high coverage can reflect broad intervals. Its performance in the simple case illustrates the price of that flexibility.

These simulations demonstrate a failure mode under specified conditions. They do not tell us which generator Puerto Rico followed. Some features of the real election, including the coalition structure and the potential geographic pattern of errors in the maps, have no exact counterpart in these experiments. A ranking averaged across all four scenarios would depend on an arbitrary decision to give them equal prevalence. The scenario-specific reversal is the result relevant to interpreting the empirical models.

### 8.3 Can either model reproduce the education gradient?

For each primary model we resample 400 posterior contrasts, draw the covariance and coefficients conditionally, generate new municipal and unit effects and reconstruct shares on the original margins. Observed decile means fall outside pointwise 95% predictive ranges for five of 40 choice-by-education cells in the contextual fit and six in the no-slope fit. After regressing observed Helmert log ratios on each model’s predictors, we compare residual skewness and excess kurtosis with the same statistics on replications. Four of six moments fall outside the contextual ranges and three outside the no-slope ranges. For instance, first-coordinate skewness is −0.54 against a contextual range of −0.33 to +0.14. The checks are dependent and exploratory. Both specifications miss important distributional features.

The most direct check concerns the statistic that motivates the study. We repeat the vote-weighted regression in Section 5.1 on 6,000 new continuous-share elections per specification. For each we sample a contrast from a fresh 4,096-proposal fit, draw the covariance and regression coefficients from their conditional distributions and generate new municipal and unit effects. We combine the two groups’ choice probabilities at the observed unit sizes and reference education fractions. Generating fresh effects allows the share in every unit to change. Reallocating the observed choices between groups would mechanically preserve the slope.

@slopecheck

For a ten-point difference in local graduate share, Dalmau’s observed advantage is 5.97 points. The contextual model predicts a median of 4.48. Just 96 of 6,000 elections (1.60%) reach the observed slope. Without the contextual term the median is 4.38 and 81 elections (1.35%) reach it. The PPD gradient is also unusually steep. Only six contextual draws and one no-slope draw give a decline as large as the observed 2.73 points. Both PNP and Other fall within their respective central ranges.

Because the four slopes sum to zero, the predictive departures are dependent. The largest discrepancies concern the geographic contrast between PIP and PPD support. These exploratory checks cannot establish transfers of voters between parties.

Where does the discrepancy arise? Let m be the vote-weighted mean graduate fraction in each municipality. The within slope regresses local deviations in support on deviations in graduate share from m, centering both variables within municipalities. The between slope regresses municipal support on m, weighting each municipality by its votes. The overall slope averages the two slopes with weights given by their shares of the weighted sum of squares of education. Here 64.95% of that variation lies within municipalities and 35.05% between them. Table 8 compares the two baselines before and after accounting for municipal education.

@municipal

The observed within slope of 4.57 points falls near the centers of both original predictive distributions. The between slope of 8.56 lies above both central ranges. Both original models draw municipal offsets independently of local composition. Even the contextual model uses one coefficient for education differences at both scales. This constrains how well the baseline can follow differences across municipalities.

We therefore add the municipal mean m to each baseline, centered over the units and scaled in ten-point increments. This follows the correlated random effects approach of Mundlak (1978). We retain the municipal intercept and give the new coefficient the same conditional prior covariance as the original contextual coefficient. In the extended no-slope model the baseline now varies with municipal education alone. In the extended contextual model it can vary with both unit and municipal education. All four fits use identical margins. We simulate 3,000 fresh elections per specification, so the original summaries differ slightly from Table 7.

@extended

Both extended models put the observed PIP slope of 5.97 and the PPD slope of −2.73 inside their central predictive ranges. Do they also reproduce average support at different levels of education? We return to the checks at the start of this section, now using the same 3,000 simulated elections per specification as in Tables 8a and 8b. We sort units by graduate share into ten groups of nearly equal size, giving each unit equal weight within its group. For the residual checks we regress each log ratio on the predictors of the corresponding model in the observed election and in each simulation.

@diagnostics

Adding municipal education brings all 40 observed decile means inside the pointwise 95% ranges of both models. Yet the two estimates of the graduate gap remain 75.25 percentage points apart. The residuals also reveal a limitation. The extended contextual model misses five of six measures of skewness and excess kurtosis, and the extended no-slope model misses four. Both underestimate the excess kurtosis of the second and third log ratios. Repeating the analysis with a different simulation seed or halving or doubling the prior standard deviation for the municipal term leaves the counts unchanged. These checks are exploratory. We used the same election to identify the initial discrepancy and evaluate the extension.

### 8.4 Which model can generate the disagreement?

We refit both models on 12 continuous-share elections from each of four generators. Two use full posterior predictive draws from the preceding fits. A third adds a bounded quadratic function of composition to both groups’ baseline log probabilities. A fourth holds the PIP group difference constant at the observed ecological slope and adds small baseline noise orthogonal to composition under vote weights. The unconstrained PPD endpoint is negative, so we move 2.2 slope points from Other to PPD. This preserves the PIP slope and total probability. This last generator has intentionally low residual dispersion.

@stress

Averaged across choices, the real interval widths are 4.44 points without the contextual term and 9.18 with it. The nonlinear generator produces contextual intervals averaging only three points that miss every target. Pooling choices conceals a further difference on the PIP line. In the 12 contextual simulations the contextual estimates range from −31.36 to −22.11, and the no-slope estimates from +40.30 to +48.68. Both observed estimates lie inside those ranges. In the 12 simulations without a contextual term, fitting that term back yields estimates from −4.91 to +42.88 and intervals 53.30 to 79.17 points wide. The corresponding observed interval spans just 5.47 points.

We checked whether this contrast survived a larger run. We took the first 100 elections from each new predictive series in Table 7, without screening on their slopes or fits. Each simulated election supplies the identical returns and education margins to both estimation procedures. We count a repetition of the observed pattern when the contextual posterior mean is negative and the no-slope mean positive. The unit of comparison is one election, even though each fit returns four dependent estimates.

@refit

The observed directions recur in 100 of 100 elections generated with a contextual term and in 7 of 100 generated without it. The no-slope fit typically gives a large positive estimate under either generator, with medians +44.99 and +43.11. The contextual fit distinguishes the two. Its median estimate shifts from −26.54 under its own generator to +14.32 under the other. Its median interval width rises from 6.33 to 64.73 points. In 21 contextual simulations this interval is at least as narrow as the observed one. The narrowest under the other generator spans 17.91 points.

Under the original specifications, the large positive estimate arises readily even when the simulated graduate gap is negative. The converse is much rarer. This weighs against the original no-slope account. The diagnostic emerged from the first 12 draws, and the larger run reuses the same election. It provides no model probabilities. We have not repeated this comparison for the extended generators.

Interval coverage gives a further reason for caution. For elections generated from the contextual fit, its own central 95% interval contains the realized PIP gap in 81 of 100 elections. The Monte Carlo standard error of that proportion is about four percentage points. The corresponding count for the no-slope model under its own generator is 96 of 100. In cross-fits the contextual model covers 56 of 100 no-slope targets, while the no-slope model covers none of the 100 contextual targets. The smaller experiment in Table 9 pools four choices and answers a different question. These frequencies describe recovery under fitted predictive generators at fixed margins. They do not measure repeated-sampling coverage in the Puerto Rican electorate.

### 8.5 Numerical precision and substantive credibility

The four-choice fits integrate over three log-ratio contrasts using weighted proposals centered on candidate modes. The two principal electoral-unit fits use 2,048 draws each. Their inverse sums of squared normalized weights are approximately 539 and 836. The archived numerical checks compare the compiled likelihood with a separate implementation and vary proposal starts and scrambles. The simulation archive also records higher-resolution reruns of selected replicates.

For the municipal extension we checked an independent matrix implementation against the compiled likelihood for both original specifications. We also evaluated the residual sums directly for all four designs. A second scramble of the 4,096 proposals and separate runs halving and doubling the new coefficient’s conditional prior standard deviation leave the contextual gap between −29.35 and −29.30 points and the other estimate between +45.90 and +45.95. Agreement across these computations narrows the numerical explanations for the disagreement. Reproducing the geographic slope still permits very different allocations of the same choices between education groups. Section 4 shows what each allocation demands locally.

## 9. Implications for research on voting in Puerto Rico

### 9.1 What would change the conclusion?

The most useful additional observation would be an election-specific probability survey linking completed education, actual participation and reported gubernatorial choice. It should distinguish a completed bachelor’s degree from some university study, report citizenship and eligibility where appropriate, distinguish voting methods, and supply weights and design information. A post-election report can still suffer from misreporting. Its advantage is that the outcome and the education boundary can be made much closer to the question at hand.

A sample large enough to estimate an islandwide education contrast would already constrain the pooled target. It need not identify small residential areas. Estimating the difference within places requires more, such as a sampling design with enough observations from both groups in a common set of localities. Protecting respondent confidentiality may require larger geographic strata or restricted access. Public release of individual precinct identifiers is unnecessary for the first question.

Another useful source would be a reliable estimate of the education distribution of actual voters, even if no voting choices were recorded. This would improve the participation assumptions and narrow uncertainty in the translation between education categories. It could not replace a survey observation of the joint distribution. The paired role of the two margins explains why simply adding more census indicators or a finer map cannot complete the analysis.

### 9.2 A rule for reporting electoral inferences

When a map motivates a claim about voters, we recommend reporting the geographic gradient alongside the pooled difference implied by identical local behavior. The first tells readers which places supported a candidate. The second tells them what group difference would appear from the distribution of those places alone. A subsequent model estimate can then be expressed as a departure from an explicit benchmark.

The next step is to ask what local contrasts the proposed account requires. In this case a researcher prepared to defend a ten-point limit on each local Dalmau difference would still have to admit either sign for the pooled gap. The same restriction would rule out the two leading unit-model estimates and the exact direct translation of the November poll. The apparent conflict could originate in the restriction, the poll-to-election mapping or the geographic model. The fact that all three cannot be maintained together identifies a productive question for further data collection.

The exercise also sets limits on comparative claims. The unit analysis excludes special reporting codes, a mix of administrative categories detailed in Paper 1, Table 5. If education and political preference are related to voting method, the ordinary-unit contrast may differ from the all-channel contrast. Multiplying the ordinary result by its fraction of all votes would not recover an islandwide gap because the two education groups may contribute different fractions through those channels. Without education-specific channel counts, that extrapolation introduces new unknowns.

Finally, the thresholds depend on the chosen scale of a local difference. We use percentage points because the public debate concerns candidate shares. A restriction on odds ratios would treat a given change from a low baseline differently from a change near fifty percent. A maximum also emphasizes extreme places. An analysis that bounds average local heterogeneity or allows exceptions in a small fraction of votes would answer a different question. The advantage of the maximum is the direct interpretation of a necessary condition for any proposed gap vector.

## 10. Conclusion

The association is positive across places. Two polls by the same organization also report higher intended support for Dalmau in a broad education category. That evidence bears on intentions among respondents. It does not settle whether actual voters with completed degrees supported him at higher rates.

The association between municipalities is nearly twice as steep as the association within them. With municipal education in the baseline, both models reproduce the average vote shares in each education decile. Both still miss features of the residual distribution. One estimates a 29-point graduate disadvantage and the other a 46-point advantage. The original contextual model more readily reproduces that disagreement, yet its intervals miss the true gap in nearly one fifth of its own simulated elections. We still lack direct evidence linking completed degrees to votes.

Nearly five points of pooled difference can arise under identical voting behavior within every eligible unit. A local contrast of just over five points in the opposite direction can erase the entire pooled gap. Much larger differences are necessary to reproduce either of the two sharply opposed Bayesian fits. The gap between what is sufficient to change the sign and what the fitted models require is precisely where independent information would be most valuable.

The methodological lesson extends beyond this election. A researcher can reconstruct electoral geography carefully, describe geographic selection transparently and predict vote totals in omitted places with considerable success. The missing entry in the education-by-vote table remains a separate empirical problem. Making the required local differences visible gives readers a way to assess competing accounts while that entry remains unobserved.

## References

Achen, Christopher H., and W. Phillips Shively. 1995. Cross-Level Inference. University of Chicago Press.

AtlasIntel. 2024a. Puerto Rico gubernatorial polling, February 15–22, scenario 3, pp. 4 and 25–26. cdn.atlasintel.org/3e918f04-25f4-4a32-bc26-2033f61c3de5.pdf

AtlasIntel. 2024b. Puerto Rico gubernatorial polling, November 1–4, pp. 4 and 7–8. cdn.atlasintel.org/f9c0a258-1f9c-4d58-9656-353e497d81f0.pdf

Cho, Wendy K. Tam, and Charles F. Manski. 2008. Cross-level/ecological inference. In The Oxford Handbook of Political Methodology. Oxford University Press.

Cross, Philip J., and Charles F. Manski. 2002. Regressions, short and long. Econometrica 70, 357–368.

Duncan, Otis Dudley, and Beverly Davis. 1953. An alternative to ecological correlation. American Sociological Review 18, 665–666. doi.org/10.2307/2088122

Firebaugh, Glenn. 1978. A rule for inferring individual-level relationships from aggregate data. American Sociological Review 43, 557–572.

Freedman, D. A., S. P. Klein, J. Sacks, C. A. Smyth and C. G. Everett. 1991. Ecological regression and voting rights. Evaluation Review 15, 673–711.

Goodman, Leo A. 1953. Ecological regressions and behavior of individuals. American Sociological Review 18, 663–664. doi.org/10.2307/2088121

Greiner, D. James, and Kevin M. Quinn. 2010. Exit polling and racial bloc voting. Combining individual-level and R × C ecological data. Annals of Applied Statistics 4, 1774–1796.

Jiang, Wenxin, Gary King, Allen Schmaltz and Martin A. Tanner. 2020. Ecological regression with partial identification. Political Analysis 28, 65–86.

King, Gary. 1997. A Solution to the Ecological Inference Problem. Reconstructing Individual Behavior from Aggregate Data. Princeton University Press.

Movimiento Victoria Ciudadana. 2024. Objetivos programáticos en conjunto de la Alianza de País. September 18. www.mvc.pr/objetivos_program_ticos_en_conjunto_de_la_alianza_de_pa_s

Mundlak, Yair. 1978. On the pooling of time series and cross section data. Econometrica 46(1), 69–85. doi.org/10.2307/1913646

Robinson, W. S. 1950. Ecological correlations and the behavior of individuals. American Sociological Review 15, 351–357. doi.org/10.2307/2087176

Rosen, Ori, Wenxin Jiang, Gary King, and Martin A. Tanner. 2001. Bayesian and frequentist inference for ecological inference. The R × C case. Statistica Neerlandica 55, 134–156.

Vézina, Valérie. 2014. The role of the political system in shaping island nationalism. A case-study examination of Puerto Rico and Newfoundland. Island Studies Journal 9, 103–122. doi.org/10.24043/isj.296

Voto PR. Working paper 01, revision 1.2.1. Electoral concentration and displacement in Puerto Rico from 2004 to 2024. Research companion, research/paper.html.

Voto PR. Working paper 02, revision 1.2.1. Who Gets Left Off the Map? Geographic Selection in Puerto Rico’s Elections, 2004–2024. Research companion, research/paper2/index.html.

Wakefield, Jon. 2004. Ecological inference for 2 × 2 tables (with discussion). Journal of the Royal Statistical Society, Series A 167, 385–445. doi.org/10.1111/j.1467-985X.2004.02046.x

## Data and replication

Electoral returns are from Elecciones en Puerto Rico, electionspuertorico.org/datos/, and the Comisión Estatal de Elecciones, elecciones2024.ceepur.org/Escrutinio_General_123/. Demographic inputs come from the U.S. Census Bureau’s Puerto Rico Community Survey five-year summary files ending in 2011, 2015, 2019 and 2023. The archive includes geographic allocation notes, the polling sources and the vote and demographic margins used for analysis.

The offline analysis recomputes slopes, sorting, conditional bounds, joint optimization, education scenarios and paired summaries from archived inputs. The package also provides the fitting code and a separate route to regenerate the predictive elections and both sets of refits. No individual ballots or respondent microdata were observed. This working manuscript has not received independent peer review.
