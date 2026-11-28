# 2. Historical Reporting Patterns and Seasonality (RQ1)

## 2.1 Analytical Methods and Rationale

To characterize multi-decade patterns in Civil Aviation Daily Occurrence Reporting System (CADORS) records (**Research Question 1**), the analysis combines descriptive exploratory aggregation (**RQ1a**, `notebooks/02_eda_rq1a.ipynb`) with a fixed-effects count regression model (**RQ1b**, `notebooks/03_rq1b_seasonality.ipynb`). All queries read directly from the reconciled PostgreSQL tables (`analytics.occurrence` and `core.occurrence_category` for RQ1a; `analytics.rq3_panel` for RQ1b) built from the registered 2026-10-15 CADORS snapshot (`407,168` total reports).

1. **Multi-Dimensional Exploratory Aggregation (`RQ1a`):** Complete calendar years (`1993–2025`, comprising `394,191` reports) are examined across annual, monthly, calendar-month, geographic, aerodrome, and occurrence-category dimensions, while partial `2026` records (`12,969` reports) are separated so incomplete-year totals do not distort multi-year trends. Because CADORS records do not include a flight-movement denominator, all aggregates measure **reporting volume** rather than operational risk or incident rates.
2. **Category Co-Occurrence Analysis (`RQ1a`):** Because CADORS occurrences can carry multiple category labels, pairwise co-occurrence is quantified using **support** (share of all `1993–2025` reports carrying both labels) and **lift** (the ratio of observed joint frequency to the frequency expected under statistical independence, $\text{Lift}(A,B) = P(A \cap B) / [P(A)P(B)]$). Filtering to pairs with at least `100` co-occurring reports and $\text{Lift} > 1.0$ prevents low-count noise from inflating association rankings.
3. **Seasonal Count Regression Model (`RQ1b`):** To isolate within-year seasonality in `Bird` reports (`2001–2025`, `59,319` aerodrome-month panel cells) from long-term reporting growth and aerodrome-level differences, we specify a log-linear generalized linear model (GLM) with categorical fixed effects for month of year, aerodrome (`aerodrome_id`), and year:
   $$\log\mathbb{E}[\text{Reports}_{i,y,m}] = \beta_0 + \gamma_m + \alpha_i + \delta_y$$
   where January ($m = 1$) serves as the reference month so $\exp(\gamma_m)$ represents the **ratio of expected reported counts in month $m$ relative to January**. A baseline Poisson fit yielded a Pearson dispersion ratio of $\chi^2 / \text{df} = 1.376$, indicating overdispersion relative to the Poisson variance assumption. Consequently, a **Negative Binomial GLM** ($\alpha = 26.7443$) is used as the primary specification, accompanied by a joint likelihood-ratio test of the 11 month indicators and two sensitivity checks: (a) excluding `2020` to test sensitivity to pandemic-era reporting shifts, and (b) aggregating to a national monthly series without aerodrome fixed effects.

---

## 2.2 Long-Term Reporting Volume and Accident Share (`RQ1a`)

Across the `33` complete calendar years from `1993` through `2025`, CADORS logged **`394,191` reports** (`23,383` in `2025`), of which **`9,967` (`2.53%`)** were classified as accidents (`rq1a_yearly_reports.csv`). As shown in **Figure 1** (`reports/figures/rq1a_yearly_reports.png`) and **Figure 2** (`reports/figures/rq1a_monthly_series.png`), annual and monthly reporting volume rose substantially across three distinct regimes:

* **Pre-2000 Baseline (`1993–1999`):** Annual volume averaged **`3,463` reports/year** (ranging from `2,971` in `1994` to `4,412` in `1999`), while accident-classified reports averaged `407`/year, representing **`11.76%`** of all reports during this period.
* **2000–2001 Reporting Transition and Expansion (`2002–2019`):** Following administrative reporting expansions in `2000` (`4,927` reports) and `2001` (`6,125` reports), annual volume grew steadily from `7,180` reports in `2002` to `19,261` reports in `2019`. Because routine operational reporting expanded while accident classification criteria remained narrow, the annual accident share declined from `4.72%` (`2002`) to `1.24%` (`2019`).
* **2020 Contraction and Recent Volume (`2020–2025`):** Reported volume dropped to `12,683` reports in `2020` before rebounding to a series high of **`23,383` reports in `2025`** (`207` accidents, or **`0.89%`**). Partial `2026` data in the snapshot accounts for `12,969` reports (`55` accidents, `0.42%`).

| Period | Complete Years | Total Reports | Mean Reports / Year | Accident Reports | Accident Share (%) |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **1993–1999 (Pre-Transition)** | 7 | 24,238 | 3,463 | 2,850 | 11.76% |
| **2000–2001 (Transition)** | 2 | 11,052 | 5,526 | 856 | 7.75% |
| **2002–2019 (Expansion)** | 18 | 244,762 | 13,598 | 5,111 | 2.09% |
| **2020–2025 (Recent)** | 6 | 114,139 | 19,023 | 1,150 | 1.01% |
| **All Complete Years (`1993–2025`)** | **33** | **394,191** | **11,945** | **9,967** | **2.53%** |

*Table 1: Summary of CADORS reporting volume and accident-classified share across reporting regimes (`1993–2025`), derived from `reports/tables/rq1a_yearly_reports.csv`.*

---

## 2.3 Calendar-Month Profile, Regional Distribution, and Category Co-Occurrence (`RQ1a`)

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

