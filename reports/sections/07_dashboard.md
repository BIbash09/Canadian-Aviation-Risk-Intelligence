# 7. Dashboard

The dashboard presents the results of RQ1 to RQ3 in four Power BI pages, built from the shared PostgreSQL database (snapshot downloaded 2026-10-15). Its design follows `docs/dashboard_wireframe.md`, and the full model, measures and checks are documented in `powerbi/README.md`. The `.pbix` file is kept outside the repository.

## 7.1 Purpose and design rules

The dashboard is meant for a safety analyst who wants to explore the reports, not for ranking airports or operators. Four rules apply to every page:

- It shows report counts, never risk. Every page carries the note "Reports filed in CADORS. Counts reflect reporting volume, not underlying risk." (feedback F1).
- It never ranks or labels an airport, aircraft or operator as unsafe. Tables are sorted by month or category, never by count.
- It shows the snapshot date and the licence (Open Government Licence – Canada).
- It has four focused pages instead of the five in the proposal (feedback F5).

## 7.2 Data model

Power BI imports four tables from the database: `analytics.occurrence` (one row per report), `core.occurrence_category` (one row per category label), `analytics.rq3_panel` (aerodrome × category × month, with zero months) and `analytics.rq3_flags` (the RQ3 model results for 2019–2025). A monthly calendar table and two small lookup tables for aerodrome and category are built in DAX, so that one slicer can filter both RQ3 tables. Every count measure counts distinct reports, so a report with several category labels is counted once.

## 7.3 Pages

**Page 1. Overview (RQ1a).** Cards for reports, accident reports and accident share, with charts of reports per year and per month. With the default selection (1993–2025) the page shows 394,191 reports, 9,967 accident reports and an accident share of 2.53%. Slicers filter by year, Transport Canada region and whether the occurrence was in Canada.

**Page 2. Categories and seasonality (RQ1a, RQ1b).** The top 15 category labels, a month-of-year profile for the selected category, and small multiples of four categories by year. With Bird selected, the profile peaks in August (about 5,000 reports, against about 500 in January). The small multiples show the November 2013 change from "Runway incursion – vehicle, aircraft or person" to "Runway Incursion", and the drop in 2020.

**Page 3. Airport and category months that warrant review (RQ3).** For the selected aerodrome and category, a line chart shows observed monthly reports (2001–2025) with the expected level and the 99% upper prediction limit from 2019. A card and a table list the 1,268 months in 2022–2025 where observed reports exceeded the upper limit, sorted by month or category, never by count. The page states that "A flag is a prompt to look closer, not a finding that an airport is unsafe" and that "Small airports have few reports, so their monthly counts vary a lot."

**Page 4. Data quality and limitations.** A heatmap of the share of reports with missing values by year, and cards for reports without an aerodrome (22.74%), without aircraft details (27.40%), outside Canada (1.43%) and dated before 1993 (8). The heatmap shows the reporting change around 2000–2001: the share without an aerodrome falls from 54.9% in 2000 to 13.5% in 2001. The page also states that CADORS reports are preliminary and that the Transportation Safety Board is the official source for accident investigations.

Figures 7.1 to 7.4 show the four pages (`powerbi/page1_overview.jpeg`, `powerbi/page2_categories.jpeg`, `powerbi/page3_airport_months.jpeg`, `powerbi/page4_data_quality.jpeg`).

## 7.4 Checks

Before the screenshots were taken, the dashboard values were compared with the SQL reconciliation (`sql/04_reconciliation.sql`) and with `analytics.rq3_flags`. All checks matched: 407,168 reports in total; 394,191 for 1993–2025; 23,383 reports and 207 accidents in 2025; 22.74% without an aerodrome; 1,268 months that warrant review in 2022–2025 and 732 in 2019–2021. One measure needed a fix during building: the first version of the "outside Canada" share also counted reports with an unknown country (2.47%), and the corrected version gives 1.43%.

## 7.5 Limitations

The dashboard inherits the limits of the data: it shows reports, not flights, so it cannot show rates or compare risk (section 6). It is a desktop file that must be refreshed from the database; it is not published online and does not update automatically. Page 3 shows the RQ3 results for 2019–2025 only, because the model was tuned on 2019–2021 and tested on 2022–2025.