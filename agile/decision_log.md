# Decision log

Entries are documented working choices, not invented meeting minutes or professor approvals.

| Date | Decision | Basis | Status |
| --- | --- | --- | --- |
| 2026-10-16 | Use the supplied seven-criterion, 70-point rubric | Current rubric screenshot | Incorporated in setup |
| 2026-10-16 | Retain eight weekly sprints from the submitted proposal | Proposal timeline | Actual work dates must still be recorded |
| 2026-10-16 | Prioritize count analysis, interpretable accident-status classification and monitoring | Instructor feedback on scope | Proposed for team/professor checkpoint |
| 2026-10-16 | Keep raw downloads outside Git and use checksums | Reproducibility and changing source snapshots | Setup convention |
| 2026-10-16 | Leave schema, study years and model thresholds undecided until profiling | No source tables inspected yet | Feasibility gate |
| 2026-10-16 | Use BIbash09/Canadian-Aviation-Risk-Intelligence and preserve the existing MIT licence | User supplied the new repository; access and licence verified | Repository accessible; setup PR pending review |
| 2026-11-14 | Describe complete years 1993–2025; model 2001–2025 | F-10 reporting change in 2000–2001; 2026 is partial | Agreed by Atish, Bibash, Bishal, Milan |
| 2026-11-14 | Models use reports that occurred in Canada | Airports and movement data are Canadian (F-04) | Agreed by Atish, Bibash, Bishal, Milan |
| 2026-11-14 | Seasonality series: the "Bird" category | One label per report, so it counts reports, not aircraft | Agreed by Atish, Bibash, Bishal, Milan |
| 2026-11-14 | Keep the RQ2 design in PR #18; labels "Low altitude operations" and "Unknown or undetermined" still open | Design already documented; Milan decides the labels by Nov 15 | Agreed by Atish, Bibash, Bishal, Milan |
| 2026-11-14 | RQ3: a month with no reports counts as 0 from the airport–category pair's first report | A count model must see the zeros | Agreed by Atish, Bibash, Bishal, Milan |
| 2026-11-15 | Use only the five CADORS files registered on Oct 15; no aircraft-movement data | Public movement tables cover only airports with NAV CANADA services and other selected airports, and 22.74% of reports have no aerodrome | Decided by Bibash |
| 2026-11-16 | RQ2: "Low altitude operations" and "Unknown or undetermined" are not used as predictors | Both describe the outcome, not conditions before it: "Low altitude operations" is defined as a collision or near collision with terrain or obstacles (63.9% accidents vs 2.46% overall), and "Unknown or undetermined" is assigned when there is not enough information to categorize the occurrence (34.6% accidents) | Decided by Milan |
| 2026-11-20 | RQ2: 21 context category labels are used as predictors (listed in `docs/evaluation_plan.md`, freeze item 5); "Other", "Undershoot/overshoot", "Abrupt manoeuvre" and "Evacuation" are excluded as ambiguous, and "Glider towing related events" and "Unintended flight in IMC" as too rare | Each kept label describes a condition at or before the start of the occurrence. In the training years (2001–2018, single-aircraft reports in Canada), none exceeds 25% accidents against a 3.34% base rate; counts are provisional (issue #35) | Decided by Milan, reviewed by Bishal |
| 2026-11-25 | RQ2: the test years 2022–2025 were scored once with the frozen design (`notebooks/04_rq2_classification.ipynb`) | The design was frozen first (`docs/evaluation_plan.md`), so the result is a fair test; data loaded from the CSV files because `sql/06` is not merged | Run by Milan |## 2026-11-26 — RQ1b Overdispersion Cutoff (1.2) and Alpha Calibration
- **Decision:** In `notebooks/03_rq1b_seasonality.ipynb`, switch from Poisson to Negative Binomial when the Poisson Pearson $\chi^2 / \text{df}$ statistic exceeds `1.2`, estimating $\alpha$ via Cameron-Trivedi auxiliary regression separately for each model specification (`primary`, `excluding 2020`, and `national monthly series`).
- **Why:** A cutoff of `1.2` flags meaningful extra-Poisson variance (`1.376` in our panel) without over-reacting to minor sampling noise around `1.0`, while Cameron-Trivedi estimation avoids the upward bias of naive uncentered moment ratios on zero-heavy aerodrome-month cells and prevents panel $\alpha$ from inflating national-series standard errors.
## 2026-11-26 — RQ1b Overdispersion Cutoff (1.2) and Alpha Calibration
- **Decision:** In `notebooks/03_rq1b_seasonality.ipynb`, switch from Poisson to Negative Binomial when the Poisson Pearson $\chi^2 / \text{df}$ statistic exceeds `1.2`, estimating $\alpha$ via Cameron-Trivedi auxiliary regression separately for each model specification (`primary`, `excluding 2020`, and `national monthly series`).
- **Why:** A cutoff of `1.2` flags meaningful extra-Poisson variance (`1.376` in our panel) without over-reacting to minor sampling noise around `1.0`, while Cameron-Trivedi estimation avoids the upward bias of naive uncentered moment ratios on zero-heavy aerodrome-month cells and prevents panel $\alpha$ from inflating national-series standard errors.
