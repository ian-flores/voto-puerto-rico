# Voto PR · Historical unit reconstruction

This is a separate experimental dataset. No 2012 or 2016 election-day unit boundaries were certified. Do not project trends from this nonrandom subset to Puerto Rico as a whole.

## What the files contain

- evidence.csv covers ordinary unit keys from 2012 or 2016. Use municipality GEOID and a five-character text key, preserving leading zeros. paired_2024 is a potential correspondence only. four_year determines whether the reconstruction uses it. The first three characters of a key identify a precinct within its election.
- experimental-panel.csv has one row per retained unit and year. four-years.csv is its balanced subset. Join reference to key and id to geoid in the GeoJSON. unit is the actual election-year code. Keeping the reference fixed avoids treating a reassigned number as a place.
- experimental-2010-footprints.geojson contains the 350 selected Census voting district outlines, with undefined areas excluded and invalid geometries repaired. These are 2010 TIGER/Line coordinates in NAD83 treated as WGS84 for display. An empty unit2024 means the four-year test failed.
- canovanas-checks.csv compares an external web map against the 2012 archive on nine counts per ordinary unit. The web map was published in 2015. Agreement does not certify an election date.
- experimental.sqlite contains evidence, panel and the four_year view. It is downloadable separately.

## Inclusion rules

Start with shared municipality and key in 2010, 2012, 2016 and 2020. Use intersection divided by union for shape comparisons, calculated in unprojected longitude and latitude as a screening approximation. Population overlap is the shared population divided by the larger of the two assigned totals. Unmatched points remain in the respective denominators. All cutoffs are research choices, not official thresholds.

1. Require at least 98% area and 98% population overlap between the 2010 voting district and the same-key corrected 2020 unit. Use the published 2010 block assignment and internal block points. This produced 391 candidates. Of these, 316 also had an initial 2024 candidate.
2. Require the 2016 MGGG precinct label and municipal FIPS code to agree with the archive, at least 98% of the 2010 footprint within that precinct and at least 98% 2010–2020 unit overlap on a second population base using 2020 block internal points. MGGG digitized precincts from PDF maps. Its 033 and 034 municipality codes conflict with the names, as does 015. No codes were silently swapped. The independent Canóvanas check requires 98% area overlap of the local map and 2020 unit where available. Two otherwise qualifying units failed this check.
3. For 2024 require a prior 2020 to 2024 pair (98% in both directions by 2020 population), then directly compare 2010 and 2024 at 98% area and 98% population overlap. This prevents accumulated changes passing through intermediate matches. Direct shape fractions use the original geometries before display simplification.
4. Of the original 316, 15 failed precinct checks, 14 failed the additional population test, 2 failed local evidence and 103 failed direct comparison. The remaining 182 cover parts of 51 municipalities. The 350 three-election candidates include these 182 and cover parts of 63 municipalities. Endpoint agreement alone cannot identify intervening changes. Exclusion does not establish that a line changed.

The reason column records the first failed test. missing_2010 means no matching 2010 code. year_missing means an earlier election lacks the key. endpoint means the original 2010–20 screen failed. precinct, local and population refer to step 2. unpaired and drift refer to step 3. four means all tests passed.

## Vote and population fields

Votes are archived unit counts. No votes were allocated. registered is INSCRITOS. votes sums listed gubernatorial candidates and other votes, excluding invalid and blank responses. PNP, PPD and PIP are vote counts for the respective ballot candidates. Columns ending in _pct give shares of votes. Other parties and independents remain in the denominator. Candidacies and alliances change. Special reporting codes are excluded because ballots cannot be attributed to residential units. Increasing use of those channels affects comparisons. Do not interpret these data as local turnout.

The 14 survey measures are percentages interpolated to the 2010 footprint. Use five-year Puerto Rico Community Survey windows ending 2011, 2015, 2019 and 2023. All voting districts participate in weighting before subsetting. The first three windows use 2010 block assignments. The last uses unambiguously matched 2020 internal block points in the 2010 footprints. Normalize matched weights within block group, using voting-age population for education and labor (total population fallback) and total residents otherwise. Population weights approximate the distribution of households. Sampling and allocation uncertainty are not included.

- education is degree attainment at bachelor level or higher among ages 25+ (B15002 or B15003). seniors and youth are ages 65+ and under 18 (B01001).
- unemployment and labor are unemployment among the civilian labor force and labor force participation among ages 16+ (B23025).
- owners, vacancy and alone are percentages of occupied units owner-occupied, housing units vacant and households with one person (B25003, B25002, B11001).
- low, middle, upper and high are household shares below $25k, $25k to below $50k, $50k to below $100k and at least $100k in each survey end year's dollars (B19001). poverty and deep are the shares below 100% and 50% of the poverty threshold (C17002).

## Sources

- https://www2.census.gov/geo/tiger/TIGER2010/VTD/2010/
- https://github.com/mggg-states/PR-shapefiles/tree/0f5051f03722d99b99739f2d9b5d96a9acbdbe42
- https://www.arcgis.com/home/item.html?id=bd5887715f6d42adaacb14fce634ca5d
- https://electionspuertorico.org/datos/2012/ and equivalent directories for 2016, 2020 and 2024
- https://electionspuertorico.org/datos/2020/PR2020TV.zip
- https://www.arcgis.com/home/item.html?id=1c70329c8c3446ef8dd275b6c33d92b6 (example of 114 third-party views, election vintage unconfirmed)
- https://www2.census.gov/programs-surveys/acs/summary_file/

Run python build.py followed by python package.py from the project root. The source archive includes the screening script, build pipeline and separate research files.
