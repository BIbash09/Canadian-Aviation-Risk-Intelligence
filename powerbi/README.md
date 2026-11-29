# Power BI dashboard (issue #42)

Owner: Atish · Reviewer: Bibash · Spec: `docs/dashboard_wireframe.md`

Four pages built in Power BI Desktop from the PostgreSQL database `cadors` (snapshot downloaded 2026-10-15). Every page shows report counts, not risk, and carries the snapshot date. The `.pbix` file is kept outside the repository and is not committed; no exported data is committed.

## Data source and model

Get Data → PostgreSQL database, server `localhost`, database `cadors`, Import mode.

| Table in Power BI | Source | Grain |
|---|---|---|
| `occurrence` | `analytics.occurrence` | one row per report |
| `occurrence_category` | `core.occurrence_category` | one row per category label on a report |
| `rq3_panel` | `analytics.rq3_panel` | aerodrome × category × month, zero months included (decision 5) |
| `rq3_flags` | `analytics.rq3_flags` | aerodrome × category × month, 2019–2025: observed, expected, 99% upper limit, flag |
| `calendar` | built in DAX | one row per month, 1964-01 to 2026-12 |
| `aerodrome` | built in DAX | one row per aerodrome, shared by `rq3_panel` and `rq3_flags` |
| `rq3_category` | built in DAX | one row per category, shared by `rq3_panel` and `rq3_flags` |

Relationships:
- `occurrence_category[cadorsnumber]` → `occurrence[cadorsnumber]` (many-to-one, cross-filter both)
- `occurrence[month]` → `calendar[Month]` (many-to-one)
- `rq3_panel[month]` → `calendar[Month]` (many-to-one)
- `rq3_flags[month]` → `calendar[Month]` (many-to-one)
- `aerodrome[aerodrome_id]` → `rq3_panel[aerodrome_id]` and `rq3_flags[aerodrome_id]` (one-to-many)
- `rq3_category[category]` → `rq3_panel[category]` and `rq3_flags[category]` (one-to-many)

Auto date/time is turned off. Staging tables are not loaded.

```DAX
calendar =
FILTER (
    ADDCOLUMNS (
        CALENDAR ( DATE ( 1964, 1, 1 ), DATE ( 2026, 12, 31 ) ),
        "Month", [Date],
        "Year", YEAR ( [Date] ),
        "Month of year", MONTH ( [Date] ),
        "Month name", FORMAT ( [Date], "MMM" )
    ),
    DAY ( [Date] ) = 1
)

aerodrome = DISTINCT ( UNION ( DISTINCT ( rq3_panel[aerodrome_id] ), DISTINCT ( rq3_flags[aerodrome_id] ) ) )

rq3_category = DISTINCT ( UNION ( DISTINCT ( rq3_panel[category] ), DISTINCT ( rq3_flags[category] ) ) )
```

## Measures

```DAX
Reports = DISTINCTCOUNT ( occurrence[cadorsnumber] )
Accident reports = CALCULATE ( [Reports], occurrence[is_accident] = TRUE () )
Accident share = DIVIDE ( [Accident reports], [Reports] )
Reports (complete years) = CALCULATE ( [Reports], occurrence[in_complete_year] = TRUE () )
Panel reports = SUM ( rq3_panel[reports] )
No aerodrome share = DIVIDE ( CALCULATE ( [Reports], ISBLANK ( occurrence[aerodrome_id] ) ), [Reports] )
No aircraft share = DIVIDE ( CALCULATE ( [Reports], occurrence[n_aircraft] = 0 ), [Reports] )
Outside Canada share = DIVIDE ( CALCULATE ( [Reports], occurrence[in_canada] == FALSE () ), [Reports] )
Unknown country share = DIVIDE ( CALCULATE ( [Reports], ISBLANK ( occurrence[in_canada] ) ), [Reports] )
Reports before 1993 = CALCULATE ( [Reports], occurrence[year] < 1993 )
Observed reports = SUM ( rq3_flags[observed_reports] )
Expected reports = SUM ( rq3_flags[expected_reports] )
Upper limit = SUM ( rq3_flags[upper_limit] )
Months warranting review = COALESCE ( CALCULATE ( COUNTROWS ( rq3_flags ), rq3_flags[flag] = TRUE () ), 0 )
```

`Outside Canada share` uses `==` so that reports with an unknown country are not counted as outside Canada.

## Reconciliation

| Check | Power BI | Source |
|---|---|---|
| All reports | 407,168 | 407,168 (`sql/04_reconciliation.sql`) |
| Reports 1993–2025 | 394,191 | 394,191 |
| 2025 reports / accidents | 23,383 / 207 | 23,383 / 207 |
| No aerodrome | 22.74% | 22.74% |
| Outside Canada | 1.43% | 1.43% |
| RQ3 months that warrant review, test 2022–2025 | 1,268 | 1,268 (`analytics.rq3_flags`) |
| RQ3 flags, tuning 2019–2021 | 732 | 732 |
| CYAB × ATM/CNS, Dec 2025 (observed / expected / limit) | 24 / 5.00 / 23 | 24 / 4.997 / 23 |

## Pages

### Page 1. Overview
Cards (reports, accident reports, accident share), reports per year and per month, slicers for year (1993–2025), Transport Canada region and in Canada (yes/no/unknown).

![Overview](page1_overview.jpeg)

### Page 2. Categories and seasonality
Top 15 categories, month-of-year profile for the selected category (Bird by default), small multiples by year for Bird, Medical and the two runway incursion labels (November 2013 recoding). The category slicer filters only the month-of-year profile.

![Categories](page2_categories.jpeg)

### Page 3. Airport and category months that warrant review (RQ3)
Card with the number of months that warrant review in the test period (1,268). Line chart of observed reports for the selected aerodrome and category (2001–2025), with the expected level and the 99% upper prediction limit from 2019. Table of every month that warrants review in 2022–2025 across all aerodromes (aerodrome, category, month, observed, expected, upper limit), sorted by month or category, never by count. The aerodrome and category slicers filter only the chart; the month range filters everything.

Model: Poisson or negative binomial per aerodrome–category series, tuned on 2019–2021, tested on 2022–2025; a month warrants review when observed reports exceed the upper limit. Wording on the page: "A flag is a prompt to look closer, not a finding that an airport is unsafe." and "Small airports have few reports, so their monthly counts vary a lot."

![Airport months](page3_airport_months.jpeg)

### Page 4. Data quality and limitations
Empty-field share by year (1993–2025) and cards for no aerodrome (22.74%), no aircraft details (27.40%), outside Canada (1.43%) and reports before 1993 (8). Text covers CADORS being preliminary (TSB is the official source), the 2000–2001 reporting change, and the snapshot date.

![Data quality](page4_data_quality.jpeg)

## Changes from the wireframe
- `analytics.airport_category_month` is replaced by `analytics.rq3_panel` (observed counts) and `analytics.rq3_flags` (model results).
- Page 3 uses shared `aerodrome` and `rq3_category` tables so one slicer filters both RQ3 tables.
- Page 3 uses a month range slicer and no year slicer.
- Page 3 has no separate flag column: the table lists only months that warrant review, as its title states.
- Page 4 shows reports before 1993 (8), matching the 1993–2025 describe window, instead of before 1992 (4).
- Page 4 adds a no-aircraft-details card.