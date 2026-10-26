# Instructor feedback tracker

All implementation items are **pending evidence**. Creating this tracker does not resolve the feedback.

| ID | Feedback | Planned response | Proposed lead | Evidence required |
| --- | --- | --- | --- | --- |
| F1 | Reporting reliability and activity differences | Profile consistency over time; test compatible movement denominators; distinguish reported frequency from risk | Bishal / Bibash | Coverage tables, missingness by period, denominator crosswalk and exclusions |
| F2 | Classification versus severity | Verify binary target, unknowns, predictor availability and imbalance | Milan | Target specification, feature eligibility register, class counts |
| F3 | Stronger anomaly framework | Account for seasonality, airport differences, sparse series and alert burden | Milan | Monitoring specification, rolling evaluation and alert-review log |
| F4 | Integration without duplication | Verify table grain, keys, cardinality and distinct counts before/after joins | Bibash | Relationship diagram, key checks, unmatched rows and reconciliation |
| F5 | Prioritize analytical methods | Complete core EDA, count analysis, classification and monitoring before extensions | All | Prioritized backlog and recorded scope decisions |
| F6 | Evaluation and practical interpretation | Freeze time-based split and benchmarks; report uncertainty and decision relevance | Milan / Atish | Evaluation protocol, benchmark results and recommendations tied to evidence |

For each completed item, add the actual issue/PR, result file and reviewer. Retain unresolved caveats in the final report.
# Part C reference findings (external anchors, NOT project data)

we have Use these only to sanity-check that our official file run smoothly.
Source of anchors: independent
cleaned summary of the same Transport Canada CADORS release (Zenodo DOI 10.5281/zenodo.23023436,
Canada-only, snapshot 2026-09-28). our official snapshot is worldwide and differently
dated, so we are expecting small differences. we have Investigated larger gaps; never force a match.

- Total reports ~406,322 (1993-2026 YTD); accidents 10,016 (~2.47%); fatalities 2,629.
- Systematic coverage starts 1993 (a handful of pre-1993 rows are late-filed old events).
- ~2.5% of reports occur outside Canada (province field contains foreign states).
- ~1.4 category tags per occurrence; ~1,437 distinct aerodromes.
- Approximate national totals (Canada, all categories): 1993 ~3,300; 2019 ~19,300;
  2020 ~12,700 (COVID dip); 2024 ~23,000; 2025 ~22,300; 2026 YTD ~12,100 (partial - exclude from trends).
- Filing year (report number) can differ from occurrence year (about 0.2% of reports,
  mostly December events filed in January) - group by occurrence date, not report number.

Official files for provenance (recorded in data/source_manifest.csv by Bibash):
Official files for provenance (recorded in data/source_manifest.csv by Bibash):
| Table| URL|
| ---------------------------- | ------------------------------------------------------------------------- |
| Occurrence Information       | `https://opendatatc.tc.canada.ca/CADORS_Occurrence_Information.csv`       |
| Occurrence Category          | `https://opendatatc.tc.canada.ca/CADORS_Occurrence_Category.csv`          |
| Occurrence Event Information | `https://opendatatc.tc.canada.ca/CADORS_Occurrence_Event_Information.csv` |
| Aircraft Information         | `https://opendatatc.tc.canada.ca/CADORS_Aircraft_Information.csv`         |
| Aircraft Event Information   | `https://opendatatc.tc.canada.ca/CADORS_Aircraft_Event_Information.csv`   |

Licence: Open Government Licence - Canada.
Manual: TP 4044 (5th ed., 2025). Context: Aviation Safety Letter, Issue 2/2021
(~16,750 reports/year average 2016-2020; ~80% from NAV CANADA; data are preliminary).
