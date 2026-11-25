# Evaluation plan - decisions to freeze after profiling

The choices below were proposed from profiling and frozen on 2026-11-20 before any model was fitted; see "Freeze record" at the end.

## Accident-status analysis

Record the exact source label, codes and exclusions. Specify whether the task is retrospective association or classification at a defined reporting point. Define feature availability, including any dependence on later reports or investigations. Injuries, damage, accident-revealing categories and narrative terms require particular scrutiny for leakage.

Build one row per occurrence, or explicitly justify an alternative clustered design. Do not split aircraft rows from one occurrence between training and test sets. Record the handling of multiple aircraft before modelling.

Use earlier observations for training, a subsequent period for tuning and thresholds, and the latest eligible complete period for final testing. Dates depend on coverage and rare-class counts. Fit all preprocessing and any resampling within training data only. Do not rebalance validation/test sets to hide the actual prevalence.

Compare a dummy baseline with logistic regression. Report accident prevalence, precision, recall, F1, confusion matrix, clearly defined average precision or PR-AUC, and calibration if probabilities are interpreted. Add uncertainty and sensitivity checks appropriate to the dependence structure. Association estimates do not establish causes.

## Target and features (issue #4)

**Status:** proposed on 2026-10-29 from the registered snapshot and confirmed by Milan in the freeze record below (2026-11-20). Evidence: `notebooks/01_data_profiling.ipynb` (`docs/profiling/`) and the PostgreSQL tables in `sql/` (issue #13). Each confirmed choice is in `agile/decision_log.md`.

### Target

- **Field:** `occurrencetypedescriptione` (`core.occurrence.occurrence_type`). It holds exactly two labels, Accident (10,026 reports) and Incident (397,142); there are no blanks or unknowns, so no status exclusions are needed.
- **Consistency check:** all 1,248 reports with at least one fatality are labelled Accident. TP 4044 (s. 4.1) defines a fatal injury as making an occurrence an accident.
- **Not a target:** `occurrence_class_type_elbl` (TSB class) is empty for 92.2% of reports and is assigned later by the TSB. It is excluded as a target and as a predictor.
- **Prevalence:** 2.46% of all reports. It falls over time: 10.95% of reports in 1993–2000, 3.09% in 2001–2010, 1.67% in 2011–2018, 1.26% in 2019–2021, 0.98% in 2022–2023 and 0.85% in 2024–2025 (complete years). Any model must allow for this time effect, and evaluation must keep the real prevalence of each period.

### Unit of analysis (proposal: option A)

| Option | Reports | Accidents | Comment |
|---|---|---|---|
| **A. Reports with exactly one aircraft** | 265,286 | 9,777 (97.5% of all accidents) | One row per occurrence; aircraft attributes are unambiguous |
| B. All reports with aircraft rows | 295,591 | 9,975 | Needs a rule to combine several aircraft (for example "any aircraft in phase X") |
| C. All reports | 407,168 | 10,026 | 111,577 reports have no aircraft row (51 accidents), so aircraft predictors are missing |

Reports with two or more aircraft (30,305; accident share 0.65%) are described separately under option A; reports without an aircraft row have an accident share of 0.05%.

### Decision point and feature availability (proposal)

**Decision point:** when the report is filed in CADORS. The snapshot holds the latest version of each report, not the version known at filing (frozen-snapshot limitation below). RQ2b is therefore limited to retrospective discrimination using conditions that exist before or at the start of the occurrence.

| Feature | Source | Known before the outcome? | Proposed use |
|---|---|---|---|
| `aircraft_category` | aircraft | yes | candidate predictor (10 levels; 1.54% empty among option A reports) |
| `flight_phase` | aircraft | yes | candidate predictor (19 levels; 0.13% empty) |
| `operator_type` | aircraft | yes | candidate predictor (4 levels; 2.70% empty) |
| `flight_rule` | aircraft | yes | candidate predictor with an explicit "missing" level (48.26% empty) |
| `day_or_night` | occurrence | yes | candidate predictor with an explicit "missing" level (15.66% empty) |
| Month of year, `tc_region`, aerodrome recorded (yes/no) | occurrence | yes | context predictors |
| Year | occurrence | yes | trend term (prevalence falls over time) |
| Context category labels (for example ATM/CNS, Bird, Medical, Turbulence encounter) | category | at filing | candidate predictors, after the team reviews the list |
| Outcome-describing category and event labels (table below) | category, events | describe the outcome | **exclude from RQ2b**; describe only |
| `damage`, `fatalities`, `injuries`, `tsb_class`, `tsb_occurrence_number` | aircraft, occurrence | no (outcome or later investigation) | **exclude** |

### Outcome-revealing labels (evidence for the exclusions)

Share of reports recorded as accidents among reports that carry each label (complete years 1993–2025):

| Label | Source | Reports | Accident share |
|---|---|---|---|
| Fire/smoke (post-impact) | category | 147 | 98.6% |
| Controlled flight into or toward terrain | category | 2,203 | 94.5% |
| Collision with terrain | aircraft event | 3,631 | 94.5% |
| Loss of control - inflight | category | 1,519 | 78.6% |
| Hard landing | aircraft event | 1,624 | 71.8% |
| Loss of control - ground | category | 3,688 | 64.8% |
| Abnormal runway contact | category | 3,749 | 61.3% |
| Collision with obstacle(s) during take-off or landing whilst airborne | category | 2,653 | 60.0% |
| Collision with object | aircraft event | 2,359 | 52.5% |
| Forced landing | aircraft event | 2,457 | 46.8% |
| Ground collision | category | 908 | 40.9% |
| Runway excursion | category | 3,444 | 35.2% |
| Damage: Destroyed / Substantial / Minor / No Damage | aircraft (option A reports) | 713 / 5,384 / 3,392 / 206,953 | 97.6% / 94.9% / 7.1% / 0.1% |

These labels describe what happened rather than the conditions before it, so a classifier using them would mostly re-read the label. Two labels need a team decision: "Low altitude operations" (63.9%) and "Unknown or undetermined" (34.6%).

### Chronological splits (proposal)

Single-aircraft reports (option A), complete years only. 1993–2000 is described but not modelled, because reporting practice changed around 2000–2001 (finding F-10).

| Split | Years | Reports | Accidents | Accident share |
|---|---|---|---|---|
| Train | 2001–2018 | 155,823 | 5,242 | 3.36% |
| Validation (tuning and threshold) | 2019–2021 | 27,462 | 573 | 2.09% |
| Test (used once, at the end) | 2022–2025 | 48,832 | 761 | 1.56% |

- **Baseline:** a dummy classifier that predicts the training prevalence. Its PR-AUC equals the test prevalence (1.56%), which is the bar a model must clear.
- **Model:** logistic regression on the confirmed predictors; Firth or grouped categories if sparse cells cause separation.
- **Metrics:** PR-AUC, precision, recall and F1 at a threshold chosen on validation, a confusion matrix, and calibration on the test period.
- **Caveat:** validation includes 2020 (the COVID-19 drop in reports, 12,683 against 19,261 in 2019); check the threshold's sensitivity to leaving 2020 out.

### Question for the professor (if the team agrees)

The snapshot does not record what was known when each report was filed. Is it acceptable to limit RQ2b to retrospective discrimination using pre-occurrence conditions, with outcome-describing labels excluded?

## Seasonal counts and monitoring

Define eligible airports, categories, observed months and minimum historical coverage. Compare a simple seasonal baseline with a justified count model. Check overdispersion before selecting negative binomial regression. Use no exposure term: movement data is not used (decision of 2026-11-15).

Use rolling historical evaluation, not randomly shuffled months. Select thresholds using pre-test data. Use prediction limits for counts, not confidence intervals for their mean. Report interval coverage, alerts per month, persistence, sparse-series effects and sensitivity to the chosen window and threshold.

Without independent anomaly labels, a measured true false-positive rate is unavailable. Record alert burden and reviewed flag plausibility instead. Known events and synthetic count increases can be supplementary checks if clearly labelled; they are not comprehensive ground truth. Address multiple monitored series when choosing the review workload.

## Frozen snapshot limitation

Later revisions may appear in a historical snapshot. Without historical versions or reliable availability timestamps, retrospective backtesting cannot prove what a real-time analyst would have known then. State this alongside every early-warning interpretation.

## Freeze record
**Status:** frozen on 2026-11-20, before any model is fitted; the RQ2 context labels were agreed in issue #35. Reviewer: Bishal. Any later change is recorded in `agile/decision_log.md` with its reason and consequence.

**Source:** the CADORS snapshot registered on 2026-10-15 (`data/source_manifest.csv`), the project's only dataset (decision log, 2026-11-15), loaded with `sql/` (issue #13). Counts are reports, never rates or risk.

### RQ2: accident-status classification

| # | Item | Frozen choice |
|---|---|---|
| 1 | Unit of analysis | Reports with exactly one aircraft (option A above), one row per report. |
| 2 | Population | Reports that occurred in Canada, complete years 2001–2025 (decision log, 2026-11-14). |
| 3 | Target | `is_accident`: `occurrencetypedescriptione` is Accident. |
| 4 | Splits | Train 2001–2018; validation 2019–2021; test 2022–2025. The test years are scored once, at the end. The split counts above are before the Canada filter and will be recomputed after it. |
| 5 | Predictors | `aircraft_category`, `flight_phase`, `operator_type`, `flight_rule` and `day_or_night` (each with an explicit "missing" level), month of year, `tc_region`, aerodrome recorded (yes/no), and year as a trend term. Context category labels (decision log, 2026-11-20), one yes/no indicator each: ATM/CNS; Airprox/TCAS alert/loss of separation/(near) midair collisions; Navigation Errors; Aerodrome; Runway incursion - vehicle, aircraft or person; Runway Incursion; Bird; Wildlife; Runway incursion - animal; Turbulence encounter; Wind shear or thunderstorm; Icing; System/component failure or malfunction [non-powerplant]; System/component failure or malfunction [powerplant]; Fuel related; Fire/smoke (non-impact); Medical; Security related; Cabin safety events; Ground handling; External load related occurrences. |
| 6 | Excluded fields | `damage`, `fatalities`, `injuries`, `tsb_class` and `tsb_occurrence_number`; every outcome-describing category and event label in the table above; "Low altitude operations" and "Unknown or undetermined" (decision log, 2026-11-16); "Other", "Undershoot/overshoot", "Abrupt manoeuvre" and "Evacuation" as ambiguous, and "Glider towing related events" and "Unintended flight in IMC" as too rare (decision log, 2026-11-20). |
| 7 | Baseline | A dummy model that predicts the training class shares. Its PR-AUC equals the test prevalence, the bar a model must clear. |
| 8 | Model | Logistic regression, fitted on the training years: odds ratios with 95% intervals for association, and predicted probabilities for classification. Grouped levels or Firth correction if sparse cells cause separation. |
| 9 | Threshold | Chosen on the validation years only (2019–2021), as the threshold that maximises F1, and not changed after the test years are scored. |
| 10 | Metrics | On the test years: PR-AUC, precision, recall, F1, confusion matrix and calibration. |

### RQ3: unusual airport-category months

| # | Item | Frozen choice |
|---|---|---|
| 1 | Unit and source | `analytics.rq3_panel` (`sql/05_rq3_panel.sql`): monthly reports per aerodrome × category, reports in Canada at a recorded aerodrome, 2001–2025. A month with no reports counts as 0 from the pair's first report (decision log, 2026-11-14). Reports without an aerodrome are outside RQ3. |
| 2 | Eligible series | At least 12 reports in 2001–2018. 2,046 pairs are eligible; 1,101 would pass at 36 reports and 820 at 60 (sql/05_rq3_panel.sql, check 4, run on 2026-11-21). Across the 11,857 series in the panel, 92.9% of the 2,567,460 months have no report. |
| 3 | Benchmark | The mean of the same calendar month in the previous three years. |
| 4 | Count model | Poisson with month-of-year effects and a trend; negative binomial only if the overdispersion check on the training months calls for it. |
| 5 | Alert rule | A month is flagged when its count is above the upper prediction limit, never a confidence interval for the mean. The level (95% or 99%) is chosen on the tuning years. |
| 6 | Evaluation | Rolling, never shuffled: for each year, fit on all earlier months and predict that year's 12 months. The limit is chosen on 2019–2021 and 2022–2025 is scored once, as for RQ2. Sensitivity check: the limit rechosen with 2020 left out. |
| 7 | Metrics | Interval coverage, alerts per month, persistence (repeated flags for the same pair), sparse-series effects, and sensitivity to the window and the limit. |
| 8 | Ground truth | None exists, so report the alert burden and a reviewed sample of flags, not a false-positive rate. The frozen-snapshot limitation above applies to every flag. |