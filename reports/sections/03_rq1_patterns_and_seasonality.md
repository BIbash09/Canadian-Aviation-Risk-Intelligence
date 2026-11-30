# 3. Historical Reporting Patterns and Seasonality (RQ1)

## 3.1 Analytical Methods and Rationale

To characterize multi-decade patterns in Civil Aviation Daily Occurrence Reporting System (CADORS) records (**Research Question 1**), the analysis combines descriptive exploratory aggregation (**RQ1a**, `notebooks/02_eda_rq1a.ipynb`) with a fixed-effects count regression model (**RQ1b**, `notebooks/03_rq1b_seasonality.ipynb`). All queries read directly from the reconciled PostgreSQL tables (`analytics.occurrence` and `core.occurrence_category` for RQ1a; `analytics.rq3_panel` for RQ1b) built from the registered 2026-10-15 CADORS snapshot (`407,168` total reports).

1. **Multi-Dimensional Exploratory Aggregation (`RQ1a`):** Complete calendar years (`1993–2025`, comprising `394,191` reports) are examined across annual, monthly, calendar-month, geographic, aerodrome, and occurrence-category dimensions, while partial `2026` records (`12,969` reports) are separated so incomplete-year totals do not distort multi-year trends. Because CADORS records do not include a flight-movement denominator, all aggregates measure **reporting volume** rather than operational risk or incident rates.
2. **Category Co-Occurrence Analysis (`RQ1a`):** Because CADORS occurrences can carry multiple category labels, pairwise co-occurrence is quantified using **support** (share of all `1993–2025` reports carrying both labels) and **lift** (the ratio of observed joint frequency to the frequency expected under statistical independence, $\text{Lift}(A,B) = P(A \cap B) / [P(A)P(B)]$). Filtering to pairs with at least `100` co-occurring reports and $\text{Lift} > 1.0$ prevents low-count noise from inflating association rankings.
3. **Seasonal Count Regression Model (`RQ1b`):** To isolate within-year seasonality in `Bird` reports (`2001–2025`, `59,319` aerodrome-month panel cells) from long-term reporting growth and aerodrome-level differences, we specify a log-linear generalized linear model (GLM) with categorical fixed effects for month of year, aerodrome (`aerodrome_id`), and year:
   $$\log\mathbb{E}[\text{Reports}_{i,y,m}] = \beta_0 + \gamma_m + \alpha_i + \delta_y$$
   where January ($m = 1$) serves as the reference month so $\exp(\gamma_m)$ represents the **ratio of expected reported counts in month $m$ relative to January**. A baseline Poisson fit yielded a Pearson $\chi^2 / \text{df}$ dispersion ratio of `1.376` (exceeding our `1.2` threshold), indicating mild overdispersion relative to the Poisson variance assumption. Consequently, a **Negative Binomial GLM** ($\alpha = 1.0693$, calibrated from excess Pearson dispersion) is used as the primary specification, accompanied by a joint likelihood-ratio test of the 11 month indicators and two sensitivity checks: (a) excluding `2020` to test sensitivity to pandemic-era reporting shifts, and (b) aggregating to a national monthly series without aerodrome fixed effects (fitted with its own dispersion parameter).

---

## 3.2 Long-Term Reporting Volume and Accident Share (`RQ1a`)

Across the `33` complete calendar years from `1993` through `2025`, CADORS logged **`394,191` reports** (`23,383` in `2025`), of which **`9,967` (`2.53%`)** were classified as accidents (`rq1a_yearly_reports.csv`). As shown in **Figure 1** (`reports/figures/rq1a_yearly_reports.png`) and **Figure 2** (`reports/figures/rq1a_monthly_series.png`), annual and monthly reporting volume rose substantially across four reporting periods:

