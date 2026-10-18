# Project scope - initial working specification

Prepared October 16, 2026 from the submitted Group 5 proposal, university instructions, supplied rubric, and instructor feedback. This is an implementation refinement for team review, not evidence of new professor approval.

## Objective

Build and evaluate a reproducible framework that integrates CADORS records, characterizes temporal and categorical reporting patterns, assesses associations with recorded accident status, and identifies unusual airport-category reporting levels relative to historical expectations.

## Intended users and decisions

Intended users are aviation occurrence analysts, airport safety analysts and researchers. The output supports selecting records or periods for closer review and understanding seasonal reporting patterns. These organizations have not commissioned or validated the prototype.

## Research questions

| ID | Question | Planned method | Validation |
| --- | --- | --- | --- |
| RQ1a | How do reports vary by time, location and category? | Distinct occurrence counts, category proportions and EDA | Reconcile totals and incomplete periods |
| RQ1b | Does seasonality remain after accounting for airport differences and compatible activity exposure? | Poisson benchmark; negative binomial only if supported by dispersion | Residuals, uncertainty, exposure coverage and sensitivity |
| RQ2a | Which eligible characteristics are associated with recorded accident status? | Logistic regression | Sparse groups, separation, confidence intervals and non-causal interpretation |
| RQ2b | How well do eligible features classify later reported occurrences? | Dummy baseline versus logistic regression | Chronological holdout, precision-recall, calibration and confusion matrix |
| RQ3a | Which airport-category-months exceed historical seasonal expectations? | Seasonal benchmark and count-model prediction limits | Rolling evaluation and coverage checks |
| RQ3b | How stable and manageable are the flags? | Threshold sensitivity and structured review | Alerts per month, persistence and interval coverage |

Limited pairwise category co-occurrence can support RQ1. Keep standalone forecasting, clustering, and extensive model searches in the optional backlog.

## Scope and feasibility gates

- Confirm study population: occurrences in Canada versus the broader CADORS reporting scope.
- Choose study years only after inspecting coverage, reporting changes and complete periods.
- Verify identifiers, join keys, date fields, airport attribution and accident/incident codes.
- Retain one occurrence per classification row, with a documented multi-aircraft strategy.
- Define the intended classification point and feature availability. If timing cannot be established, limit claims to retrospective analysis.
- Exclude unknown statuses from a binary target unless a justified alternative is agreed; report exclusions.
- Assess compatibility of movement denominators. Never normalize mismatched populations.
- Use zero monthly counts only when the period was genuinely observed.

## Boundaries

Frequency is not underlying risk. Accident status is not a severity score. Association is not causation. A frozen historical export may contain later revisions, so retrospective flags do not prove prospective early-warning capability. No airline or airport is labelled unsafe from these reports.

## Deliverables

Reproducible acquisition and preparation documentation; validated relational integration; an occurrence-level dataset and monthly monitoring panel; interpretable core analyses with baselines and diagnostics; focused Power BI pages; report, slides, recommendation memo and real collaboration evidence.

## Completion criteria

Each research question has appropriate data and a validated method; counts reconcile; evaluation dates and threshold choices are frozen before final testing; reporting and exposure limitations are explicit; a teammate can reproduce results; dashboard measures reconcile to source calculations.
