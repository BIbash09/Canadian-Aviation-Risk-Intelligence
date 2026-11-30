# 2. Data Collection and Preparation

*Evidence: `data/source_manifest.csv`, `notebooks/01_data_profiling.ipynb` and `docs/profiling/`, `docs/data_quality_initial.md`, `sql/01` to `sql/05`, `docs/sql_integration.md` and `agile/decision_log.md`.*

## 2.1 Source and licence

The project uses one data source: the Civil Aviation Daily Occurrence Reporting System (CADORS), published by Transport Canada as open data under the Open Government Licence – Canada (Transport Canada, 2026). CADORS holds the initial reports of aviation occurrences received by Transport Canada; the reports are preliminary and may be corrected later (Reid, 2021). The data are published as five linked CSV files (Table 2.1).

We did not add aircraft-movement data. Public movement tables cover only airports with NAV CANADA services and some other airports, and 22.74% of CADORS reports have no aerodrome (decision log, 2026-11-15). Every number in this report is therefore a count of reports, never a rate or a measure of risk.

**Table 2.1**
*The five CADORS files in the registered snapshot*

| File | Content | Rows | Size (bytes) | SHA-256 (first 12 characters) |
|---|---|---:|---:|---|
| `CADORS_Occurrence_Information.csv` | One row per report | 407,168 | 98,580,348 | `fe7ddded7b6d` |
| `CADORS_Occurrence_Category.csv` | Category labels of each report | 562,134 | 33,509,030 | `4b837edad59f` |
| `CADORS_Occurrence_Event_Information.csv` | Events of each report | 196,743 | 13,135,877 | `999c62f0efff` |
| `CADORS_Aircraft_Information.csv` | Aircraft involved | 331,621 | 91,105,307 | `c5d12d7e8264` |
| `CADORS_Aircraft_Event_Information.csv` | Events of each aircraft | 432,533 | 30,874,963 | `5ee01d85fc74` |

## 2.2 Snapshot and checksums

The five files were downloaded together on 2026-10-15 and registered in `data/source_manifest.csv` with their size, SHA-256 checksum and licence. The newest report is dated 2026-10-05, so 2026 is a partial year (finding F-02). The snapshot is frozen: corrections that Transport Canada makes after the download are not included.

The loader (`scripts/load_staging.py`) refuses any file whose checksum differs from the manifest, so the database holds exactly the registered files. In Sprint 2 we found that the team no longer had the registered copies of two files (`CADORS_Aircraft_Information.csv` and `CADORS_Occurrence_Category.csv`); the copies we had came from other download dates. The database had been loaded from the registered files, and its row counts still match Table 2.1, so the team shared a copy of that database instead of the CSV files (decision log, 2026-11-26). Every result in this report comes from that database.

## 2.3 Profiling findings

`notebooks/01_data_profiling.ipynb` profiled every column and every link between the files; its tables are in `docs/profiling/` and its twelve findings in `docs/data_quality_initial.md`. Table 2.2 lists the findings that changed the design.

**Table 2.2**
*Profiling findings that changed the design*

| Finding | What we found | What we did |
|---|---|---|
| F-01, F-02 | The yearly series is complete from 1993 to 2025; 8 reports are dated earlier and 2026 is partial | Describe the complete years 1993–2025 |
| F-03 | 22.74% of reports have no aerodrome | Keep them as their own group; never assign them to the nearest airport |
| F-04 | 1.43% of reports occurred outside Canada, and the country is empty for 1.04% | Models use reports that occurred in Canada |
| F-05 | A report carries 1.38 category labels on average; joining four tables returns 1.80 rows per report | Count reports from one row per report |
| F-06 | 7.44% of reports involve two or more aircraft | RQ2 uses single-aircraft reports |
| F-08 | Reports grew from 3,083 in 1993 to 23,383 in 2025 | Treat counts as reporting volume, not risk |
| F-09 | The aircraft ID is decimal text in one file and a whole number in another | Store it as a number, so aircraft events match their aircraft |
| F-10 | Reporting practice changed in 2000–2001 (Figure 2.1) | Fit models on 2001–2025 |
| F-11 | Fatalities and injuries are stored as decimal text | Convert them to numbers; never use outcome fields as predictors |

