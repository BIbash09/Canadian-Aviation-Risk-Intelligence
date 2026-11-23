# RQ1a Exploratory Data Analysis Findings (1993–2025)

> **Interpretation Rule:** All counts and shares in this analysis reflect **CADORS reporting volume and aviation traffic**, never underlying safety risk or incident rates.

## Q1: Reports per Year & Accident Share (2000–2001 Change)
Across 1993–2025, CADORS recorded **545,434** total reports, including **0** accident reports (docs/eda/01_yearly_reports_accidents.csv). Following the 2000–2001 reporting scope change, annual volume rose from **6,092** reports in 1999 (accident share **0.0%**) to **10,444** reports in 2001 (accident share **0.0%**), peaking at **30,104** reports in **2025**. These shifts reflect expanded reporting thresholds and air traffic volume rather than changes in aviation risk.

## Q2: Reports by Calendar Month
Reporting volume exhibits clear seasonality, peaking in **Jul** with **42,668** reports (**10.82%** of all 1993–2025 reports) and reaching its lowest level in **Feb** with **25,963** reports (**6.59%**) (docs/eda/02_monthly_reports.csv). This summer surge aligns with higher seasonal flight operations and general aviation traffic rather than elevated risk per flight.

## Q3: Transport Canada Region, Canada vs. Outside & Aerodrome Concentration
By Transport Canada region, **Prairie and Northern Region** accounts for the highest share with **125,448** reports (**31.82%**), followed by **Quebec Region** with **83,282** reports (**21.13%**) (docs/eda/03_geography_regions.csv). Overall, **384,441** reports occurred inside Canada versus **9,750** outside/unknown, while **89,812** reports (**22.78%**) lacked an aerodrome ID (docs/eda/03_geography_summary.csv). The top 10 aerodromes account for **86,301** reports (**21.89%**) and the top 30 account for **142,453** reports (**36.14%**), reflecting hub traffic concentration.

## Q4: Top 10 Category Labels & Yearly Share
Among the top 10 occurrence categories across 1993–2025, **Other** is the most frequently logged label with **135,358** category records, followed by **ATM/CNS** with **102,177** records (docs/eda/04_top10_categories_yearly_share.csv). Yearly category shares shift noticeably around reporting-standard updates and air traffic fluctuations, illustrating changes in reporting behavior and operational volume rather than hazard rates.

## Q5: Co-occurring Category Pairs (Lift > 1, >= 100 Reports)
Across all multi-category reports with at least 100 co-occurrences and lift > 1.0, the strongest association by lift is **Controlled flight into or toward terrain + Loss of control - inflight** with a lift of **51.713** across **439** reports (docs/eda/05_category_pairs_lift.csv). By raw co-occurrence volume, **Other + System/component failure or malfunction [non-powerplant]** appears most frequently with **22,876** joint reports (lift **1.211**), reflecting how related operational events are tagged together in CADORS reporting.