* **Pre-2000 Baseline (`1993–1999`):** Annual volume averaged **`3,463` reports/year** (ranging from `2,971` in `1994` to `4,412` in `1999`), while accident-classified reports totaled **`2,750`** (`393`/year), representing **`11.35%`** of all reports during this period.
* **2000–2001 Reporting Transition (`2000–2001`):** Following administrative reporting expansions in `2000` (`4,927` reports) and `2001` (`6,125` reports), two-year volume reached `11,052` reports (`856` accidents, **`7.75%`**).
* **Post-Transition Expansion (`2002–2019`):** Annual volume grew steadily from `7,180` reports in `2002` to `19,261` reports in `2019` (`244,762` reports total; `5,211` accidents, **`2.13%`**). Because non-accident reports grew substantially while annual accident counts remained between `205` and `390` per year (`rq1a_yearly_reports.csv`), the annual accident share declined from `4.72%` (`2002`) to `1.24%` (`2019`).
* **2020 Contraction and Recent Volume (`2020–2025`):** Reported volume dropped to `12,683` reports in `2020` before rebounding to a series high of **`23,383` reports in `2025`** (`207` accidents, or **`0.89%`**), bringing `2020–2025` to `114,139` reports (`1,150` accidents, **`1.01%`**). Partial `2026` data in the snapshot accounts for `12,969` reports (`55` accidents, `0.42%`).

| Period | Complete Years | Total Reports | Mean Reports / Year | Accident Reports | Accident Share (%) |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **1993–1999 (Pre-Transition)** | 7 | 24,238 | 3,463 | 2,750 | 11.35% |
| **2000–2001 (Transition)** | 2 | 11,052 | 5,526 | 856 | 7.75% |
| **2002–2019 (Expansion)** | 18 | 244,762 | 13,598 | 5,211 | 2.13% |
| **2020–2025 (Recent)** | 6 | 114,139 | 19,023 | 1,150 | 1.01% |
| **All Complete Years (`1993–2025`)** | **33** | **394,191** | **11,945** | **9,967** | **2.53%** |

*Table 3.1: Summary of CADORS reporting volume and accident-classified share across reporting periods (`1993–2025`), derived from `reports/tables/rq1a_yearly_reports.csv`.*

---

## 3.3 Calendar-Month Profile, Regional Distribution, and Category Co-Occurrence (`RQ1a`)

### Calendar-Month Reporting Profile
Aggregating all `394,191` reports (`1993–2025`) by calendar month reveals a pronounced mid-year reporting peak (**Figure 3**, `reports/figures/rq1a_calendar_month.png`; `rq1a_calendar_month.csv`). Monthly volume is lowest in **February** (`25,963` reports, **`6.59%`**) and **January** (`27,553` reports, **`6.99%`**), climbs through spring, and peaks in **July** (`42,668` reports, **`10.82%`**) and **August** (`42,527` reports, **`10.79%`**)—roughly `1.64` times the February total.

### Geographic and Aerodrome Concentration
Across `1993–2025`, **`97.53%`** (`384,441` reports) occurred inside Canada and **`2.47%`** (`9,750` reports) occurred outside Canada or had unassigned country metadata (`rq1a_geography_summary.csv`). By Transport Canada region (**Figure 4**, left panel, `reports/figures/rq1a_geography_aerodromes.png`; `rq1a_regions.csv`), reporting volume is led by the **Prairie and Northern Region** (`125,448` reports, **`31.82%`**), followed by the **Quebec Region** (`83,282`, **`21.13%`**), **Ontario Region** (`80,119`, **`20.32%`**), **Pacific Region** (`64,403`, **`16.34%`**), **Atlantic Region** (`35,064`, **`8.90%`**), and **National Capital Region** (`5,875`, **`1.49%`**).

Exactly **`22.78%`** (`89,812` reports) have no recorded aerodrome identifier. Among aerodrome-linked occurrences (**Figure 4**, right panel; `rq1a_top15_aerodromes.csv`), reporting volume is concentrated at major hubs: the **top 10, top 15, and top 30 aerodromes** account for **`21.89%`** (`86,301` reports), **`26.26%`** (`103,502` reports), and **`36.14%`** (`142,453` reports) of all `1993–2025` CADORS reports, respectively, led by `CYYZ` (`19,429` reports, `4.93%`), `CYYC` (`12,669`, `3.21%`), `CYVR` (`12,618`, `3.20%`), and `CYUL` (`11,954`, `3.03%`).

### Top Occurrence Categories and Co-Occurrence Structure
Among individual category labels (`rq1a_top15_categories.csv`; **Figure 5**, `reports/figures/rq1a_top15_categories.png`), the highest-volume labels across `1993–2025` are **`Other`** (`135,362` reports, `34.34%`), **`ATM/CNS`** (`102,178`, `25.92%`), **`System/component failure or malfunction [non-powerplant]`** (`54,998`, `13.95%`), **`Aerodrome`** (`38,934`, `9.88%`), and **`Undershoot/overshoot`** (`33,569`, `8.52%`), with **`Bird`** ranking eighth overall (`22,341` reports, `5.67%`).

