# 8. Project lifecycle

## 8.1 Process

We followed the Cross-Industry Standard Process for Data Mining (CRISP-DM), including its deployment phase (Schröer et al., 2021). The project followed the eight weekly milestones of the proposal timeline (October 12 to December 4, 2026) and was run in two recorded sprints (`agile/sprint_01` and `agile/sprint_02`). Each phase had a lead: problem definition (all members), data collection and preparation (Bibash), exploratory analysis (Bishal), modelling (Milan), interpretation and visualization (Atish), and the final report and presentation (all members).

## 8.2 Tools and working rules

- **Tasks:** every task was a GitHub issue on a shared project board (Backlog, Ready, In progress, In review, Done).
- **Changes:** every change was made on its own branch and merged through a pull request reviewed by a different team member; authors did not approve their own work. Pull requests followed a template with sections for the reason, the change, the verification evidence, limitations and the related issue.
- **Planning documents:** `agile/` holds the product backlog, risk register, definition of done and the plans for each sprint (`agile/sprint_01`, `agile/sprint_02`).
- **Decisions:** `agile/decision_log.md` records each decision with its date and reason.
- **Reproducibility:** the source files are registered with sizes and SHA-256 checksums in `data/source_manifest.csv`, the Python environment is pinned in `requirements-lock.txt`, and raw data, exported data and the dashboard file are kept out of the repository.

## 8.3 Key decisions

The decision log (`agile/decision_log.md`) records each choice with its date, reason and who made it. The main entries:

| Date | Decision | Reason |
|---|---|---|
| 2026-10-16 | Prioritize count analysis, interpretable accident-status classification and monitoring; keep raw downloads out of Git and use checksums; leave study years and thresholds undecided until profiling | Instructor feedback on scope; reproducibility; no tables inspected yet |
| 2026-11-14 | Describe complete years 1993–2025 and model 2001–2025; models use reports that occurred in Canada; seasonality uses the "Bird" category; RQ3 counts a month with no reports as 0 from each pair's first report | Reporting change in 2000–2001 and partial 2026 (finding F-10); one label per report counts reports, not aircraft; a count model must see the zeros. Agreed by all four members |
| 2026-11-15 | Use only the five CADORS files registered on October 15; no aircraft-movement data | Public movement tables cover only some airports, and 22.74% of reports have no aerodrome |
| 2026-11-16 | RQ2: "Low altitude operations" and "Unknown or undetermined" are not predictors | Both describe the outcome rather than conditions before it (63.9% and 34.6% accidents against 2.46% overall) |
| 2026-11-20 | RQ2: 21 context category labels are predictors; four ambiguous and two very rare labels are excluded | Each kept label describes a condition at or before the start of the occurrence |
| 2026-11-25 | RQ2: the test years 2022–2025 were scored once with the frozen design | The design was frozen first in `docs/evaluation_plan.md` |
| 2026-11-26 | Share the registered snapshot as a copy of the database instead of CSV files | The team's copies of two files came from other download dates and did not match `data/source_manifest.csv` |
| 2026-11-26 | RQ1b: switch from Poisson to negative binomial when Pearson χ²/df exceeds 1.2 | Flags meaningful overdispersion (1.376 in our panel) without reacting to minor noise |
| 2026-11-28 | RQ3: the test years 2022–2025 were scored once with the 99% limit chosen on 2019–2021 | The rule for choosing the level was written before the test years were scored |

## 8.4 Changes from the proposal

- **Methods:** following instructor feedback on scope (decision of 2026-10-16), we prioritized count analysis, interpretable classification and monitoring. The proposal's gradient boosting, k-means, association rules and forecasting with MASE were replaced by a negative binomial seasonality model, category co-occurrence by lift, logistic regression against a dummy baseline, and monitoring with 99% prediction limits against a seasonal benchmark. These methods kept every result interpretable and testable within the term.
- **Rates:** flight-movement data were not added (decision of 2026-11-15), so all results describe reports, not rates.
- **Data sharing:** the team moved from local CSV files to one shared database copy (decision of 2026-11-26), and the RQ2 notebook was rerun on it (PR #63); the test set gained four incident reports (46,365 to 46,369) and the reported metrics did not change.
- **Dashboard:** four pages instead of the proposed five (feedback F5), showing counts, never risk (feedback F1).

## 8.5 What went well and what we would change

**Went well.** Freezing the evaluation designs in `docs/evaluation_plan.md` before the test years were scored kept the evaluation honest. Peer review caught real errors before merging, for example an "outside Canada" share that also counted reports with an unknown country (2.47% instead of 1.43%), and accident totals assigned to the wrong period. Reconciling dashboard and report numbers with SQL queries kept every section consistent.

**Would change.** Two local data files drifted from the registered snapshot, which cost several days of reruns. Sharing one database copy from the start would have avoided this. Several pull requests depended on each other (the memo and section 6 needed the RQ1b and RQ3 results), so later steps waited on earlier merges; the dashboard checkpoint of November 27 slipped to November 29 because the RQ3 results arrived on November 28. Planning those dependencies explicitly on the board would have reduced waiting.

## References

Schröer, C., Kruse, F., & Marx Gómez, J. (2021). A systematic literature review on applying CRISP-DM process model. *Procedia Computer Science, 181*, 526–534. https://doi.org/10.1016/j.procs.2021.01.199