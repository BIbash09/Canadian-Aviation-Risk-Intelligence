# 5. RQ3: Which Aerodrome–Category Months Have Unusually Many Reports?

*Results from `notebooks/05_rq3_monitoring.ipynb` (issue #41), run on 2026-11-28. The design was frozen in `docs/evaluation_plan.md` (RQ3, items 1–8) before the model was fitted.*

## 5.1 Research objectives

RQ3 asks whether a simple monitoring model can point a safety analyst to the aerodrome–category months that had more reports than their own history predicts. We divided it into two parts:

- **RQ3a:** Which aerodrome–category months have more reports than expected?
- **RQ3b:** How stable and manageable are those flags: interval coverage, alerts per month, persistence and the effect of sparse series?

A flagged month **warrants review**. It is not a finding of higher risk: the counts are reports, and without movement data they cannot be turned into rates (Section 2.1).

## 5.2 Data and monitored series

The model uses `analytics.rq3_panel` (Section 2.4): monthly report counts for each aerodrome–category pair in Canada from 2001 to 2025, with months without reports counted as zero from the pair's first report. Of 11,857 pairs, the 2,046 with at least 12 reports in 2001–2018 are monitored (freeze item 2). They cover 31 categories and 583,585 series-months. Most months are empty: across the whole panel, 92.9% of series-months have no report.

## 5.3 Method and why it fits

The counts are small whole numbers with many zeros, a seasonal pattern and long-term growth in reporting (Section 2.3), so a model for counts fits better than one for continuous values. For each category, one generalized linear model with a Poisson distribution is fitted across all its monitored aerodromes, with a level for each aerodrome, an effect for each calendar month and a linear trend. Pooling the aerodromes of a category lets the month effects and the trend be estimated from many series, while each aerodrome keeps its own level; a separate model for every series would have too few reports to estimate twelve month effects. When the Pearson dispersion of the Poisson fit on the training months is above 1.5, the category is refitted as a negative binomial model, which allows more variation (freeze item 4). This happened in 65 of the 217 fits, and every fit converged.

A month is flagged when its count is above the upper limit of a prediction interval for that month: a count that the fitted distribution exceeds with a probability of only 5% or 1%. This is a limit for a new count, not a confidence interval for the mean (freeze item 5). The benchmark is the mean of the same calendar month in the previous three years, with a Poisson limit around it (freeze item 3); it needs no model and shows what a simple rule would do. Table 5.1 summarises the design.

**Table 5.1**
*RQ3 design*

| Element | Choice |
|---|---|
| Unit | Aerodrome–category month, 2001–2025 |
| Monitored series | 2,046 pairs with at least 12 reports in 2001–2018 |
| Model | Poisson GLM per category (negative binomial if overdispersed): aerodrome level, month-of-year effects and a linear trend |
| Benchmark | Mean of the same month in the previous three years |
| Alert rule | Count above the upper prediction limit (95% or 99%) |
| Evaluation | Rolling by year, 2019–2025: each year predicted from earlier months only |
| Limit level | Chosen on 2019–2021; test years 2022–2025 scored once |

## 5.4 Rolling evaluation

Time is never shuffled (freeze item 6). For each year from 2019 to 2025, the model is fitted on all earlier months and predicts that year's twelve months, as an analyst would have done at the start of each year. The level of the limit was chosen on 2019–2021 with a rule written before the test years were scored: take the level whose coverage is closest to its nominal value, and prefer 99% unless 95% is closer by more than 0.5 points. The test years 2022–2025 were then scored once (decision log, 2026-11-28).

## 5.5 Results

### Choice of the limit

On 2019–2021, the 99% limit covered 99.01% of series-months, almost exactly its nominal level, while the 95% limit covered 97.53% (Table 5.2). The rule therefore chose 99%. With 2020 left out, it chose the same level (98.85% coverage).

**Table 5.2**
*Coverage and alerts on the tuning years 2019–2021*

| Method | Level | Coverage | Alerts | Alerts per month |
|---|---|---:|---:|---:|
| Model | 95% | 97.53% | 1,820 | 50.6 |
| Model | 99% | 99.01% | 732 | 20.3 |
| Benchmark | 95% | 92.53% | 5,504 | 152.9 |
| Benchmark | 99% | 93.91% | 4,488 | 124.7 |

### Test years 2022–2025

At the 99% limit, the model's limit held for 98.71% of test series-months and flagged 1,268 months: 26.4 per month on average and at most 45 (Table 5.3). The benchmark flagged six times as many, 7,640 months or 159.2 per month, because its limit covered only 92.22% of months. A list of about 26 aerodrome–category months is practical to review each month; a list of about 160 is not.

The benchmark had the smaller mean absolute error (0.63 reports, against 0.71 for the model). Its expected counts follow recent levels closely, but its limits are far too narrow. The model's advantage is therefore a calibrated, manageable alert rate, not more accurate expected counts.

**Table 5.3**
*Test years 2022–2025 at the 99% limit*

| Year | Model coverage | Model alerts per month | Benchmark coverage | Benchmark alerts per month |
|---|---:|---:|---:|---:|
| 2022 | 98.98% | 20.9 | 92.54% | 152.6 |
| 2023 | 98.71% | 26.4 | 91.48% | 174.2 |
| 2024 | 98.58% | 29.0 | 92.10% | 161.6 |
| 2025 | 98.57% | 29.3 | 92.75% | 148.2 |
| 2022–2025 | 98.71% | 26.4 | 92.22% | 159.2 |

From 2022 to 2025, coverage fell slightly, alerts per month rose from 20.9 to 29.3 and the mean absolute error rose from 0.67 to 0.77 (Figures 5.1 and 5.2). A model fitted on all months since 2001 adapts slowly when a series changes, so later years produce more flags.

**Figure 5.1**
*Coverage of the 99% limit by year*

![Coverage of the 99% limit by year](../figures/rq3_coverage_by_year.png)

**Figure 5.2**
*Months flagged as "warrants review" per month, model and benchmark (test years shaded)*

![Alerts per month](../figures/rq3_alerts_per_month.png)

### Persistence and sparse series

The 1,268 test flags fell on 505 aerodrome–category pairs. 137 pairs were flagged three or more times, and 23.6% of flags followed a flag for the same pair in the previous month (Table 5.4). Repeated flags point to a lasting rise in reporting rather than a single unusual month, so such a pair is best reviewed as one trend.

Sparse series were flagged less often, not more: 0.68% of months for pairs with 12–35 reports in 2001–2018, against 1.96% for pairs with 60 or more. Small counts still matter: 16.0% of flags involved only one or two reports, which can exceed the limit when a pair expects almost none.

**Table 5.4**
*Persistence and sparse series in the test years*

| Measure | Value |
|---|---:|
| Pairs with at least one flag | 505 |
| Pairs flagged three or more times | 137 |
| Flags that follow a flag in the previous month | 23.6% |
| Flags with only one or two reports | 16.0% |
| Months flagged, pairs with 12–35 / 36–59 / 60+ reports in 2001–2018 | 0.68% / 1.40% / 1.96% |

### Sensitivity to the training window

Training on the last five years only, instead of all earlier months, made the expected counts more accurate (mean absolute error 0.63 against 0.71 in the test years) but the limits less reliable: coverage fell to 98.08% and alerts rose to 39.2 per month (Table 5.5). The longer window gives the more stable alert list.

**Table 5.5**
*Training window at the 99% limit*

| Training months | Period | Coverage | Alerts per month | Mean absolute error |
|---|---|---:|---:|---:|
| All earlier months | Tuning 2019–2021 | 99.01% | 20.3 | 0.69 |
| All earlier months | Test 2022–2025 | 98.71% | 26.4 | 0.71 |
| Last 5 years | Tuning 2019–2021 | 98.80% | 24.6 | 0.59 |
| Last 5 years | Test 2022–2025 | 98.08% | 39.2 | 0.63 |

### Review of 20 flags

A reproducible random sample of 20 test-year flags was reviewed from their counts and history (`docs/rq3_flag_review.md`). Seven belong to pairs flagged eight or more times, which points to a lasting rise in reporting; one is a large single-month spike, with 43 "Other" reports at one aerodrome in December 2025, twice the limit; six are isolated small clusters; and six are small counts in sparse series that are likely chance. Figure 5.3 shows the monitored series with the most reports in 2019–2025, with its expected counts, its 99% limit and its flagged months.

**Figure 5.3**
*Example series: reports, expected counts and the 99% limit, 2019–2025*

![Example series](../figures/rq3_example_series.png)

## 5.6 Answer to RQ3

**RQ3a.** Each month, about 26 of the 2,046 monitored aerodrome–category pairs (1.3%) have more reports than their history predicts and warrant review. **RQ3b.** The 99% limit is well calibrated on unseen years (98.71% coverage), the alert burden is six times lower than with the benchmark and rises only slowly, about a quarter of flags repeat the previous month, and sparse series are not flagged more often than busy ones.

## 5.7 Limitations

- **No ground truth.** We cannot tell which flags matter, so we report coverage and alert burden, not a false-positive rate (freeze item 8). The 20-flag review used counts, not the report texts.
- **Counts are reports, not risk.** A flag can reflect more reporting, a change in practice or more traffic, as well as more occurrences.
- **One trend per category.** The aerodromes of a category share one trend, so an aerodrome whose reporting changes differently is flagged repeatedly until the model catches up.
- **Frozen snapshot.** All flags come from the snapshot downloaded on 2026-10-15, and later corrections to CADORS would change the counts. In live use, the model would be refitted as new months arrive.
- **Reports without an aerodrome** (22.74%) cannot be monitored at aerodrome level.