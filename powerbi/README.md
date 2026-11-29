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
| `calendar` | built in DAX | one row per month, 1964-01 to 2026-12 |

Relationships:
- `occurrence_category[cadorsnumber]` → `occurrence[cadorsnumber]` (many-to-one, cross-filter both)
- `occurrence[month]` → `calendar[Month]` (many-to-one)
- `rq3_panel[month]` → `calendar[Month]` (many-to-one)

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
```

`Outside Canada share` uses `==` so that reports with an unknown country are not counted as outside Canada.

## Reconciliation (against `sql/04_reconciliation.sql`)

| Check | Power BI | SQL |
|---|---|---|
| All reports | 407,168 | 407,168 |
| Reports 1993–2025 | 394,191 | 394,191 |
| 2025 reports / accidents | 23,383 / 207 | 23,383 / 207 |
| No aerodrome | 22.74% | 22.74% |
| Outside Canada | 1.43% | 1.43% |

## Pages

### Page 1. Overview
Cards (reports, accident reports, accident share), reports per year and per month, slicers for year (1993–2025), Transport Canada region and in Canada (yes/no/unknown).

![Overview](page1_overview.jpeg)

### Page 2. Categories and seasonality
Top 15 categories, month-of-year profile for the selected category (Bird by default), small multiples by year for Bird, Medical and the two runway incursion labels (November 2013 recoding). The category slicer filters only the month-of-year profile.

![Categories](page2_categories.jpeg)

### Page 3. Airport months (RQ3): in progress
Currently shows the observed monthly counts from `analytics.rq3_panel` with aerodrome, category and month range slicers, and the banner "Expected levels and flags are added after the model is evaluated." Expected reports, the upper prediction limit and the "warrants review" flag will be added from `analytics.rq3_flags` in a follow-up PR.

### Page 4. Data quality and limitations
Empty-field share by year (1993–2025) and cards for no aerodrome (22.74%), no aircraft details (27.40%), outside Canada (1.43%) and reports before 1993 (8). Text covers CADORS being preliminary (TSB is the official source), the 2000–2001 reporting change, and the snapshot date.

![Data quality](page4_data_quality.jpeg)

## Changes from the wireframe
- `analytics.airport_category_month` is replaced by `analytics.rq3_panel`.
- Page 4 shows reports before 1993 (8), matching the 1993–2025 describe window, instead of before 1992 (4).
- Page 4 adds a no-aircraft-details card.
- Page 3 uses a month range slicer and no year slicer.