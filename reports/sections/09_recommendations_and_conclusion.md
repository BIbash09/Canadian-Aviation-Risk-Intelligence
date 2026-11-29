# 9. Recommendations and conclusion

## 9.1 Recommendations

Our full recommendations are in `reports/recommendation_memo.md`. In short:

1. **Use the RQ2 model to sort new reports.** It ranks accident reports much better than the baseline (PR-AUC 0.276 vs 0.016). But it should only decide the reading order, because at our cut-off it flagged 592 reports and still missed about 3 in 4 accidents (recall 0.27).
2. **Check the model often and retrain it if needed.** Accident reports became less common, from 3.34% in the training years (2001–2018) to 1.60% in the test years (2022–2025), and the model slightly underestimates its highest-scored reports.
3. **Don't compare report counts without flight numbers.** July and August have the most reports (10.82% and 10.79%) and February the fewest (6.59%), so more reports can just mean more flying.
4. **Use the RQ3 flags as a short list to check each month.** The model flags about 26 airport and category months a month, compared with about 159 for the simple seasonal method. A flag means "take a look", not "something is wrong".

In the memo, each recommendation says which result it comes from and what its limit is. None of them names an airport, aircraft or operator.

## 9.2 Conclusion

In this project we used Transport Canada's CADORS reports to answer three questions about aviation reports in Canada.

For **RQ1**, we found clear patterns over time. Reports went from 3,083 in 1993 to 23,383 in 2025, and the way reports were written down changed around 2000–2001. There are also more reports in the summer months. Our RQ1b model showed that Bird reports peak in late summer even after accounting for airport and year, with about 14 times more reports in August than in January (95% CI 12.3 to 16.1).

For **RQ2**, we found that some things go together with a report being recorded as an accident, like the "Ground handling" label, gliders, ultralights and helicopters, the landing and roll-out phases, and private operators. Our logistic regression model ranked accident reports much better than the baseline on later years it had never seen. But it isn't accurate enough to work alone. It's most useful for deciding which reports to read first.

For **RQ3**, our monitoring model flagged about 26 airport and category months a month in 2022–2025, far fewer than the simple seasonal method (about 159). Since we don't have a list of confirmed problems, we can't tell how many flags are real, so the flags are just prompts for a person to check.

The biggest limit of our project is that we only had reports, not flight numbers. So we can describe how reporting changed, but we can't say if flying got safer or riskier, or compare how risky airports, aircraft or operators are.

## 9.3 Future work

- Add flight numbers (for example, aircraft movement data), so report counts can be turned into rates.
- Test the RQ2 model on new years as they come in, and only try other models if this simple one stops working well.
- Include the reports with more than one aircraft, which we left out of RQ2.
- Read the report texts behind a larger sample of RQ3 flags, to see how many of them point to real changes.