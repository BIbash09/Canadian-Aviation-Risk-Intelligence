# Instructor feedback tracker

All implementation items are **pending evidence**. Creating this tracker does not resolve the feedback.

| ID | Feedback | Planned response | Proposed lead | Evidence required |
| --- | --- | --- | --- | --- |
| F1 | Reporting reliability and activity differences | Profile consistency over time; fit models on 2001–2025, after the 2000–2001 reporting change; use no movement denominator, because public movement tables cover only airports with NAV CANADA services and other selected airports, and 22.74% of reports have no aerodrome; call counts reports, never risk | Bishal / Bibash | Coverage tables, missingness by period, the decision of 2026-11-15 and the limitation stated in the report |
| F2 | Classification versus severity | Verify binary target, unknowns, predictor availability and imbalance | Milan | Target specification, feature eligibility register, class counts |
| F3 | Stronger anomaly framework | Account for seasonality, airport differences, sparse series and alert burden | Milan | Monitoring specification, rolling evaluation and alert-review log |
| F4 | Integration without duplication | Verify table grain, keys, cardinality and distinct counts before/after joins | Bibash | Relationship diagram, key checks, unmatched rows and reconciliation |
| F5 | Prioritize analytical methods | Complete core EDA, count analysis, classification and monitoring before extensions | All | Prioritized backlog and recorded scope decisions |
| F6 | Evaluation and practical interpretation | Freeze time-based split and benchmarks; report uncertainty and decision relevance | Milan / Atish | Evaluation protocol, benchmark results and recommendations tied to evidence |

For each completed item, add the actual issue/PR, result file and reviewer. Retain unresolved caveats in the final report.
