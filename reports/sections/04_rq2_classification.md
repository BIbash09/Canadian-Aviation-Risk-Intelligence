# 4. RQ2: Which reports are recorded as accidents?

*Draft: The sections marked [TBD] will be completed once `notebooks/04_rq2_classification.ipynb` (issue #40) has been run on the final dataset.*

## 4.1 Research objectives

The purpose of RQ2 is to understand which characteristics are associated with an aviation occurrence being recorded as an accident rather than an incident. We divided this question into two parts:

- **RQ2a:** Which characteristics available at or before the start of an occurrence are associated with accident status?
- **RQ2b:** How well can a model trained on historical reports identify accident reports in later years?

Both questions focus on historical reporting patterns. Our aim is not to identify the causes of accidents or estimate the actual risk of flying.

## 4.2 Target variable and study population

The target variable, `is_accident`, indicates whether a report is classified as an accident. Across all years, the dataset contains 10,026 accident reports and 397,142 incident reports. Accidents therefore account for approximately 2.5% of all reports, making class imbalance an important consideration in our analysis.

We restricted the modelling dataset to Canadian reports from 2001 to 2025 that involved a single aircraft. Around 7% of reports involved multiple aircraft. Since each aircraft has its own characteristics but accident status is recorded at the report level, including these occurrences would require a potentially arbitrary choice of aircraft. We excluded them to maintain one row per report. Reports with no aircraft recorded (27.40%) were also excluded, because they have no aircraft characteristics to use.

Reports before 2001 were also excluded because reporting practices changed around 2000–2001, as documented in finding F-10 in `docs/data_quality_initial.md`.

## 4.3 Training, validation and test sets

| Dataset | Years | Purpose |
|---|---|---|
| Training | 2001–2018 | Fit the model and establish preprocessing rules |
| Validation | 2019–2021 | Select model settings and the classification threshold |
| Test | 2022–2025 | Evaluate the final model once |

We chose a chronological split rather than a random split because we wanted to assess how well the model generalizes to later years. This avoids mixing future and past reports during training and provides a more realistic retrospective evaluation.

| Dataset | Number of reports | Number of accidents | Accident share |
|---|---|---|---|
| Training | [TBD] | [TBD] | [TBD] |
| Validation | [TBD] | [TBD] | [TBD] |
| Test | [TBD] | [TBD] | [TBD] |

The proportion of accident reports decreases over time. This change makes classification in the later years more challenging, particularly when trying to achieve good precision.

## 4.4 Preventing data leakage

Some CADORS variables describe the outcome of an occurrence rather than the conditions present at its beginning. Including these variables could allow the model to identify accidents using information that effectively reveals the target. To reduce this risk, we excluded the following:

- **Outcome-related fields:** aircraft damage, fatalities, injuries, TSB class and TSB number.
- **Outcome-related category labels:** examples include "Controlled flight into or toward terrain" (94.5% accidents) and "Loss of control – inflight" (78.6%). The complete list is available in `docs/evaluation_plan.md`.
- **"Low altitude operations" and "Unknown or undetermined":** the former refers to a collision or near collision with terrain or obstacles, while the latter reflects insufficient information to classify an occurrence. Both may contain information learned after the occurrence began (decision log, 2026-11-16).
- **Four ambiguous and two very rare labels:** "Other", "Undershoot/overshoot", "Abrupt manoeuvre", "Evacuation", "Glider towing related events" and "Unintended flight in IMC" (decision log, 2026-11-20).

We retained 21 category labels intended to represent conditions at or before the start of an occurrence, including "Bird", "Icing" and "Medical" (freeze item 5). However, because the dataset contains updated reports, we cannot guarantee that every retained label was available at the time of the original report.

## 4.5 Feature selection and preprocessing

The selected features include aircraft category, flight phase, operator type, flight rule, day or night, month, Transport Canada region, whether an aerodrome was recorded, year as a trend variable, and the 21 retained category labels.

Missing values were treated as a separate category, while very rare values were grouped together. We established these preprocessing rules using only the training data to avoid introducing information from the validation or test periods.

## 4.6 Model selection

We selected two approaches for comparison:

- **Dummy baseline:** assigns the same accident probability to every report and provides a reference for evaluating the logistic regression model.
- **Logistic regression:** allows us to address both research questions using one interpretable method. For RQ2a, we report odds ratios with 95% confidence intervals to describe associations between the selected characteristics and accident status. For RQ2b, the model estimates the probability that each report is classified as an accident, allowing reports to be ranked.

Some categories contain very few or no accidents. For example, "Runway Incursion" had no accident reports in the training period. Estimates for such categories are flagged as unstable and are not interpreted.

The classification threshold is selected by maximizing the F1 score on the validation data. Once selected, it remains fixed for the final test evaluation.

## 4.7 Evaluation metrics

Accuracy alone is not a suitable measure for this dataset. A model that classifies every report as an incident could achieve approximately 97% accuracy without identifying a single accident. For this reason, we use the following measures on the test data:

- **PR-AUC:** evaluates how well the model distinguishes accident reports from incidents across classification thresholds, relative to the baseline.
- **Precision:** the proportion of reports predicted as accidents that are actually recorded as accidents.
- **Recall:** the proportion of actual accident reports correctly identified by the model.
- **F1 score:** balances precision and recall at the selected threshold.
- **Confusion matrix:** summarizes correct classifications and both types of classification errors.
- **Calibration:** checks whether predicted probabilities correspond to observed accident proportions. For example, among reports assigned a probability of 10%, approximately 10% should be accidents if the model is well calibrated.

We also assess the effect of the unusual decline in reporting during 2020 by selecting the validation threshold again without that year. The number of reports fell from 19,261 in 2019 to 12,683 in 2020.

## 4.8 Results

### RQ2a: Associations with accident status

Results source: `reports/tables/rq2_odds_ratios.csv`.

[TBD: Present five to eight of the clearest associations with their odds ratios and 95% confidence intervals. Describe associations rather than causal effects and avoid interpreting unstable estimates.]

### RQ2b: Classification performance (2022–2025)

Results source: `reports/tables/rq2_test_metrics.csv`.

| Evaluation metric | Dummy baseline | Logistic regression |
|---|---|---|
| PR-AUC | [TBD] | [TBD] |
| Precision | [TBD] | [TBD] |
| Recall | [TBD] | [TBD] |
| F1 score | [TBD] | [TBD] |

[TBD: Include the confusion matrix, precision-recall curve (`reports/figures/rq2_pr_curve.png`), calibration plot (`reports/figures/rq2_calibration.png`) and sensitivity analysis excluding 2020 from threshold selection.]

## 4.9 Interpretation and practical implications

The potential application of this model is to prioritize reports for review by ranking those more likely to be recorded as accidents. However, the model is not designed to predict accidents before they happen or explain why they occur.

[TBD: Compare logistic regression with the baseline, explain the main findings and classification trade-offs in plain language, and discuss whether the results support this potential application. Confirm that the held-out test years were evaluated only once using the finalized model.]