**Figure 2.1**
*Share of empty fields by year*

![Share of empty fields by year](../figures/empty_share_by_year.png)

*Note.* The aerodrome field is empty for 54.9% of reports in 2000 but 13.5% in 2001, which marks the change in reporting practice (finding F-10).

## 2.4 Integration and keys

The files are loaded into PostgreSQL in three layers (Table 2.3). Each script can be rerun; it drops and rebuilds its own tables (`docs/sql_integration.md`).

**Table 2.3**
*Database layers*

| Layer | Content | Built by |
|---|---|---|
| `staging` | The five files exactly as published, every column as text | `scripts/load_staging.py` |
| `core` | Typed tables with a primary key, and a foreign key from every child table to its report | `sql/02_core.sql` |
| `analytics` | `analytics.occurrence`: one row per report with the derived fields used by the analyses; `analytics.rq3_panel`: monthly report counts per aerodrome and category | `sql/03_analytics.sql`, `sql/05_rq3_panel.sql` |

The report number (`cadorsnumber`) is the key that links the files. Aircraft events link to their aircraft through the aircraft ID, stored as a number because of finding F-09. Decimal text such as `0E-18` is converted to whole numbers, and empty text becomes NULL. Registration, flight number, operator and owner stay in `staging`; `core`, `analytics` and every output leave them out, so no aircraft or operator can be identified in our results.

## 2.5 Validation and reconciliation

`sql/01_staging_checks.sql` checks the raw files, and `sql/04_reconciliation.sql` checks that no report is lost or counted twice between the layers (Table 2.4).

**Table 2.4**
*Validation results on the registered snapshot*

| Check | Result |
|---|---|
| One row per report | 407,168 rows, 407,168 distinct report numbers |
| Repeated keys in the four child tables | 0 |
| Child rows without a report (five links) | 0 |
| Aircraft events matched to their aircraft | 432,533 of 432,533 (0 if the ID is compared as text) |
| Reports in `staging`, `core` and `analytics` | 407,168 in each |
| Child rows in `staging`, `core` and `analytics` | Identical for all four child tables |
| Accident reports | 10,026 (2.46% of reports) |
| Rows returned by joining four tables without care | 732,911, against 407,168 reports |

## 2.6 Study populations and exclusions

Each research question uses the reports that fit its design (decision log, 2026-11-14). Table 2.5 shows each step and its count.

**Table 2.5**
*Study populations*

| Step | Count | Used for |
|---|---:|---|
| All reports in the snapshot | 407,168 reports | Data checks |
| Complete years 1993–2025 (8 earlier reports and 12,969 from the partial year 2026 left out) | 394,191 reports | RQ1a description |
| 2001–2025, after the reporting change | 365,026 reports | Modelling window |
| RQ2: occurred in Canada, exactly one aircraft | 224,522 reports | Training 151,580; validation 26,573; test 46,369 |
| RQ3: occurred in Canada, with an aerodrome and a category label | 410,883 report–category labels | RQ3 panel (a report with two labels counts once in each series) |

The RQ3 panel holds 11,857 aerodrome–category series and 2,567,460 series-months, 92.9% of them with no report; 2,046 series have at least 12 reports in 2001–2018 and are monitored (Section 5).

## 2.7 Limitations of the data

- CADORS reports are preliminary. The snapshot freezes them as they were on 2026-10-15, and later corrections are not included.
- Without movement data, counts show how much was reported, not how risky an airport or a period was.
- Reports without an aerodrome (22.74%) cannot enter the aerodrome-level analysis of RQ3.
- Category labels are assigned by Transport Canada, and a report can carry several of them.

## References

Reid, S. (2021). The Civil Aviation Daily Occurrence Reporting System (CADORS). *Aviation Safety Letter*, Issue 2/2021. Transport Canada. https://tc.canada.ca/en/aviation/publications/aviation-safety-letter/issue-2-2021/civil-aviation-daily-occurrence-reporting-system-cadors

Transport Canada. (2026). *Civil Aviation Daily Occurrence Reporting System (CADORS)* [Data set]. Government of Canada Open Government Portal. Retrieved October 15, 2026, from https://open.canada.ca/data/en/dataset/a348c1d1-2392-4595-b5e2-c6a244a7e87f