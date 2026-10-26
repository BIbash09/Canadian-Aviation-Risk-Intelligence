# Initial setup status

Recorded October 16, 2026 (America/Toronto). This is an implementation record, not a sprint meeting or peer review.

## Available

- Private repository `BIbash09/Canadian-Aviation-Risk-Intelligence`, with owner write access verified.
- Existing MIT licence preserved.
- Prepared source-file protection, Python environment instructions and manifest utility.
- Project scope, instructor feedback tracker, evaluation design and 70-point rubric checklist.
- Contribution guide, task forms, pull request template and weekly sprint plan.
- Eight live Week 1 issues, linked from [the backlog](../agile/product_backlog.md).
- Setup changes submitted through a feature branch and pull request; a teammate must review before merging.

## Validation completed

Local documentation links and issue registry checked. Source-manifest utility checked using a temporary synthetic fixture for SHA-256, byte size, timezone conversion, duplicate registration and invalid-input handling. Git ignore rules checked for raw data, credentials, local environments and generated data. This is scaffolding validation; no CADORS rows or model results were tested.

## Remaining setup

1. Obtain confirmed teammate usernames and confirm repository access. No invitations or review requests have been sent.
2. Have another member review and merge the setup pull request. Issue forms become available on the default branch after merge.
3. Configure a native GitHub Project with Backlog, Ready, In Progress, In Review and Done; add issues #1-#8 and weekly planning fields/milestones. This connector exposes no Project or milestone creation operation. The previous browser sign-in attempt was blocked by a saved permission, so no native board has been created.
4. Enforce peer review by team practice. The current main branch is unprotected. GitHub returned an upgrade/public-repository requirement for rulesets on the current private plan; no plan, visibility or security setting was changed.
5. Verify the Python dependency installation on the team's machines and review a lockfile; confirm PostgreSQL and Power BI access.
6. Download the official data and begin issue #2. The source manifest remains header-only until actual downloads are registered.

GitHub issue states are authoritative. No analytical tasks, reviews, data downloads or meetings are represented as completed.
# Research-question feasibility assessment (Week 1, issue #3 evidence)

**Author:** Bishal Dahal (statistics) | **Date:** 2026-10-23 | **Status:** draft for team review
**Basis:** Part C outputs of `notebooks/03_data_profiling.ipynb` plus the documented
properties of CADORS (TP 4044, 5th ed.; Aviation Safety Letter 2/2021).
Verdicts: **Yes** = data can
answer as scoped; **Change** = answerable only with the stated modification; **Drop** = not
answerable with CADORS.

| RQ | Question (short) | Verdict | One-line reason |
|----|------------------|---------|-----------------|
| RQ1a | Reports by time, place, category | **Yes** | Dated, aerodrome-coded, multi-category records cover decades [1964 - 2026] |
| RQ1b | Seasonality net of airport/exposure | **Change** | Seasonality yes; exposure normalization depends on W1-05 (movements compatibility) |
| RQ2a | Characteristics associated with accident status | **Change** | Target exists (~2.5% accidents); retrospective association only, exclude unknowns |
| RQ2b | Classify later reported occurrences | **Change** | Chronological holdout fine; category/event features need leakage review (issue #4) |
| RQ3a | Airport-category-months above expectation | **Yes** | Monthly panel feasible on occurrence_information alone; zeros vs missing must be defined |
| RQ3b | Stability and manageability of flags | **Yes** | Purely retrospective evaluation on the frozen snapshot; not prospective proof |

## RQ1a : Variation by time, place, category = Yes
- Evidence: year range 1964 - 2026;
  province/aerodrome fields present; every occurrence carries 1+ category tags
  (99.99% tagged, avg 1.3% tags).
- Conditions: (1) counts only ever from occurrence_information (child joins multiply rows);
  (2) partial final year excluded or flagged; (3) a share of records lack aerodrome
  (22.9%) and ~2.5% of reports are outside Canada - define the
  study population gate from project_scope.md before ranking places; (4) strong reporting
  growth over time means levels are not comparable across decades without care.

## RQ1b : Seasonality with exposure = Change
- Seasonality itself is answerable: complete occurrence dates ( 0% unparsed) support monthly counts, Poisson/negative-binomial benchmarks, and H1
  (monthly bird-strike counts differ by month).
- The "compatible activity exposure" half is conditional on issue #5 (StatCan Table
  23-10-0303-01): airport coverage, monthly completeness and movement definitions must
  match before any per-10,000-movements rate. Until then, report raw counts plus
  airport fixed effects, never rates.

## RQ2a : Association with accident status = Change
- Target: occurrence_type (Accident vs Incident), prevalence 2.5%. Logistic regression with odds ratios is feasible.
- Required changes: exclude/justify unknown or blank statuses; one row per occurrence with a
  documented multi-aircraft strategy; expect sparse cells and separation in
  aircraft-category-by-phase groups (Firth or grouped categories may be needed);
  interpretation is associational, not causal, on preliminary reports.

## RQ2b : Out-of-time classification = Change
- Chronological train/holdout split is natural given dated records.
- Required changes (issue #4, Milan): categories, events, damage and injury fields may be
  coded after the occurrence - feature availability at the assumed decision point must be
  verified or the claim limited to retrospective discrimination. Judge with precision,
  recall, PR-AUC and calibration against a dummy baseline, never accuracy alone.

## RQ3a : Unusual airport-category-months = Yes
- Monthly counts per aerodrome and category can be built from occurrence_information plus
  the category table, compared against each airport-category's own seasonal history
  (project_scope already scopes this to internal benchmarks).
- Conditions: use only complete years; observed-zero vs not-yet-reported must be
  distinguished; small airports have near-zero counts, so prediction limits from a count
  model (or a seasonal benchmark) are more honest than z-scores.

## RQ3b : Flag stability = Yes
- All measurable retrospectively on the frozen snapshot: flags per month, persistence,
  threshold sensitivity, interval coverage.
- Limitation to state explicitly: retrospective flags on a revised archive do not by
  themselves prove prospective early-warning performance.

## Cross-cutting caveats (from TP 4044 / Aviation Safety Letter)
CADORS records are preliminary, unsubstantiated, and subject to change; ~80% originate
from NAV CANADA occurrence reports; the TSB is the official accident source. Counts are
reporting volume, not underlying risk. Filing year (report number) can differ from
occurrence year, so always group by occurrence date. One frozen snapshot with checksums is
the basis for all Week 1-2 claims.
