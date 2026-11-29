# Rubric evidence checklist

Seven criteria, 10 points each (70 in total). For each criterion, the table names the report section that answers it and the evidence in this repository. Status as of 2026-11-28; "in review" means the pull request is open. Marks are estimated only against completed work.

| Criterion | Report section | Evidence | Status |
|---|---|---|---|
| Problem Analysis and Context | 1 Introduction | `docs/project_scope.md`, `docs/research_question_feasibility.md`, `docs/feedback_response.md`; research questions RQ1–RQ3 in `README.md` | Section 1 pending (#46) |
| Data Collection and Preparation | 2 Data collection and preparation | `data/source_manifest.csv` (size and SHA-256 of the five files); `docs/profiling/` and `docs/data_quality_initial.md` (12 findings); `scripts/load_staging.py` and `scripts/validate_cadors.py`; `sql/01` to `sql/05` and `docs/sql_integration.md`; `docs/validation_results.md`; decision log, 2026-11-26 (shared database copy) | Pipeline merged; section 2 in review (#43) |
| Analytical Methods and Implementation | 3 RQ1, 4 RQ2, 5 RQ3 | Designs frozen before testing in `docs/evaluation_plan.md`. `notebooks/02_eda_rq1a.ipynb`: descriptive analysis and category co-occurrence (lift). `03_rq1b_seasonality.ipynb`: negative binomial count model of seasonality. `04_rq2_classification.ipynb`: logistic regression against a dummy baseline, PR-AUC, threshold chosen on the validation years, calibration. `05_rq3_monitoring.ipynb`: Poisson and negative binomial monitoring with prediction limits, a seasonal benchmark and rolling evaluation | Notebooks 02–04 merged; RQ2 rerun (#63) and RQ3 (#67) in review |
| Interpretation and Insights | 3 to 6 and 9 | `reports/sections/`; `reports/recommendation_memo.md`; `docs/rq3_flag_review.md` (20 reviewed flags); uncertainty through confidence intervals (RQ1b, RQ2), prediction limits and coverage (RQ3), and sensitivity checks (2020 left out, training window) | Sections 4 and 6 merged; sections 3, 5 and 9 and the memo in review (#65, #43, #64) |
| Application of Analytics Lifecycle | 8 Project lifecycle | `agile/` (product backlog, risk register, definition of done, sprint plans and check-ins); `agile/decision_log.md`; a GitHub issue and a reviewed pull request for every task; designs frozen before the test years were scored; reproducibility check (#48) | Section 8 pending (#46); reproducibility check and release pending (#48, #51) |
| Data Visualization and Communication | 7 Dashboard; figures in sections 2 to 5 | `reports/figures/` (numbered in each section); `powerbi/README.md` with page screenshots and reconciliation; `docs/dashboard_wireframe.md`; slides in `reports/presentation.pdf` | Dashboard pages 1, 2 and 4 in review (#68); page 3 and slides pending (#42, #50) |
| Professional Structure and Technical Writing | Whole report | `reports/final_report.pdf` and its `.docx` source (APA 7: title page, abstract, contents, references); `README.md`; `CONTRIBUTING.md` | Final report due 2026-11-29 (#49) |

## Remaining gaps

- Review and merge the open pull requests: #63, #64, #65, #67, #68 and the section pull requests (#43, #46).
- Dashboard page 3 from `analytics.rq3_flags` (#42).
- Reproducibility check from a fresh clone (#48).
- Final report and slides (#49, #50); close Sprint 2 and release v1.0 (#51).