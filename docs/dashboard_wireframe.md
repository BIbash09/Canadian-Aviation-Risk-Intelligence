# Dashboard wireframe (issue #14)

**Owner:** Atish · **Reviewer:** Bishal · **Status:** built (see `powerbi/README.md` for the model, measures, reconciliation and screenshots).

The dashboard has four focused pages (feedback F5). Every page shows report counts, never risk (feedback F1); it never ranks an airport, aircraft or operator as unsafe; and it shows the snapshot date.

## Data source and model

Power BI Desktop (Windows) reads the PostgreSQL tables built in issue #13: **Get Data → PostgreSQL database**, server `localhost`, database `cadors`. Import mode is enough.

| Table | Grain | Use |
|---|---|---|
| `analytics.occurrence` | one row per report | main fact table: dates, accident flag, aerodrome, region, child-row counts |
| `core.occurrence_category` | one row per category label on a report | bridge to filter by category |
| `analytics.rq3_panel` | aerodrome × category × month | observed counts for the airport page (RQ3), zero months included |
| `analytics.rq3_flags` | aerodrome × category × month, 2019–2025 | expected reports, 99% upper limit and flag for the airport page (RQ3) |
| `calendar` (built in Power BI) | one row per month | time axis and slicers |
| `aerodrome`, `rq3_category` (built in Power BI) | one row per aerodrome / category | shared slicers for both RQ3 tables |

- **Relationships:** `core.occurrence_category[cadorsnumber]` → `analytics.occurrence[cadorsnumber]` (many-to-one, cross-filter both ways); `analytics.occurrence[month]`, `analytics.rq3_panel[month]` and `analytics.rq3_flags[month]` → `calendar[Month]`; `aerodrome` and `rq3_category` filter both RQ3 tables.
- **Machine without the database:** export the tables to CSV with `\copy` and import those files. Never commit exported data.

## Measures (always distinct reports)

```DAX
Reports = DISTINCTCOUNT ( occurrence[cadorsnumber] )
Accident reports = CALCULATE ( [Reports], occurrence[is_accident] = TRUE () )
Accident share = DIVIDE ( [Accident reports], [Reports] )
Reports (complete years) = CALCULATE ( [Reports], occurrence[in_complete_year] = TRUE () )
```
The full list of measures, including the RQ3 and data-quality measures, is in `powerbi/README.md`.

Before publishing, check that `[Reports]` in a card equals the SQL count for the same filter (`sql/04_reconciliation.sql`): 407,168 for all reports, and for example 23,383 for 2025.

## Page 1. Overview: how has reporting changed?

- **Question:** how many reports are filed each year and month, and what share are recorded as accidents? (RQ1a)
- **Visuals:**
  - Cards: Reports, Accident reports, Accident share (complete years by default).
  - Column chart of reports per year (the partial year 2026 is outside the default range).
  - Line chart of reports per month.
- **Slicers:** year range (default 1993–2025), Transport Canada region, in Canada (yes/no/unknown).
- **Wording:** "Reports filed in CADORS. Counts reflect reporting volume, not underlying risk."

## Page 2. Categories and seasonality

- **Question:** which categories are reported most, and does a category follow the calendar? (RQ1a, RQ1b)
- **Visuals:**
  - Bar chart of reports by category label (top 15).
  - Month-of-year profile (January to December) for the selected category, for example Bird.
  - Small multiples of a few categories by year (Bird, Medical and the two runway incursion labels).
- **Slicers:** category, year range.
- **Wording:** "A report can carry several category labels, so category totals add up to more than the number of reports."

## Page 3. Airport and category months that warrant review (RQ3)

- **Question:** which airport–category months are well above their own expected level?
- **Visuals:**
  - Table of aerodrome, category and month, with observed reports, expected reports and upper prediction limit; it lists only the months that warrant review, as its title states.
  - Line chart of the selected pair's history: observed, expected and the 99% upper limit.
- **Built from `analytics.rq3_flags`:** 1,268 months warrant review in the test years 2022–2025 (model tuned on 2019–2021). The table lists only these months, sorted by month or category, never by count.
- **Slicers:** aerodrome, category, month range.
- **Wording:**
  - "A flag is a prompt to look closer, not a finding that an airport is unsafe."
  - "Small airports have few reports, so their monthly counts vary a lot."

## Page 4. Data quality and limitations

- **Question:** how reliable is each field over time, and what must a reader keep in mind?
- **Visuals:** a heatmap of empty-field share by year (as in `reports/figures/empty_share_by_year.png`), plus cards for:
  - reports without an aerodrome (22.74%);
  - reports outside Canada (1.43%);
  - reports dated before 1993 (8), outside the describe window 1993–2025;
  - reports without aircraft details (27.40%).
- **Text:**
  - CADORS reports are preliminary and may change; the TSB is the official source for accident investigations.
  - Reporting practice changed around 2000–2001.
  - Snapshot downloaded 2026-10-15 (Open Government Licence – Canada).

## Screenshots

Screenshots of the built pages are in `powerbi/`: `page1_overview.jpeg`, `page2_categories.jpeg`, `page3_airport_months.jpeg`, `page4_data_quality.jpeg`.

## Review checklist

- [x] Every measure counts distinct reports; card totals match the SQL reconciliation.
- [x] No page ranks or labels airports, aircraft or operators as unsafe; flags read "warrants review".
- [x] Every page shows the snapshot date and the "reports, not risk" note.
- [x] Power BI Desktop access confirmed on a Windows machine (issue #6).
