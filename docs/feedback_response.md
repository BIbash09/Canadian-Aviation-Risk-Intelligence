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
