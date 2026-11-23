# Initial data-quality worksheet

**Status:** profiled on the registered snapshot (`data/source_manifest.csv`, downloaded 2026-10-15) with `notebooks/01_data_profiling.ipynb`. Numbers updated 2026-10-29; evidence files are in `docs/profiling/`.

## Table inventory

| Actual filename | Snapshot SHA-256 (first 12) | One row represents | Full row count | Candidate key | Key nulls / repeats | Date coverage |
| --- | --- | --- | --- | --- | --- | --- |
| CADORS_Occurrence_Information.csv | fe7ddded7b6d… | one occurrence report | 407,168 | `cadorsnumber` | 0 / 0 | 1964-06-09 to 2026-10-05; continuous from 1992 |
| CADORS_Occurrence_Category.csv | 4b837edad59f… | one category label on a report | 562,134 | `cadorsnumber` + `occurrence_category_etxt` | 0 / 0 | via `cadorsnumber` |
| CADORS_Occurrence_Event_Information.csv | 999c62f0efff… | one occurrence-level event on a report | 196,743 | `cadorsnumber` + `event_name_enm` | 0 / 0 | via `cadorsnumber` |
| CADORS_Aircraft_Information.csv | c5d12d7e8264… | one aircraft involved in a report | 331,621 | `aircraftnumber` (record ID, after conversion) | 0 / 0 | via `cadorsnumber` |
| CADORS_Aircraft_Event_Information.csv | 5ee01d85fc74… | one event for one aircraft, in sequence | 432,533 | `aircraftnumber` + `event_seq_num` | 0 / 0 | via `cadorsnumber` |

## Required checks

- [x] Delimiter and encoding verified: comma-delimited, UTF-8 with a byte-order mark; every record read (pandas stops on a malformed line; none found).
- [x] Missing values counted per field, overall and by year (`column_profile.csv`, `empty_share_by_year.csv`).
- [x] Identifiers preserved as text before any conversion; `aircraftnumber` converted from decimal text to whole numbers for joining (finding F-09).
- [x] Exact repeats vs legitimate child records: no exact duplicate rows in any table; every table's full key is unique (`key_checks.csv`).
- [x] Status values inspected: `occurrencetypedescriptione` holds Accident (10,026) and Incident (397,142), no blanks; accident share 2.46%.
- [x] Coverage by year: yearly series continuous from 1992; complete years 1993–2025; 2026 partial (10 months).
- [x] Foreign-key matches child to parent: 0 orphan rows on all five links; every aircraft event's report agrees with its aircraft's report (`relationship_checks.csv`).
- [x] Cardinality established: report 1 : N categories, events and aircraft; aircraft 1 : N aircraft events (`cardinality.csv`).
- [x] Join multiplication measured: careless joins return 1.38 to 1.80 rows per report (`join_inflation.csv`); all counts use distinct `cadorsnumber`. Reconciliation in SQL follows in issue #13.
- [x] Observed zero vs missing coverage for the RQ3 monthly panel: decided on 2026-11-14 (zero from each pair's first report); the panel is built in issue #33.
- [x] Movement-data compatibility: issue #5, closed as not used (decision of 2026-11-15).
- [ ] Coding changes across years: field-level changes found (F-10); label-level changes still to check.

## Findings register

| ID | Finding (observed) | Evidence | Affected RQ | Treatment | Status |
| --- | --- | --- | --- | --- | --- |
| F-01 | Yearly series is continuous from 1992; 4 reports carry dates from 1964 to 1986 | `reports_per_year.csv` | RQ1a, RQ3 | Describe complete years 1993–2025; models use 2001–2025 (decision of 2026-11-14) | Closed |
| F-02 | Final year 2026 is partial (10 months, to 2026-10-05) | `reports_per_year.csv` | all | 2026 is left out of trends and models (decision of 2026-11-14) | Closed |
| F-03 | 22.74% of reports have no aerodrome | `summary_numbers.csv` | RQ1a, RQ3 | Keep as its own group; never impute to the nearest airport | Open |
| F-04 | 1.43% of reports occurred outside Canada; country empty for 1.04% | `country_counts.csv` | RQ1a, RQ3 | Models use reports that occurred in Canada (decision of 2026-11-14) | Closed |
| F-05 | Mean of 1.38 category labels per report; a careless four-table join returns 1.80 rows per report | `cardinality.csv`, `join_inflation.csv` | all | Occurrence-level counts from the occurrence table only, as distinct `cadorsnumber` | Open |
| F-06 | 7.44% of all reports have two or more aircraft rows (10.25% of reports that have any); 27.40% have none | `cardinality.csv` | RQ2 | One-row-per-occurrence rule needed (issue #4) | Open |
| F-07 | Every occurrence date parses (all `yyyy-mm-dd`, none empty) | notebook D1 | all | Monthly counts can use `occurrencedate` directly | Closed |
| F-08 | Reporting volume grew from 3,083 reports (1993) to 23,383 (2025): a reporting effect, not a measure of risk | `reports_per_year.csv` | RQ1a, RQ3 | Compare within eras; no rates, because movement data is not used (decision of 2026-11-15) | Closed |
| F-09 | `aircraftnumber` is a record ID written as decimal text in Aircraft Information (`521473.000000000000000000`) but as whole numbers in Aircraft Event (`521473`); compared as text, no aircraft event matches its aircraft | notebook B3, `relationship_checks.csv` | RQ2, SQL | Convert to whole numbers before any join (done in the notebook; required in SQL, issue #13) | Open |
| F-10 | Reporting practice changed around 2000–2001: `aornumber` empty for 85.5% of 2000 reports but 13.2% of 2001 reports; `aerodromeid` 54.9% to 13.5% | `empty_share_by_year.csv` | RQ1a, RQ1b | Models start in 2001, after the change (decision of 2026-11-14) | Closed |
| F-11 | `fatalities` and `injuries` are stored as decimal text (`0E-18`, `1.000000000000000000`) | `column_profile.csv` | RQ2, SQL | Convert to numbers before use; outcome fields, never predictors | Open |
| F-12 | One `cadorsnumber` contains a lowercase letter; no two report numbers differ only by letter case | notebook B4 | SQL | Compare keys exactly as text; no other action | Closed |
