# RQ1a Exploratory Data Analysis Findings (1993–2025)

> **Scope & Interpretation Note:** All figures below come from `analytics.occurrence` and `core.occurrence_category` in PostgreSQL (`407,168` total reports in the snapshot; `23,383` in 2025; **`394,191`** reports in 1993–2025, with 2026 marked partial). Because no aircraft-movement denominator is used, these counts reflect **CADORS reporting volume only, not risk or rates**.

## 1. Yearly Reporting Volume, Monthly Series, and Accident Share
Across 1993–2025, CADORS recorded **`394,191`** reports (`9,967` recorded as accidents, or `2.53%`), with annual and monthly volume stepping up sharply during the **2000–2001 reporting change** (from `3,463` reports/year in 1993–1999 to `14,954` reports/year in 2002–2025). Over the same periods, the share of reports marked as accidents fell from `11.35%` in 1993–1999 to `1.77%` in 2002–2025, which may reflect expanded reporting of non-accident occurrences alongside stable accident counts (`407`/year in 1993–1999 vs. `261`/year in 2002–2025).

## 2. Month-of-Year Profile
Calendar-month reporting volume rises from a winter low in **Feb** (**`25,963`** reports, `6.59%`) to a summer peak in **Jul** (**`42,668`** reports, `10.82%`). All twelve month-of-year totals reconcile exactly to the **`394,191`** reports recorded in 1993–2025.

## 3. Geographic Distribution and 15 Aerodromes With Most Reports
The **Prairie and Northern Region** accounts for the largest share of reports (**`125,448`**, `31.82%`), and **`97.53%`** (`384,441`) of reports occurred inside Canada versus **`2.47%`** (`9,750`) outside Canada or unassigned. Exactly **`22.78%`** (`89,812`) of reports have no recorded aerodrome, while the 10, 15, and 30 aerodromes with the most reports account for **`21.89%`**, **`26.26%`**, and **`36.14%`** of all 1993–2025 reports, respectively.

## 4. Top 15 Occurrence Categories Over Time
The 15 most frequent category labels—led by **Other** (`135,362` reports, `34.34%`), **ATM/CNS** (`102,178` reports, `25.92%`), and **System/component failure or malfunction [non-powerplant]** (`54,998` reports, `13.95%`)—capture the highest-volume reporting labels across 1993–2025 (`rq1a_top15_categories.csv`). Comparing pre-2000 (`1993–1999`) against post-transition years (`2002–2025`) in `rq1a_top15_categories_yearly.csv`, **`ATM/CNS`** grew from `2,509` reports (`10.35%` of period reports) to `98,192` reports (`27.36%`), and **`Other`** grew from `6,525` reports (`26.92%`) to `123,493` reports (`34.41%`).

## 5. Co-Occurring Category Pairs (Lift > 1, ≥ 100 Reports)
Among **`72`** category pairs with at least 100 co-occurrences and lift above 1.0, the strongest positive association is **Controlled flight into or toward terrain + Loss of control - inflight** (lift = **`51.713`**, support = `0.1114%`, `439` reports), followed by **Evacuation + Fire/smoke (non-impact)** (lift = **`46.898`**, support = `0.0581%`, `229` reports). These co-occurrences reflect linked multi-label reporting on individual occurrences rather than independent random assignment.
