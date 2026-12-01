# Rubric evidence checklist

Seven criteria, 10 points each (70 in total). For each criterion, the table names the report section that answers it, the evidence in this repository and the gap that remains. Status as of 2026-12-01. Marks are estimated only against completed work.

| Criterion | Report section | Evidence | Remaining gap |
|---|---|---|---|
| Problem Analysis and Context | 1 Introduction | `docs/project_scope.md`, `docs/research_question_feasibility.md`, `docs/feedback_response.md`; research questions RQ1–RQ3 in `README.md`; `reports/sections/01_introduction.md` ([#46](https://github.com/BIbash09/Canadian-Aviation-Risk-Intelligence/issues/46)) | Merge section 1 (#46) |
| Data Collection and Preparation | 2 Data collection and preparation | `data/source_manifest.csv` (size and SHA-256 of the five files); `docs/profiling/` and `docs/data_quality_initial.md` (12 findings); `scripts/load_staging.py`, `scripts/validate_cadors.py`; `sql/01`–`sql/05`, `docs/sql_integration.md`; `docs/validation_results.md`; decision log, 2026-11-26 (shared database copy) | Merge section 2 (#43); reproducibility check from a fresh clone (#48) |
| Analytical Methods and Implementation | 3 RQ1, 4 RQ2, 5 RQ3 | Designs frozen in `docs/evaluation_plan.md` before testing; `notebooks/02_eda_rq1a.ipynb` (counts, lift); `03_rq1b_seasonality.ipynb` (negative binomial seasonality model); `04_rq2_classification.ipynb` (logistic regression vs dummy baseline, PR-AUC, validation threshold, calibration); `05_rq3_monitoring.ipynb` (count model with prediction limits, seasonal benchmark, rolling evaluation) | Merge section 5 (#43); re-run `03_rq1b_seasonality.ipynb` so its saved output matches `rq1b_month_effects.csv` (it still prints α = 26.74 and χ²(11) = 948.51) |
| Interpretation and Insights | 3 to 6 and 9 | `reports/sections/` 03, 04, 06, 09; `reports/recommendation_memo.md`; `docs/rq3_flag_review.md` (20 reviewed flags); confidence intervals (RQ1b, RQ2), prediction limits and coverage (RQ3), sensitivity checks (2020 left out, training window) | Section 3 still shows 5,211 / 1,150 accidents (database: 5,219 / 1,142) and an unconfirmed χ²; fix in the final report (#49) |
| Application of Analytics Lifecycle | 8 Project lifecycle | `agile/` (backlog, risk register, definition of done, sprint plans with the Sprint 1 exit checklist and review record); `agile/decision_log.md`; an issue and a reviewed pull request for every task; designs frozen before the test years were scored; `reports/sections/08_project_lifecycle.md` (#46) | Merge section 8 (#46); fill the Sprint 2 check-in record; reproducibility check (#48); close Sprint 2 and release v1.0 (#51) |
| Data Visualization and Communication | 7 Dashboard; figures in sections 2 to 5 | Four-page Power BI dashboard reconciled with SQL ([PR #68](https://github.com/BIbash09/Canadian-Aviation-Risk-Intelligence/pull/68)); `powerbi/README.md` and page screenshots; `docs/dashboard_wireframe.md`; `reports/figures/` | Slides (#50); merge section 7 (#46) |
| Professional Structure and Technical Writing | Whole report | Assembled report draft (APA 7: title page, abstract, contents, references, appendices); `README.md`; `CONTRIBUTING.md` | Final edit and `reports/final_report.pdf` with its `.docx` source (#49) |

## Remaining gaps

- Merge the section pull requests for #43 and #46.
- Assemble, edit and merge the final report (#49) and slides (#50).
- Reproducibility check from a fresh clone (#48).
- Close Sprint 2 and release v1.0 (#51).