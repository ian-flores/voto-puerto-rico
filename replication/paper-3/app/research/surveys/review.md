# Puerto Rico governor surveys and vote choice

## Research finding

Two published 2024 AtlasIntel cross-tabulations give evidence about the direction of the education gradient in stated support. The reviewed sources did not yield a verified public respondent file linking education to reported votes cast for governor in 2012, 2016, 2020 or 2024. This is a search result, not evidence that no such file exists.

### Education and intended choice

Within each education group the denominator includes all responses. Differences below subtract the primary/secondary group from the higher-education group in percentage points.

| 2024 candidate | February scenario 3 | November poll | November higher | November primary/secondary |
|---|---:|---:|---:|---:|
| Juan Dalmau | +18.7 | +15.0 | 41.5% | 26.5% |
| Jenniffer González | −17.5 | −14.1 | 30.2% | 44.3% |
| Jesús Manuel Ortiz | −11.4 | −2.7 | 18.4% | 21.1% |
| Javier Jiménez | +7.9 | +1.2 | 8.3% | 7.1% |

The two surveys share a pollster and differ in population and ballot options. They do not track the same respondents. The November poll reported 34.9% overall for Dalmau. He received 30.73% of all valid governor votes. Popular support on election day within each education group remains unknown.

### How this bears on ecological inference

For 2024 the unit models with and without a local composition slope produced education gaps of −29.5 and +46.4 points for Dalmau. The survey's positive direction is consistent with the second sign. Neither magnitude is validated. The poll classified 56.2% as having educación superior. Its published tables specify no degree-completion cutoff. The unit model assumed 27.3% of included ordinary ballots were cast by people with a completed bachelor's or higher. The unit model excludes special units and some incomplete rows. Full-island pre-election preferences and actual ordinary ballots measure different populations and outcomes.

The archive therefore keeps these figures outside the Bayesian likelihood. Reweighting the ecological model with the poll's full sample size would invent subgroup precision. Useful calibration data would include education categories with degree completion, self-reported governor vote, participation, individual weights and design variables or documented effective sample sizes. Municipality would allow further checks but is unnecessary for a first island-wide comparison.

### Electoral change

Of November respondents who recalled a 2020 vote for Alexandra Lúgaro, 86.7% said they intended to vote for Juan Dalmau. The corresponding figures were 89.6% among those recalling Dalmau, 22.8% among those recalling Carlos Delgado and 3.7% among those recalling Pedro Pierluisi. These are conditional intentions among sampled likely voters. They cannot be inverted to describe the composition of Dalmau's coalition or multiplied by 2020 counts to estimate transfers. Recall bias, turnout changes and unknown subgroup sizes matter.

## Source audit

* [AtlasIntel, November 1–4, 2024](https://cdn.atlasintel.org/f9c0a258-1f9c-4d58-9656-353e497d81f0.pdf#page=8). Pages 4 and 7–8. Random Digital Recruitment, 4,914 likely voters. Education, gender, age, income, Senate district and recalled 2020 governor vote were transcribed. The table labels the youngest group 18–24 while the sample profile says 18–29. We retain the table labels and do not pool age groups.
* [AtlasIntel, February 15–22, 2024](https://cdn.atlasintel.org/3e918f04-25f4-4a32-bc26-2033f61c3de5.pdf#page=26). Pages 4 and 25–26. Random Digital Recruitment, 2,200 respondents. We chose hypothetical scenario 3 because it paired González and Ortiz with Dalmau and Jiménez. The published age bands both include age 60 in their labels. No harmonization was attempted.
* [Data for Progress, October 19–26, 2020](https://filesforprogress.org/datasets/2020/10/puerto_rico_survey/dfp_pr_2020_10_governor_toplines.pdf). SMS and web panel, 439 Puerto Rico voters. We use the first choice in Q4. Q5 asks second choice. Education and sex are separate marginal questions. The report cannot recover the joint distribution with vote choice.
* [2012 post-election report, Juhem Navarro-Rivera](https://openalex.org/W2228461543). Bibliographic lead only. No respondent data or relevant subgroup breakdown verified.
* [Puerto Rico 2018 World Values Survey](https://www.worldvaluessurvey.org/AJDocumentationSmpl.jsp?CndWAVE=7&SAID=3403). The official country listing includes a questionnaire, codebook and data formats. Downloads returned empty content in this review. A usable item identifying a prior governor vote remains unverified.
* [KFF/Washington Post Puerto Rico survey, 2018](https://files.kff.org/attachment/Topline-and-Methodology-Views-and-Experiences-of-Puerto-Ricans-One-Year-After-Maria). The political identification item concerns US parties. No governor choice verified.
* [National Election Pool exit poll](https://doi.org/10.25940/ROPER-31086071). Puerto Rico's 2008 Democratic presidential primary is outside the years and office of interest.
* [2020 Collaborative Multiracial Post-Election Survey](https://doi.org/10.25940/ROPER-31120868). The catalog mentions Puerto Rico statehood. We could not verify a Puerto Rico governor preference item from that record.
* [Pew Research Center, Religion in Latin America](https://www.pewresearch.org/religion/dataset/religion-in-latin-america/). Dataset access requires an account. No governor vote measure verified.

Harvard Dataverse, DataCite, OpenAlex and election bibliographies were searched for studies, including Spanish-language terms and references to exit polls and post-election surveys. In particular, the 2016 search did not turn up a usable individual-level file. Future work should prioritize an anonymized cross-tabulation from a pollster with actual vote recall and degree attainment. No requests were sent.

## Data and checks

Open public/research/surveys.html for the offline view. Run python surveys.py at the extracted root to rebuild tables from the transcribed values. published.csv contains 384 reported percentages in 49 rows. A blank cell means the category was not supplied for that report. A printed zero is preserved. For cross-tabs each row is a group within one dimension. Never sum across overlapping groups. Source URLs and pages are in sources.csv. URLs point to the publishers. The PDFs themselves are not redistributed.

The script checks rounded row totals. For each AtlasIntel survey it also reconstructs four overall candidate percentages from the published education, gender and income profiles. All 24 differences are below 0.1 percentage point. This verifies transcription consistency, not survey accuracy. Subgroup standard errors cannot be recovered. outcomes.csv pools all 78 municipal returns and uses valid votes as the denominator. The 2020 and 2024 source columns in the bundled municipality files identify the returns used.
