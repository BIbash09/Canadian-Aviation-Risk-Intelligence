# 4. RQ2: Which reports are recorded as accidents?

*Results from `notebooks/04_rq2_classification.ipynb` (issue #40), first run on 2026-11-25 and rerun on the shared database on 2026-11-26 (PR #63).*

## 4.1 Research objectives

The purpose of RQ2 is to understand which characteristics are associated with an aviation occurrence being recorded as an accident rather than an incident. We divided this question into two parts:

- **RQ2a:** Which characteristics available at or before the start of an occurrence are associated with accident status?
- **RQ2b:** How well can a model trained on historical reports identify accident reports in later years?

Both questions focus on historical reporting patterns. Our aim is not to identify the causes of accidents or estimate the actual risk of flying.

## 4.2 Target variable and study population

The target variable, `is_accident`, indicates whether a report is classified as an accident. Across all years, the dataset contains 10,026 accident reports and 397,142 incident reports. Accidents therefore account for approximately 2.5% of all reports, making class imbalance an important consideration in our analysis.

We restricted the modelling dataset to Canadian reports from 2001 to 2025 that involved a single aircraft. Around 7% of reports involved multiple aircraft. Since each aircraft has its own characteristics but accident status is recorded at the report level, including these occurrences would require a potentially arbitrary choice of aircraft. We excluded them to maintain one row per report. Reports with no aircraft recorded (27.40%, finding F-06) were also excluded, because they have no aircraft characteristics to use.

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
| Training | 151,580 | 5,063 | 3.34% |
| Validation | 26,573 | 557 | 2.10% |
| Test | 46,369 | 741 | 1.60% |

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

Accuracy alone is not a suitable measure for this dataset. A model that classifies every report as an incident could achieve about 97–98% accuracy without identifying a single accident. For this reason, we use the following measures on the test data:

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

Compared with aeroplanes, the cruise phase and commercial operators:

- The "Ground handling" label had the highest odds of being recorded as an accident (odds ratio 37.4, 95% CI 22.9–61.1).
- Gliders (11.9), ultralights (8.8) and helicopters (3.2) had higher odds than aeroplanes.
- The roll-out (8.6), hover (8.3), landing (8.1) and takeoff (4.0) phases had higher odds than cruise.
- Private operators (3.3) and the "Turbulence encounter" label (3.3) had about three times the odds.
- The "ATM/CNS" (0.013) and "Airprox" (0.007) labels had much lower odds, as these are mostly incident-type reports.
- "Runway Incursion" and the "other" groups for region and flight rule had almost no accidents, so their estimates are unstable and are not interpreted.

These are associations in how reports were recorded, not causes of accidents.

### RQ2b: Classification performance (2022–2025)

Results source: `reports/tables/rq2_test_metrics.csv`.

| Evaluation metric | Dummy baseline | Logistic regression |
|---|---|---|
| PR-AUC | 0.016 | 0.276 |
| Precision | 0.000 | 0.341 |
| Recall | 0.000 | 0.273 |
| F1 score | 0.000 | 0.303 |

The baseline gives every report the training accident share (3.34%), which is below 0.5, so it never predicts an accident. Its PR-AUC therefore equals the test accident share.

At the threshold selected on the validation years (0.144), the model flagged 592 of the 46,369 test reports:

| | Predicted accident | Predicted incident |
|---|---|---|
| **Recorded accident** | 202 | 539 |
| **Recorded incident** | 390 | 45,238 |

![Precision–recall curve, test years 2022–2025](../figures/rq2_pr_curve.png)

![Calibration, test years 2022–2025](../figures/rq2_calibration.png)

The calibration curve stays close to the diagonal for most reports but sits above it for the highest-scored group: where the model predicts about 8%, about 11% were accidents, so it slightly underestimates these reports.

When the threshold was selected again without 2020, it changed from 0.144 to 0.145 and F1 changed from 0.303 to 0.302, so the drop in reporting in 2020 did not affect the result.

## 4.9 Interpretation and practical implications

The potential application of this model is to prioritize reports for review by ranking those more likely to be recorded as accidents. However, the model is not designed to predict accidents before they happen or explain why they occur.

The model ranks accident reports well above chance: its PR-AUC (0.276) is about 17 times the baseline (0.016). This supports using it to sort new reports so that likely accident reports are reviewed first. However, at the selected threshold it still misses about three in four accidents, and about two in three flagged reports are incidents, so it should support an analyst's judgement rather than replace it. The test years were evaluated only once, after every choice had been fixed on the training and validation years.
