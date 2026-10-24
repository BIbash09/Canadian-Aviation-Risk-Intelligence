# Initial data-quality worksheet

**Status: CADORS data has been initially profiled. Review the baseline metrics below.**

## Table inventory

| Actual filename | One row represents | Full row count | Candidate key | Key nulls / repeats | Date coverage |
| --- | --- | --- | --- | --- | --- |
| CADORS_Occurrence_Information.csv | one occurrence report | 407593 | CADORS number | 0/0 | 1964-2026 |
| CADORS_Occurrence_Category.csv | one category tag on a report | 562651 | CADORS number | 0/155090 | 1964-2026 |
| CADORS_Occurrence_Event_Information.csv | one occurrence-level event | 196929| CADORS number | 0/35462 | 1964-2026 |
| CADORS_Aircraft_Information.csv | one aircraft involved | 331971 | CADORS number | 0/36087 | 1964-2026 |
| CADORS_Aircraft_Event_Information.csv | one aircraft-level event | 432924 | CADORS number | 0/157387 | 1964-2026 |

## Required checks

- [x] Delimiter/encoding verified: comma-delimited; utf-8-sig (falls back to cp1252 in loader).
- [x] Missing values counted per field, overall and by year (Part C heatmap).
- [x] Identifiers preserved as strings before any conversion.
- [x] Exact repeats vs legitimate child records: No full-row duplicates detected; multiple records sharing a CADORS number represent distinct attributes.
- [x] Status values inspected: Accident/Incident; accident share **2.46%** .
- [x] Coverage and missingness assessed by month/year (**1964 - 2023**; final year partial).
- [x] Foreign-key match rates child-to-parent: **100%**.
- [x] Cardinality established: occurrence 1 : N category/event/aircraft (join multiplies rows).
- [x] Distinct occurrence counts reconciled after each proposed join (counts from occurrence table only).
- [ ] Observed-zero vs missing coverage for RQ3 panel: deferred to Week 3 panel build (decision logged).
- [ ] Movement-data compatibility: owned by issue #5 (Bibash/Bishal), not started.
- [ ] Coding-change scan across years: to verify Week 3 on a recent window.

## Findings register

| ID | Finding (observed) | Evidence | Affected RQ | Treatment | Status |
| --- | --- | --- | --- | --- | --- |
| F&#8209;01 | Coverage starts **1964**; pre-start rows are late-filed old events | Part C yearly table | RQ1a, RQ3 | Use systematic window only; state start year in all outputs | Open |
| F-02 | Final year **2026** is partial (snapshot date) | Part C yearly table | all | Exclude/flag partial year in trends and models | Open |
| F-03 | ~23% reports lack aerodrome | Part C missingness | RQ1a, RQ3 | Keep as own group; never impute to nearest airport | Open |
| F-04 | ~2.5% of reports outside Canada (province holds foreign states) | Part C value scan | RQ1a, RQ3 | Study-population gate per project_scope; report filter choice | Open |
| F-05 | Reports carry avg 1.38 category tags; child joins multiply rows | Part B fan-out check | all | Occurrence-level counts from occurrence table only | Open |
| F-06 | **7.44%** occurrences have & >1 aircraft row | Part C evidence | RQ2 | One-row-per-occurrence strategy needed (issue #4) | Open |
| F-07 | Unparsed occurrence dates: **0%** | Part C | all | Investigate before trusting monthly counts | Open |
| F-08 | Reporting volume grew ~6-7x since 1993 (reporting artefact, not risk) | Part C yearly plot | RQ1a, RQ3 | Compare within eras / use rates only after issue #5 | Open |
