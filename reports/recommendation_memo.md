# Recommendation memo: what our CADORS analysis suggests

**For:** a safety analyst who reads new aviation occurrence reports in Canada
**From:** Group 5 · **Date:** November 28, 2026

## 1. What we did

We used 407,168 reports from Transport Canada's CADORS database, from 1993 to 2025. For our models we only used 2001 to 2025, because the way reports were recorded changed around 2000. We only had reports. We did not have the number of flights, so we cannot say how risky anything is.

## 2. What we found

- **RQ1 (patterns in the reports):** There are more reports in the summer. July had the most reports (10.82%) and February had the fewest (6.59%). [RQ1b result from #62]
- **RQ2 (which reports are accidents):** Our model was much better than the simple baseline on the test years 2022–2025. Its PR-AUC was 0.276, and the baseline's was 0.016. It flagged 592 of 46,369 reports, and 202 of them were really accidents. But it only found about 1 in 4 of all the accidents (recall 0.27).
- **RQ3 (unusual months):** [RQ3 result from #41]

## 3. What we recommend

**1. Use the RQ2 model to choose which new reports to read first.**
- Why: about 1 in 3 of the reports it flags are accidents. Without the model, it is only 1.6%.
- Limit: it still misses about 3 in 4 accidents, so every report still has to be read. The model only changes the order.

**2. Check the model every year and train it again when needed.**
- Why: the share of accident reports went down over time, from 3.34% in the training years to 1.60% in the test years. The model also gives its highest-risk reports a bit too low a chance (it says about 8% when about 11% were accidents).
- Limit: we only tested it on one group of later years, so we do not know how fast it gets worse.

**3. Do not compare months, regions or years using report counts only.**
- Why: report counts go up with the flying season (July 10.82% vs February 6.59%), and reports before 2001 were recorded differently.
- Limit: we had no flight numbers, so we cannot tell more flying apart from more risk. Flight numbers should be added before comparing rates.

**4. [RQ3 recommendation]**
- Why: [RQ3 result]
- Limit: [RQ3 limit]

## 4. How someone could use our tools

- **RQ2 model:** it can sort new reports so the ones most likely to be accidents are at the top. It helps the analyst decide what to read first. The analyst still makes the decision.
- **RQ3 flags:** they can give a short list each month of airports and categories that had more reports than usual, so someone can look into them. [number of flags per month from #41]

## 5. What our results cannot tell you

- More reports does not mean more danger. It can also mean more flights or better reporting.
- RQ2 shows how reports were recorded, not what causes accidents. For example, gliders and the landing phase had higher odds of being recorded as accidents, but that does not mean they are more dangerous per flight.
- We used one copy of the data from 2026. Reports can be updated after they are filed, so some details may have changed.
- We do not name or rank any airport, aircraft or operator.