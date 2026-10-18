# Evaluation plan - decisions to freeze after profiling

No split dates, thresholds, source fields or scores have been chosen yet.

## Accident-status analysis

Record the exact source label, codes and exclusions. Specify whether the task is retrospective association or classification at a defined reporting point. Define feature availability, including any dependence on later reports or investigations. Injuries, damage, accident-revealing categories and narrative terms require particular scrutiny for leakage.

Build one row per occurrence, or explicitly justify an alternative clustered design. Do not split aircraft rows from one occurrence between training and test sets. Record the handling of multiple aircraft before modelling.

Use earlier observations for training, a subsequent period for tuning and thresholds, and the latest eligible complete period for final testing. Dates depend on coverage and rare-class counts. Fit all preprocessing and any resampling within training data only. Do not rebalance validation/test sets to hide the actual prevalence.

Compare a dummy baseline with logistic regression. Report accident prevalence, precision, recall, F1, confusion matrix, clearly defined average precision or PR-AUC, and calibration if probabilities are interpreted. Add uncertainty and sensitivity checks appropriate to the dependence structure. Association estimates do not establish causes.

## Seasonal counts and monitoring

Define eligible airports, categories, observed months and minimum historical coverage. Compare a simple seasonal baseline with a justified count model. Check overdispersion before selecting negative binomial regression. Include compatible exposure only where numerator and denominator definitions match.

Use rolling historical evaluation, not randomly shuffled months. Select thresholds using pre-test data. Use prediction limits for counts, not confidence intervals for their mean. Report interval coverage, alerts per month, persistence, sparse-series effects and sensitivity to the chosen window and threshold.

Without independent anomaly labels, a measured true false-positive rate is unavailable. Record alert burden and reviewed flag plausibility instead. Known events and synthetic count increases can be supplementary checks if clearly labelled; they are not comprehensive ground truth. Address multiple monitored series when choosing the review workload.

## Frozen snapshot limitation

Later revisions may appear in a historical snapshot. Without historical versions or reliable availability timestamps, retrospective backtesting cannot prove what a real-time analyst would have known then. State this alongside every early-warning interpretation.

## Freeze record

Before final evaluation, record the source snapshot, population, split dates, target, eligible features, baseline, preprocessing, model specification, metrics, threshold rule, exclusions and reviewer in an issue/PR. Do not revise choices after viewing test results without documenting the change and its consequence.