## 2.4 Seasonal Count Model for Bird Reports (`RQ1b`)

### Primary Negative Binomial Estimates
Across `2001–2025`, the aerodrome-month panel (`analytics.rq3_panel`) contains `59,319` `Bird` observations. In the primary Negative Binomial GLM controlling for aerodrome and year fixed effects (`reports/tables/rq1b_month_effects.csv`; **Figure 7**, `reports/figures/rq1b_month_effects.png`), the 11 calendar-month indicators are jointly highly significant ($\chi^2(11) = \mathbf{948.51}$, $p = 2.30 \times 10^{-196}$).

Expected `Bird` report counts relative to **January** (`1.00`) remain near baseline in **February** (`0.88`, 95% CI `[0.61, 1.28]`, $p = 0.513$), rise modestly in **March** (`1.44`, 95% CI `[1.01, 2.05]`, $p = 0.047$), and escalate sharply from late spring through early autumn:
* **Spring Rise (`April–June`):** Ratios increase to **`3.29`** in April (`[2.35, 4.61]`), **`5.69`** in May (`[4.10, 7.90]`), and **`5.26`** in June (`[3.79, 7.31]`).
* **Late-Summer Peak (`July–September`):** Expected reported counts reach **`10.23`** times January in July (`[7.42, 14.09]`), peak in **August at `19.60` times January** (95% CI **`[14.31, 26.85]`**, $p = 1.16 \times 10^{-76}$), and remain elevated at **`14.53`** times January in September (`[10.59, 19.94]`).
* **Autumn Decline (`October–December`):** Ratios taper to **`8.71`** in October (`[6.31, 12.01]`), **`3.32`** in November (`[2.38, 4.65]`), and **`1.55`** in December (`[1.09, 2.21]`).

| Month | Primary Ratio vs. Jan | Primary 95% CI | Primary $p$-value | Sensitivity: Excl. 2020 Ratio | Sensitivity: National (No Aerodrome FE) Ratio |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **Jan (Ref)** | 1.0000 | — | — | 1.0000 | 1.0000 |
| **Feb** | 0.8827 | [0.6072, 1.2831] | 0.513 | 0.8849 | 0.8794 |
| **Mar** | 1.4361 | [1.0050, 2.0520] | 0.047 | 1.5127 | 1.3614 |
| **Apr** | 3.2915 | [2.3502, 4.6099] | $4.15 \times 10^{-12}$ | 3.6088 | 1.9813 |
| **May** | 5.6910 | [4.1006, 7.8981] | $2.51 \times 10^{-25}$ | 6.1525 | 2.7729 |
| **Jun** | 5.2619 | [3.7877, 7.3097] | $4.15 \times 10^{-23}$ | 5.4748 | 3.2837 |
| **Jul** | 10.2288 | [7.4248, 14.0918] | $6.45 \times 10^{-46}$ | 10.8970 | 6.5333 |
| **Aug** | **19.6013** | **[14.3088, 26.8514]** | **$1.16 \times 10^{-76}$** | **21.1391** | **9.6721** |
| **Sep** | 14.5296 | [10.5855, 19.9432] | $1.31 \times 10^{-61}$ | 15.0978 | 6.6595 |
| **Oct** | 8.7060 | [6.3133, 12.0055] | $8.97 \times 10^{-40}$ | 9.2244 | 3.9727 |
| **Nov** | 3.3239 | [2.3772, 4.6476] | $2.17 \times 10^{-12}$ | 3.5586 | 2.4438 |
| **Dec** | 1.5508 | [1.0896, 2.2073] | 0.015 | 1.6457 | 1.4541 |

*Table 2: Estimated monthly ratios of expected `Bird` reports relative to January (`2001–2025`), comparing the primary Negative Binomial fixed-effects model against sensitivity specifications (`reports/tables/rq1b_month_effects.csv`).*

### Diagnostics and Sensitivity Checks
Residual diagnostics (**Figure 8**, `reports/figures/rq1b_residual_diagnostics.png`) confirm that switching from Poisson to Negative Binomial accommodates right-skewed count dispersion across aerodrome-month cells, though extreme high-count cells at major hubs remain visible in the upper tail. Both sensitivity checks corroborate the seasonal shape (**Table 2**; **Figure 7**):
1. **Excluding `2020`:** Dropping the pandemic year yields nearly identical month ratios and a slightly sharper August peak (`21.14`, 95% CI `[15.29, 29.22]`), confirming that `2020` anomalies do not drive the seasonal curve.
2. **National Monthly Series (No Aerodrome Fixed Effects):** Aggregating across aerodromes preserves the exact July–September peak structure (August ratio = `9.67`), while illustrating how pooling across heterogeneous aerodromes widens confidence intervals (`[0.55, 170.33]`) and attenuates relative peak ratios compared with within-aerodrome estimation.

---

## 2.5 Limitations and Scope of Interpretation

1. **Reporting Volume vs. Flight Risk:** CADORS captures reported occurrences without an exposure denominator (such as aircraft movements, flight hours, or seasonal wildlife density). Higher counts in summer months, specific regions, or major aerodromes reflect **reporting volume** and cannot be interpreted as per-flight probability or safety risk.
2. **Administrative Reporting Shifts:** The sharp increase in annual reports after `2000–2001` and the accompanying drop in accident share (`11.76%` pre-2000 vs. `1.01%` in `2020–2025`) reflect broadened reporting practices for routine occurrences rather than a proportional shift in underlying aviation hazards.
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
