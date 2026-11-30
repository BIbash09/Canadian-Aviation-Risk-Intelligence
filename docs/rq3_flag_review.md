# RQ3: review of 20 test-year flags

A reproducible sample of 20 of the 1,268 months flagged in the test years 2022–2025 (`reports/tables/rq3_flag_review.csv`, Cell 10 of `notebooks/05_rq3_monitoring.ipynb`, seed 699). Each note judges how plausible the flag is from its counts and the series' history; the report texts were not read. A flag means "warrants review", not a confirmed problem, and no false-positive rate is claimed.

**Summary.** 7 flags belong to pairs flagged 8 or more times, which points to a lasting rise in reporting rather than a one-month spike; 1 is a large single-month spike; 6 are isolated small clusters; 6 are small counts in sparse series that are likely chance.

| # | Aerodrome | Category | Month | Reports | Expected | Upper limit | Flags 2022–2025 | Plausibility note |
|---:|---|---|---|---:|---:|---:|---:|---|
| 1 | CYBC | Bird | 2023-11 | 2 | 0.11 | 1 | 1 | Small count in a sparse series (28 reports in 2001–2018), within its past range (maximum 3). Likely chance; low priority. |
| 2 | CYFS | ATM/CNS | 2024-08 | 17 | 0.44 | 3 | 23 | Far above anything before (2001–2018 maximum 3), and the pair is flagged in 23 of 48 test months: a lasting rise, not a one-month spike. High priority. |
| 3 | CYGP | Other | 2022-11 | 4 | 0.29 | 2 | 2 | Within the past range (maximum 13). "Other" is a catch-all label, so the reports would need reading. Low priority. |
| 4 | CYHC | ATM/CNS | 2025-05 | 5 | 0.49 | 3 | 5 | Above the 2001–2018 maximum (3), with none in May 2024. A plausible small cluster; worth a look. |
| 5 | CYHC | Other | 2025-04 | 6 | 0.84 | 4 | 8 | Close to the recent level (4 in April 2024, benchmark 3.3): the series has risen and the long-history model is slow to follow. Likely a level change. |
| 6 | CYLU | ATM/CNS | 2023-02 | 28 | 3.21 | 16 | 13 | Very large month, above the 2001–2018 maximum (18); the pair is flagged 13 times since 2022. High priority. |
| 7 | CYLU | ATM/CNS | 2024-02 | 25 | 4.17 | 20 | 13 | Repeats the February 2023 spike (28, then 25), so February may now be a regular high month for this pair. The repeat makes a real pattern more plausible than chance. |
| 8 | CYLW | Abrupt manoeuvre | 2023-08 | 3 | 0.37 | 2 | 4 | Small, but above the 2001–2018 maximum (2) and after 2 in August 2022. Low to medium priority. |
| 9 | CYLW | Other | 2022-01 | 9 | 1.86 | 8 | 15 | Just above the limit and within the past range; 15 flags since 2022 show a generally higher level. Review the level change rather than this month. |
| 10 | CYND | ATM/CNS | 2023-02 | 9 | 0.77 | 5 | 2 | Equals the 2001–2018 maximum (9) after a quiet year; only 2 flags since 2022, so an isolated cluster. Medium priority. |
| 11 | CYND | System/component failure or malfunction [non-powerplant] | 2025-10 | 4 | 0.51 | 3 | 4 | One report above the limit, equal to the past maximum. Plausible chance variation; low priority. |
| 12 | CYQY | System/component failure or malfunction [powerplant] | 2024-11 | 2 | 0.03 | 1 | 1 | Sparse-series effect: 2 reports against an expectation near zero (20 reports in 18 years). Likely chance; low priority. |
| 13 | CYUY | Abrupt manoeuvre | 2022-12 | 4 | 0.38 | 2 | 1 | Above the 2001–2018 maximum (3) but the only flag for this pair since 2022: an isolated cluster. Low to medium priority. |
| 14 | CYVR | Loss of control - inflight | 2023-11 | 1 | 0.00 | 0 | 2 | One report where almost none was expected (14 reports in 18 years): the clearest sparse-series effect. Not a change on its own; low priority. |
| 15 | CYVR | Other | 2025-12 | 43 | 5.80 | 21 | 5 | Largest excess in the sample: twice the limit and above the 2001–2018 maximum (36). Strong candidate for review; the "Other" reports need reading to find the cause. |
| 16 | CYXU | Airprox/TCAS alert/loss of separation/(near) midair collisions | 2024-07 | 4 | 0.53 | 3 | 3 | Within the past range (maximum 12). Plausible variation; low priority. |
| 17 | CYXX | System/component failure or malfunction [powerplant] | 2023-09 | 3 | 0.33 | 2 | 4 | Within the past range (maximum 4). Low priority alone, but see row 18 for the same pair. |
| 18 | CYXX | System/component failure or malfunction [powerplant] | 2024-04 | 4 | 0.30 | 2 | 4 | Second flag for this pair within a year, at the past maximum. Repeated small excesses make a real change more plausible; medium priority. |
| 19 | CYYH | ATM/CNS | 2024-02 | 18 | 2.95 | 15 | 21 | Above the 2001–2018 maximum (10), and flagged in 21 of 48 test months: a steady rise. High priority, best reviewed as one trend. |
| 20 | CYZG | ATM/CNS | 2022-05 | 27 | 3.90 | 20 | 8 | Above the past maximum (21), but the benchmark (14.3) shows the series had already risen in 2019–2021 and the long-history model expects too little. Plausible level change; medium priority. |