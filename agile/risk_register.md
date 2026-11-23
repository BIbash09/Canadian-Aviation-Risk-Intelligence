# Initial risk register

These are anticipated risks, not observed dataset findings.

| Risk | Consequence | Response | Proposed lead |
| --- | --- | --- | --- |
| Reporting inconsistency or later revisions | Apparent trends or alerts may reflect reporting | Coverage profiling, sensitivity checks, snapshot caveat | Bishal |
| Many-to-many joins multiply rows | Distorted occurrence counts and model weights | Grain, cardinality and reconciliation checks | Bibash |
| Label leakage or undefined timing | Unrealistic classification performance | Feature eligibility specification and temporal evaluation | Milan |
| Rare accidents or sparse series | Unstable metrics, coefficients or alert thresholds | Quantify prevalence, uncertainty and minimum coverage | Milan |
| Movement denominator mismatch | Misleading normalized comparisons | Closed: no movement data is used, and counts are never shown as rates (decision of 2026-11-15) | Bibash |
| Excessive model scope | Incomplete validation and weak interpretation | Core methods first; extensions conditional | All |
| Power BI or database access unavailable | Delivery delay | Confirm team access early | Atish |
| Teammate access and native board incomplete | Collaboration may be delayed | Repository and issues exist; confirm team access and configure the Project | Bibash |