Evaluating pairwise co-occurrence across all `1993–2025` reports (`rq1a_category_pairs_lift.csv`; **Figure 6**, `reports/figures/rq1a_category_pairs_lift.png`) identifies distinct clusters of linked reporting labels (`>= 100` reports, $\text{Lift} > 1.0$):
* **Highest Lift Associations:** *Controlled flight into or toward terrain* + *Loss of control - inflight* exhibits the strongest relative association ($\text{Lift} = \mathbf{51.713}$, `439` reports, support = `0.1114%`), followed by *Evacuation* + *Fire/smoke (non-impact)* ($\text{Lift} = \mathbf{46.898}$, `229` reports, support = `0.0581%`).
* **Highest Support Runway-Event Pairs:** *Loss of control - ground* + *Runway excursion* combines high support (`1,159` reports, **`0.2940%`**) with strong lift ($\mathbf{35.970}$), alongside *Abnormal runway contact* + *Loss of control - ground* (`657` reports, support = `0.1667%`, $\text{Lift} = \mathbf{18.731}$) and *Abnormal runway contact* + *Runway excursion* (`497` reports, support = `0.1261%`, $\text{Lift} = \mathbf{15.173}$).

---

## 3.4 Seasonal Count Model for Bird Reports (`RQ1b`)

### Primary Negative Binomial Estimates
Across `2001–2025`, the aerodrome-month panel (`analytics.rq3_panel`) contains `59,319` `Bird` observations. In the primary Negative Binomial GLM ($\alpha = 1.0693$) controlling for aerodrome and year fixed effects (`reports/tables/rq1b_month_effects.csv`; **Figure 7**, `reports/figures/rq1b_month_effects.png`), the 11 calendar-month indicators are jointly highly significant ($\chi^2(11) = \mathbf{5,610.67}$, $p < 10^{-300}$).

Expected `Bird` report counts relative to **January** (`1.00`) remain near baseline in **February** (`0.92`, 95% CI `[0.77, 1.10]`, $p = 0.369$), rise in **March** (`1.43`, 95% CI `[1.22, 1.68]`, $p = 1.47 \times 10^{-5}$), and escalate sharply from spring through early autumn:
* **Spring Rise (`April–June`):** Ratios increase to **`2.51`** in April (`[2.16, 2.92]`), **`3.71`** in May (`[3.21, 4.29]`), and **`3.96`** in June (`[3.42, 4.57]`).
* **Late-Summer Peak (`July–September`):** Expected reported counts reach **`8.19`** times January in July (`[7.14, 9.40]`), peak in **August at `14.09` times January** (95% CI **`[12.32, 16.12]`**, $p < 10^{-300}$), and remain elevated at **`10.02`** times January in September (`[8.74, 11.48]`).
* **Autumn Decline (`October–December`):** Ratios taper to **`5.86`** in October (`[5.10, 6.75]`), **`2.90`** in November (`[2.50, 3.37]`), and **`1.54`** in December (`[1.31, 1.80]`).

| Month | Primary Ratio vs. Jan | Primary 95% CI | Primary $p$-value | Sensitivity: Excl. 2020 Ratio | Sensitivity: National (No Aerodrome FE) Ratio |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **Jan (Ref)** | 1.0000 | — | — | 1.0000 | 1.0000 |
| **Feb** | 0.9229 | [0.7748, 1.0993] | 0.369 | 0.9303 | 0.8824 |
| **Mar** | 1.4309 | [1.2168, 1.6827] | 1.47e-05 | 1.4608 | 1.3821 |
| **Apr** | 2.5082 | [2.1574, 2.9159] | 5.41e-33 | 2.6541 | 2.0184 |
| **May** | 3.7149 | [3.2135, 4.2945] | 2.02e-70 | 3.9200 | 2.8316 |
| **Jun** | 3.9551 | [3.4240, 4.5686] | 6.19e-78 | 4.0977 | 3.3603 |
| **Jul** | 8.1887 | [7.1362, 9.3964] | 3.64e-197 | 8.5121 | 6.6163 |
| **Aug** | **14.0911** | **[12.3173, 16.1203]** | **< 1e-300** | **14.6906** | **9.8016** |
| **Sep** | 10.0214 | [8.7449, 11.4841] | 4.89e-241 | 10.2537 | 6.7435 |
| **Oct** | 5.8634 | [5.0971, 6.7450] | 3.10e-135 | 6.0264 | 4.0212 |
| **Nov** | 2.9034 | [2.5036, 3.3669] | 3.66e-45 | 3.0327 | 2.4713 |
| **Dec** | 1.5375 | [1.3101, 1.8044] | 1.39e-07 | 1.5839 | 1.4735 |

