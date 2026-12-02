# Reproducibility check (issue #48)

This document records a full rerun of the project from a fresh clone of the repository and the registered snapshot, as the completion criteria in `docs/project_scope.md` require. Anyone who repeats the steps below on the same snapshot should get the same tables.

**Result:** all 22 result tables were reproduced. Twenty are identical to the committed files. The other two differ only in digits that no reported number uses: two validation PR-AUC values in `rq2_tuning.csv` (fourth decimal place) and the p-values in `rq1b_month_effects.csv` (eleventh significant digit). The check also found two problems in the RQ1 notebooks, which this pull request fixes (section 4).

## 1. Run details

| Item | Value |
|---|---|
| Dates | 2026-11-30 (full run); 2026-12-01 (RQ1 tables compared, notebooks 02 and 03 fixed and run again) |
| Run by | Bibash |
| Commit | `13a3091` on `main`, fresh clone |
| Operating system | macOS 26.5.1, Apple Silicon (arm64) |
| Python | 3.14.7, with the packages pinned in `requirements-lock.txt` |
| PostgreSQL | 18.7 (Postgres.app) |
| Data | Registered snapshot of 2026-10-15, from the database copy `cadors_2026-10-15.sql` (decision log, 2026-11-26) |

## 2. Steps

Work in a new folder, not in an existing working copy, so that no local file is reused.

1. **Clone the repository and install the pinned packages.**

   ```bash
   git clone https://github.com/BIbash09/Canadian-Aviation-Risk-Intelligence.git repro-check
   cd repro-check
   python3 -m venv .venv
   source .venv/bin/activate
   python -m pip install -r requirements-lock.txt
   ```

2. **Restore the registered snapshot.** Download `cadors_2026-10-15.zip` from the team's Drive folder, unzip it and restore it into an empty database (`docs/sql_integration.md`, step 3). If the copy is already restored on the machine, skip this step: step 3 rebuilds `core` and `analytics` from `staging`.

   ```bash
   createdb cadors
   psql -d cadors -f cadors_2026-10-15.sql
   ```

3. **Run the SQL scripts and keep their output.** Every file must show 0 errors, and the counts in `repro_01.txt` and `repro_04.txt` must equal those in `docs/sql_integration.md`.

   ```bash
   psql -d cadors -f sql/01_staging_checks.sql > repro_01.txt 2>&1
   psql -d cadors -v ON_ERROR_STOP=1 -f sql/02_core.sql > repro_02.txt 2>&1
   psql -d cadors -v ON_ERROR_STOP=1 -f sql/03_analytics.sql > repro_03.txt 2>&1
   psql -d cadors -f sql/04_reconciliation.sql > repro_04.txt 2>&1
   psql -d cadors -v ON_ERROR_STOP=1 -f sql/05_rq3_panel.sql > repro_05.txt 2>&1
   grep -c "ERROR:" repro_0*.txt
   ```

4. **Run the notebooks in order, each in a new kernel.**

   ```bash
   jupyter nbconvert --to notebook --execute --inplace notebooks/02_eda_rq1a.ipynb
   jupyter nbconvert --to notebook --execute --inplace notebooks/03_rq1b_seasonality.ipynb
   jupyter nbconvert --to notebook --execute --inplace notebooks/04_rq2_classification.ipynb
   jupyter nbconvert --to notebook --execute --inplace notebooks/05_rq3_monitoring.ipynb
   ```

5. **Compare the results with the committed files.** A table that is not listed is identical to the committed file. Do not commit anything from this folder.

   ```bash
   git status --short reports/tables
   git diff reports/tables
   ```

**On Windows (PowerShell):** create the environment with `py -3.12 -m venv .venv` and `.\.venv\Scripts\Activate.ps1`; add `-h localhost -U postgres` to the `createdb` and `psql` commands; set `CADORS_DSN` as in `docs/sql_integration.md`, step 5, so that the notebooks connect as the same user; and check the SQL output with `Select-String -Path repro_0*.txt -Pattern "ERROR:" -CaseSensitive` (no output means no errors).

## 3. Results

### 3.1 SQL

All five scripts finished without errors. The staging row counts were 407,168 / 562,134 / 196,743 / 331,621 / 432,533 (occurrence information, occurrence category, occurrence event, aircraft information, aircraft event), the same as `docs/profiling/table_overview.csv` and Table 2.1 of the report.

### 3.2 Result tables

| Tables in `reports/tables/` | Notebook | Result |
|---|---|---|
| 9 RQ1a tables (`rq1a_*.csv`) | 02 | Identical |
| `rq1b_month_effects.csv` | 03 | Same estimates after the fix in section 4.2; p-values agree to 10 significant digits |
| 4 RQ2 tables | 04 | Identical |
| `rq2_tuning.csv` | 04 | Two validation PR-AUC values differ in the fourth decimal place |
| 7 RQ3 tables (`rq3_*.csv`) | 05 | Identical |

**RQ2 tuning.**

| C | Committed validation PR-AUC | Reproduced | Difference |
|---|---|---|---|
| 0.01 | 0.262619 | 0.262619 | None |
| 0.1 (chosen) | 0.298719 | 0.298719 | None |
| 1.0 | 0.296253 | 0.296364 | +0.000111 |
| 10.0 | 0.292872 | 0.292875 | +0.000003 |

The difference comes from how the model is fitted, not from the data. scikit-learn fits the logistic regression with the L-BFGS optimizer, which stops when the improvement falls below a tolerance (`tol = 1e-4`) rather than at an exact optimum. With weak regularization (large C) the objective is flat near its optimum, so where the optimizer stops depends on floating-point rounding, which differs between processors and the numerical libraries built for them. The committed values come from Milan's rerun on another machine (PR #63); this run used Apple Silicon. With stronger regularization (C = 0.01 and C = 0.1) the two runs agree in every stored digit.

