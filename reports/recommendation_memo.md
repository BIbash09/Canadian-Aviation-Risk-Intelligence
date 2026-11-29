# Recommendation memo: what we learned from CADORS reports

**For:** a safety analyst who reads new aviation reports in Canada
**From:** Group 5 · **Date:** November 28, 2026

## 1. What we did

We looked at 394,191 CADORS reports from 1993 to 2025. Our data is a snapshot we downloaded on 2026-10-15. For our models we only used 2001 to 2025, because the way reports were written down changed around 2000–2001. We only had the reports, not the number of flights, so we can't say how risky anything is.

## 2. What we found

- **RQ1 (patterns):** People file more reports in the summer. July and August had the most reports (10.82% and 10.79%), and February had the fewest (6.59%). For Bird reports, our RQ1b model shows this is not just because some airports are busier: even after accounting for airport and year, there were about 14 times more Bird reports in August than in January (95% CI 12.3 to 16.1).
- **RQ2 (finding accidents):** On the test years 2022–2025, our model did much better than the simple baseline (PR-AUC 0.276 vs 0.016). With the cut-off we picked on the validation years, it flagged 592 of 46,369 reports, and 202 of them were real accidents. But it only caught about 1 in 4 accidents (recall 0.27).
- **RQ3 (unusual months):** We watched 2,046 airport and category pairs. In 2022–2025, the model flagged 1,268 months, which is about 26 a month (never more than 45). The simple seasonal method would flag about 159 a month. 137 pairs were flagged 3 or more times, which may point to lasting changes rather than one-time spikes.

## 3. What we recommend

**1. Use the RQ2 model to decide which new reports to read first.**
- Why: about 1 in 3 reports it flags are accidents. Without the model, it's only 1.6%.
- Limit: it still misses about 3 out of 4 accidents, so someone still has to read every report. The model only changes the order.

**2. Check the model every year and retrain it if needed.**
- Why: accident reports became less common over time, from 3.34% in the training years (2001–2018) to 1.60% in the test years (2022–2025). The model also slightly underestimates its highest-scored reports (it says about 8% when about 11% were accidents).
- Limit: we only tested it on one set of later years, so we don't know how fast it gets worse.

**3. Don't compare months, regions or years just by counting reports.**
- Why: summer is the busy flying season, which probably explains the extra reports (July 10.82% vs February 6.59%). Also, reports before 2001 were written down differently.
- Limit: we didn't have flight numbers, so we can't tell "more flying" apart from "more risk". Flight numbers should be added first.

**4. Use the RQ3 flags as a short list to check each month.**
- Why: about 26 flags a month is small enough for one person to check, compared with about 159 from the simple method. Pairs flagged 3 or more times are a good place to start.
- Limit: we don't have a list of confirmed problems, so a flag only means "take a look", not "something is wrong". And these are report counts, not risk.

## 4. How someone could use our tools

- **RQ2 model:** it can put the reports most likely to be accidents at the top of the list. The analyst still decides what each report is.
- **RQ3 flags:** each month, they give a list of about 26 airport and category months with more reports than expected, so someone can look into them.

## 5. What our results can't tell you

- More reports doesn't mean more danger. It can also mean more flights or better reporting.
- RQ2 shows how reports were recorded, not what causes accidents. For example, gliders and the landing phase were more often recorded as accidents, but that doesn't mean they are more dangerous per flight.
- Our data is from a snapshot downloaded on 2026-10-15. Reports can be updated later, so some details may have changed.
- We don't name or rank any airport, aircraft or operator.