*Table 3.2: Estimated monthly ratios of expected `Bird` reports relative to January (`2001–2025`), comparing the primary Negative Binomial fixed-effects model against sensitivity specifications (`reports/tables/rq1b_month_effects.csv`).*

### Diagnostics and Sensitivity Checks
Residual diagnostics (**Figure 8**, `reports/figures/rq1b_residual_diagnostics.png`) confirm that switching from Poisson to Negative Binomial ($\alpha = 1.0693$) accommodates right-skewed count dispersion across aerodrome-month cells, with deviance residuals centered around zero and expected upper-tail skew at major hubs. Both sensitivity checks corroborate the seasonal shape (**Table 3.2**; **Figure 7**):
1. **Excluding `2020`:** Dropping the pandemic year yields nearly identical month ratios and a slightly higher August peak (`14.69`), confirming that `2020` anomalies do not drive the seasonal curve.
2. **National Monthly Series (No Aerodrome Fixed Effects):** Fitting the aggregated national monthly series with its own dispersion parameter preserves the exact July–September peak structure (August ratio = **`9.80`**, 95% CI `[8.38, 11.46]`, $p = 1.45 \times 10^{-180}$), confirming that the late-summer seasonal concentration holds both within individual aerodromes and nationally.

---

## 3.5 Limitations and Scope of Interpretation

1. **Reporting Volume vs. Flight Risk:** CADORS captures reported occurrences without an exposure denominator (such as aircraft movements, flight hours, or seasonal wildlife density). Higher counts in summer months, specific regions, or major aerodromes reflect **reporting volume** and cannot be interpreted as per-flight probability or safety risk.
2. **The 2000–2001 Reporting Change:** The sharp increase in annual reports after `2000–2001` and the accompanying drop in accident share (`11.35%` pre-2000 vs. `1.01%` in `2020–2025`, `rq1a_yearly_reports.csv`) reflect the 2000–2001 reporting change rather than a proportional shift in underlying aviation hazards.
3. **Aerodrome Linkage Coverage:** Because `22.78%` of `1993–2025` reports lack an aerodrome identifier (and `analytics.rq3_panel` is restricted to Canadian aerodrome-linked occurrences from `2001–2025`), en-route or unlinked wildlife occurrences are excluded from the RQ1b fixed-effects panel.
4. **Multi-Label Category Coding:** Category assignments depend on Transport Canada coding conventions, including high usage of the generic `Other` label (`34.34%` of reports), which can absorb occurrences that might otherwise split across specific operational categories.

---

## Figures and Source Artifacts Referenced
* **Figure 1 (`reports/figures/rq1a_yearly_reports.png`):** Annual CADORS reports and accident share (`1993–2025`, with `2026` marked partial).
* **Figure 2 (`reports/figures/rq1a_monthly_series.png`):** Monthly CADORS report volume over time (`1993–2025`).
* **Figure 3 (`reports/figures/rq1a_calendar_month.png`):** Aggregate calendar-month reporting profile (`1993–2025`).
* **Figure 4 (`reports/figures/rq1a_geography_aerodromes.png`):** Reports by Transport Canada region and the 15 aerodromes with the most reports (`1993–2025`).
* **Figure 5 (`reports/figures/rq1a_top15_categories.png`):** Annual report share of the top 15 CADORS category labels (`1993–2025`).
* **Figure 6 (`reports/figures/rq1a_category_pairs_lift.png`):** Top 15 co-occurring category pairs ranked by lift (`>= 100` reports, `1993–2025`).
* **Figure 7 (`reports/figures/rq1b_month_effects.png`):** Estimated monthly ratios of expected `Bird` reports relative to January with 95% confidence intervals and sensitivity runs (`2001–2025`).
* **Figure 8 (`reports/figures/rq1b_residual_diagnostics.png`):** Deviance and Pearson residual diagnostics for the primary `Bird` Negative Binomial count model.