The difference changes no decision: C = 0.1 has the highest validation PR-AUC in both runs, so the final model, its threshold, the test metrics (`rq2_test_metrics.csv`) and the odds ratios (`rq2_odds_ratios.csv`) are identical. The report quotes none of these PR-AUC values, and the committed file is kept unchanged.

**RQ1b p-values.** The rerun of the restored notebook (section 4.2) gave the same dispersion (α = 1.0693) and the same month ratios and 95% confidence intervals as the committed table. Its p-values differ by at most 2 × 10⁻¹¹ of their value, which is floating-point rounding on a different computer; the report quotes p-values to three significant digits. The committed file is kept unchanged.

**Figures.** The figures that notebooks 02 to 05 draw in `reports/figures/` were redrawn as well, and `git status` listed none of them as changed, so they are identical to the committed images.

### 3.3 Key numbers in the report

| Number | Report section | Source | Value in the report | Reproduced |
|---|---|---|---|---|
| Reports in the snapshot | 2 | `sql/01_staging_checks.sql` | 407,168 | Same |
| Reports in the complete years 1993–2025 | 3 | `rq1a_geography_summary.csv` | 394,191 | Same |
| RQ1b dispersion; August ratio to January (95% CI) | 3 | `rq1b_month_effects.csv` | α = 1.0693; 14.09 (12.32 to 16.12) | Same |
| RQ2 test PR-AUC (dummy baseline) | 4 | `rq2_test_metrics.csv` | 0.276 (0.016) | Same |
| RQ2 test precision, recall and F1 | 4 | `rq2_test_metrics.csv` | 0.341, 0.273, 0.303 | Same |
| RQ2 test reports flagged, of which accidents | 4 | `rq2_test_metrics.csv` | 592, 202 | Same |
| RQ3 series monitored | 5 | `rq3_sparse_series.csv` | 2,046 | Same |
| RQ3 coverage of the 99% limit, 2022–2025 | 5 | `rq3_alert_summary.csv` | 98.71% | Same |
| RQ3 months flagged, 2022–2025 (per month) | 5 | `rq3_alert_summary.csv` | 1,268 (26.4) | Same |
| Benchmark months flagged, 2022–2025 (per month) | 5 | `rq3_alert_summary.csv` | 7,640 (159.2) | Same |

## 4. Fixes in this pull request

### 4.1 Notebooks 02 and 03 save to the repository's `reports/` folder

Notebooks 02 and 03 saved their tables and figures to `reports/` relative to the folder they run in. `nbconvert` starts each notebook in `notebooks/`, so on 2026-11-30 their ten tables went to `notebooks/reports/tables/` and the committed files were not overwritten; the RQ1a comparison in section 3.2 used those copies. Two lines at the top of both notebooks now move to the repository root when they start in `notebooks/`, so all four notebooks save to `reports/` however they are run.

### 4.2 Notebook 03 restored to the calibrated version

On 2026-11-30, `rq1b_month_effects.csv` did not match. The notebook on `main` came from commit `b58f722` (2026-11-29), which replaced the calibrated notebook of 2026-11-28 (commit `1d50fc1`) with an older version while making the database connection password-free. The older version estimates the dispersion as α = 26.7443, which gives different month ratios (August 19.60 instead of 14.09). The committed table, its figures and section 3 of the report come from the calibrated version (α = 1.0693).

This pull request restores notebook 03 from `1d50fc1`, keeps the password-free connection (`dbname=cadors host=localhost port=5432`), replaces three en dashes that had become question marks in its text ("2001?2025"), and saves it after a fresh run, so its displayed output now matches the table.

## 5. Steps in issue #48 that were not run

- **`scripts/load_staging.py` and the checksum check against `data/source_manifest.csv`.** The team no longer has the registered copies of `CADORS_Aircraft_Information.csv` and `CADORS_Occurrence_Category.csv`, so the snapshot is shared as a copy of the database that was loaded from the registered files (decision log, 2026-11-26). The copy is checked by its staging row counts (section 3.1). Matching row counts are a weaker check than matching checksums; the identical results in section 3 show that the copy is the database the committed results came from.
- **`sql/06`.** It does not exist: the RQ2 modelling table is built by one query in `notebooks/04_rq2_classification.ipynb` (Part A), as recorded when issue #33 was closed.
- **`notebooks/01_data_profiling.ipynb`.** It profiles the five CSV files directly, so it cannot run without the registered files. Its main output, the row count of each file in `docs/profiling/table_overview.csv`, is checked again by `sql/01_staging_checks.sql`, with the same counts.
- **Python version.** The run used Python 3.14.7 rather than the 3.12 in `.python-version`. The lockfile, made on Windows 10 with Python 3.12.7 (PR #29), installed and ran on macOS without changes, which also answers the macOS check that PR #29 asked for.

## 6. Run time (2026-11-30)

| Notebook | Time |
|---|---|
| `02_eda_rq1a.ipynb` | 22 s |
| `03_rq1b_seasonality.ipynb` | 54 s |
| `04_rq2_classification.ipynb` | 18 s |
| `05_rq3_monitoring.ipynb` | 321 s |

The times are the cell execution times that nbconvert stores in each notebook; all four ran in about 7 minutes, and notebook 05 took 323 s on the wall clock. The time for notebook 03 is for the version on `main` that day (section 4.2). The SQL scripts were not timed separately; `docs/sql_integration.md` gives about one minute. Notebook 05 takes longest because it refits the 31 category models for each year from 2019 to 2025 and repeats the evaluation with a five-year training window.

## 7. Repeat on Windows

Bishal repeats steps 1 to 5 on Windows as part of the review of this pull request. His platform and any table that differs are added here before the pull request is merged.