# 6. Evaluation and limitations


## 6.1 Evaluation approach

Before fitting the models, we documented our evaluation choices in `docs/evaluation_plan.md`. This helped us keep the evaluation consistent and avoid changing the methods simply because of the results we obtained. Each research question required a different approach, depending on the type of analysis and the information available.

| Research question | Method | Evaluation approach | Uncertainty or results to report |
|---|---|---|---|
| RQ1a: Reporting patterns by year, month, region and category | Counts and proportions | Check that each breakdown adds up to the total number of reports | Not required for complete counts of the observed dataset |
| RQ1b: Seasonal patterns in bird occurrences after accounting for airport differences | Poisson regression, or negative binomial regression if overdispersion is detected | Assess model fit and residuals | Month ratios vs January with 95% CIs: August about 14 times January (12.3 to 16.1), September about 10 times (8.7 to 11.5); February is not different from January (section 3) |
| RQ2: Accident report classification | Logistic regression compared with a dummy baseline | Chronological split; evaluate the 2022–2025 test period once | Odds ratios with 95% confidence intervals; test PR-AUC 0.276 vs 0.016 for the baseline, F1 0.303 (section 4) |
| RQ3: Unusual airport-category months | Seasonal benchmark and count model with prediction limits | Predict each year using only earlier months | In the 2022–2025 test years, the 99% limit held for 98.71% of months, with about 26 alerts a month (at most 45); the seasonal benchmark gave about 159 a month |

## 6.2 Sensitivity analysis and additional checks

We included several additional checks to understand whether our findings depend heavily on particular years, model assumptions or the amount of available data.

- **RQ2 – Impact of 2020:** The number of reports declined from 19,261 in 2019 to 12,683 in 2020. We assess whether removing 2020 from the validation period changes the selected classification threshold. Result: the threshold changed from 0.144 to 0.145 and F1 from 0.303 to 0.302, so 2020 did not change the conclusion.
- **RQ3 – Prediction limits and time window:** We compare alert counts and coverage using 95% and 99% prediction limits and examine the effect of excluding 2020. Result: on 2019–2021, the 95% limit gave about 51 alerts a month and the 99% limit about 20, so we chose 99% (coverage 99.01%). Without 2020 we would still choose 99% (about 24 a month). Training only on the last 5 years instead of all earlier months gave more alerts in the test years (about 39 a month instead of 26), so we kept all earlier months.
- **RQ3 – Availability of observations:** We examine how many airport-category pairs contain at least 12, 36 and 60 reports. Result: 2,046, 1,101 and 820 pairs respectively in 2001–2018 (`sql/05_rq3_panel.sql`, PR #56).
- **RQ1b – Variation in report counts:** We use negative binomial regression instead of Poisson regression only if the diagnostic checks indicate overdispersion, meaning the counts vary more than the Poisson model allows. Result: the Poisson model showed some overdispersion (Pearson chi2/df = 1.376, above our 1.2 cut-off), so we used negative binomial (alpha about 1.07). Leaving out 2020 gave almost the same month ratios (August about 14.7 times January).

## 6.3 Limitations of the study

**Nature of CADORS reports.** CADORS contains initial accounts of aviation occurrences. Transport Canada describes CADORS data as preliminary and updated as required with additional information or corrections (Reid, 2021). These reports may be incomplete and may be updated when additional information becomes available. Some category labels may therefore reflect information that was not known when the occurrence first took place.

**Use of a fixed dataset.** Our analysis is based on the CADORS files registered in `data/source_manifest.csv`. The dataset contains the latest available version of each report but does not preserve earlier versions. Although we split the data chronologically for modelling, our evaluation remains retrospective. We cannot fully recreate the information an analyst would have had at the original reporting date.

**Lack of flight-volume data.** We analyzed the number of reports rather than calculating occurrence rates per flight (decision log, 2026-11-15). Public flight-volume tables cover only some airports, and 22.74% of reports do not have an airport recorded. A higher number of occurrences at a particular airport or during a particular month does not necessarily indicate a higher level of risk. It could also reflect greater flight activity or differences in reporting practices.

**Changes in reporting practices.** There was a noticeable change in data completeness around 2000–2001. The proportion of reports missing an AOR number decreased from 85.5% in 2000 to 13.2% in 2001. Similarly, the proportion missing an aerodrome decreased from 54.9% to 13.5% (finding F-10). To reduce the effect of these changes on the models, we restricted the modelling period to 2001 onward.

**Growth in reporting over time.** The total number of reports increased from 3,083 in 1993 to 23,383 in 2025 (finding F-08). These counts are influenced by changes in reporting activity and should not be interpreted as direct evidence that aviation safety has improved or declined.

**Class imbalance.** Accident reports represent 3.34% of the training reports and 1.60% of the test reports. Since accidents are uncommon, achieving high precision may be difficult. We interpret PR-AUC relative to the accident prevalence in the evaluation data rather than relying only on its theoretical maximum of 1.

**No verified anomaly labels for RQ3.** We do not have an independently verified list of which airport-category months were genuinely unusual. Therefore, we cannot directly determine the false alarm rate. Instead, we report prediction interval coverage, the number of alerts generated per month and findings from reviewing a sample of alerts.

**Data file consistency.** At first, two of our five data files (`Occurrence_Category` and `Aircraft_Information`) did not match the registered checksums (PR #53). To fix this, the team switched to a shared copy of the database built from the registered files (decision log, 2026-11-26). I reran the RQ2 notebook on it (PR #63). Only 4 more incident reports were added to the test years, and all the RQ2 results stayed the same.

## 6.4 Practical implications and scope of the findings

Our analysis is designed to provide a better understanding of patterns within the available aviation occurrence reports. It can describe how reports vary over time, across regions and by category. It can also identify characteristics associated with accident status, support the prioritization of reports for review and highlight unusual months for specific airport-category combinations.

However, these findings cannot establish the causes of accidents, measure accident risk per flight, rank airports or operators by safety, or provide real-time warnings. These distinctions are important because the dataset represents reported occurrences rather than all aviation activity.

Overall, the project focuses on understanding historical reporting patterns and exploring how statistical models could support the review of aviation occurrence reports. The final conclusions about model performance and reliability will depend on the completed evaluations for each research question.

## References

Reid, S. (2021). The Civil Aviation Daily Occurrence Reporting System (CADORS). *Aviation Safety Letter*, Issue 2/2021. Transport Canada. https://tc.canada.ca/en/aviation/publications/aviation-safety-letter/issue-2-2021/civil-aviation-daily-occurrence-reporting-system-cadors
