# Sprint 2 - analysis, dashboard and final delivery

Planned dates: **November 19-30, 2026**. Plan written on November 19, 2026. The team finishes on **November 30**, four days before the end of Week 8 in the proposal timeline. GitHub issues are authoritative for status; this file records the plan and the check-ins that actually take place.

## Goal

By November 30, deliver a reproducible analysis that answers RQ1-RQ3 on the registered CADORS snapshot, a four-page dashboard whose measures match SQL, and the final report, slides and recommendation memo.

## Starting point on November 19

| Area | State | Evidence |
| --- | --- | --- |
| Snapshot, profiling, SQL 01-04, validation script | Done | Issues #2, #3, #13; PRs #11, #16, #17, #24, #26 |
| Analysis decisions and the frozen RQ2 and RQ3 evaluation design | Done; RQ2 context labels still open | `agile/decision_log.md`; PR #30 |
| Shared environment and lockfile | Pull request open | Issue #6; PR #29 |
| RQ2 and RQ3 modelling tables (`sql/05`, `sql/06`) | Not started | - |
| EDA, seasonality, classification and monitoring notebooks | Not started (PR #24 added the validation script, not an EDA notebook) | - |
| Dashboard | Specification only | Issue #14; `docs/dashboard_wireframe.md` |
| Report, slides and memo | Not started | - |

Several documents still describe aircraft-movement data, which the team dropped on November 15 (decision log).

## Before new work (November 19)

1. Close PR #31 without merging: it rewrites the line that PR #32 deletes.
2. Atish reviews and merges PR #32.
3. Bibash reviews PR #29 so issue #6 can close.

## Milestones

| Milestone | Due | Outcome |
| --- | --- | --- |
| Week 6 (Nov 16–22) | Nov 22 | Modelling tables built, RQ2 labels agreed, documents match the fixed dataset, environment merged |
| Week 7 (Nov 23–27) | Nov 27 | RQ1-RQ3 analyses reviewed, dashboard built and reconciled, report sections drafted |
| Week 8 (Nov 28–30) | Nov 30 | Final report, slides and memo; reproducibility confirmed; release v1.0 |

## Tasks

Each task is a GitHub issue with its purpose, deliverable, acceptance criteria and due date. The issue list is in `agile/sprint_02/issues.json`; `agile/sprint_02/create_issues.py` creates the issues from it.

| ID | Task | Owner | Reviewer | Due | Depends on |
| --- | --- | --- | --- | --- | --- |
| [W6-01](https://github.com/BIbash09/Canadian-Aviation-Risk-Intelligence/issues/33) | Build the RQ2 and RQ3 modelling tables | Bibash | Milan | Nov 21 | W6-03 for the RQ2 context labels |
| [W6-02](https://github.com/BIbash09/Canadian-Aviation-Risk-Intelligence/issues/34) | Update the scope documents to the fixed dataset | Bibash | Atish | Nov 20 | - |
| [W6-03](https://github.com/BIbash09/Canadian-Aviation-Risk-Intelligence/issues/35) | Agree the RQ2 context labels and complete the freeze record | Milan | Bishal | Nov 20 | - |
| [W6-04](https://github.com/BIbash09/Canadian-Aviation-Risk-Intelligence/issues/36) | Fix the validation false alarms (F-09) | Bishal | Bibash | Nov 20 | - |
| [#6](https://github.com/BIbash09/Canadian-Aviation-Risk-Intelligence/issues/6) | Merge the lockfile (PR #29) and confirm Power BI access | Atish | Bibash | Nov 20 | - |
| [W6-05](https://github.com/BIbash09/Canadian-Aviation-Risk-Intelligence/issues/37) | Update the status documents | Atish | Milan | Nov 22 | W6-02 |
| [W7-01](https://github.com/BIbash09/Canadian-Aviation-Risk-Intelligence/issues/38) | RQ1a exploratory analysis notebook | Bishal | Bibash | Nov 23 | - |
| [W7-02](https://github.com/BIbash09/Canadian-Aviation-Risk-Intelligence/issues/39) | RQ1b seasonality model for Bird reports | Bishal | Milan | Nov 25 | W6-01 |
| [W7-03](https://github.com/BIbash09/Canadian-Aviation-Risk-Intelligence/issues/40) | RQ2 accident-status classification | Milan | Bishal | Nov 25 | W6-01, W6-03 |
| [W7-04](https://github.com/BIbash09/Canadian-Aviation-Risk-Intelligence/issues/41) | RQ3 monitoring model and rolling evaluation | Bibash | Milan | Nov 25 | W6-01 |
| [W7-05](https://github.com/BIbash09/Canadian-Aviation-Risk-Intelligence/issues/42) | Four-page Power BI dashboard | Atish | Bibash | Nov 27 | W7-04 for page 3 |
| [W7-06](https://github.com/BIbash09/Canadian-Aviation-Risk-Intelligence/issues/43) | Report sections: data preparation and RQ3 | Bibash | Bishal | Nov 27 | W6-01, W7-04 |
| [W7-07](https://github.com/BIbash09/Canadian-Aviation-Risk-Intelligence/issues/44) | Report section: RQ1 patterns and seasonality | Bishal | Atish | Nov 27 | W7-01, W7-02 |
| [W7-08](https://github.com/BIbash09/Canadian-Aviation-Risk-Intelligence/issues/45) | Report sections: RQ2 and evaluation | Milan | Atish | Nov 27 | W7-03 |
| [W7-09](https://github.com/BIbash09/Canadian-Aviation-Risk-Intelligence/issues/46) | Report sections: introduction, dashboard and project lifecycle | Atish | Milan | Nov 27 | W7-05 |
| [W8-01](https://github.com/BIbash09/Canadian-Aviation-Risk-Intelligence/issues/47) | Recommendation memo and conclusion | Milan | Atish | Nov 28 | W7-06 to W7-09 |
| [W8-02](https://github.com/BIbash09/Canadian-Aviation-Risk-Intelligence/issues/48) | Reproducibility check from a fresh clone | Bibash | Bishal | Nov 28 | Week 7 analyses merged |
| [W8-03](https://github.com/BIbash09/Canadian-Aviation-Risk-Intelligence/issues/49) | Assemble and edit the final report | Bishal | Milan | Nov 29 | W7-06 to W7-09, W8-01 |
| [W8-04](https://github.com/BIbash09/Canadian-Aviation-Risk-Intelligence/issues/50) | Final presentation slides | Atish | Bishal | Nov 29 | W7-05, W8-03 draft |
| [W8-05](https://github.com/BIbash09/Canadian-Aviation-Risk-Intelligence/issues/51) | Close Sprint 2 and release v1.0 | Bibash | Atish | Nov 30 | All other tasks |

RQ3 moves from Milan's lead area to Bibash so that one person does not carry both models; Milan reviews it. Each ID links to its GitHub issue (#33 to #51, created on November 19).

## Report structure

Each section is drafted in Markdown in `reports/sections/` through its own pull request, then assembled into the final report (APA 7th edition) in W8-03.

| File | Content | Rubric criterion | Writer |
| --- | --- | --- | --- |
| `01_introduction.md` | Decision supported, users, research questions, scope | Problem analysis and context | Atish |
| `02_data_preparation.md` | Source, snapshot, profiling, integration, validation | Data collection and preparation | Bibash |
| `03_rq1_patterns_and_seasonality.md` | RQ1a and RQ1b methods and results | Analytical methods; interpretation | Bishal |
| `04_rq2_classification.md` | RQ2 methods and results | Analytical methods; interpretation | Milan |
| `05_rq3_monitoring.md` | RQ3 methods and results | Analytical methods; interpretation | Bibash |
| `06_evaluation_and_limitations.md` | Uncertainty, sensitivity and limitations across RQ1-RQ3 | Interpretation and insights | Milan |
| `07_dashboard.md` | Dashboard pages and reconciliation | Data visualization and communication | Atish |
| `08_project_lifecycle.md` | Sprints, issues, reviews, decisions, check-ins | Application of analytics lifecycle | Atish |
| `09_recommendations_and_conclusion.md` | Recommendations and conclusion | Interpretation and insights | Milan |

## Team check-ins

| Date | Purpose |
| --- | --- |
| Sun Nov 22 | Week 6 review: modelling tables, decisions, blockers |
| Wed Nov 25 | Results review of RQ1-RQ3 before writing |
| Sun Nov 29 | Final review of the report and slides; presentation rehearsal |

## Done on November 30 when

- [ ] `sql/01`-`06` and notebooks `01`-`05` run in order from a fresh clone (`docs/reproducibility.md`).
- [ ] Every research question has a reviewed result with its baseline, uncertainty and limitations.
- [ ] Dashboard measures match SQL; screenshots and notes are in `powerbi/`.
- [ ] `reports/final_report.pdf`, `reports/presentation.pdf` and `reports/recommendation_memo.md` are merged.
- [ ] Every Sprint 2 issue is closed by a reviewed pull request, and no pull request is left open.
- [ ] README status and `docs/rubric_checklist.md` link the final evidence; release v1.0 is published.

## Working rules

- One issue, one branch, one pull request, reviewed by the named reviewer before merging (`CONTRIBUTING.md`).
- Write `Closes #N` in a pull request only when every acceptance box of that issue is met.
- Counts are reports, never rates or risk. No output labels an airport, aircraft or operator unsafe.
- Raw data, exported row-level data and `.pbix` files stay out of Git; share the `.pbix` in the team folder.
- No output displays aircraft registration, flight number, operator or owner values.

## Check-in record

*To complete after each check-in actually takes place.*

- Nov 22:
- Nov 25:
- Nov 29:
