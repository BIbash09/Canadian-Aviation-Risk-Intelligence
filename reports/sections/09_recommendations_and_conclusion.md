# 9. Recommendations and conclusion

## 9.1 Recommendations

Our full recommendations are in `reports/recommendation_memo.md`. In short:

1. **Use the RQ2 model to sort new reports.** It ranks accident reports much better than the baseline (PR-AUC 0.276 vs 0.016). It should only decide the reading order, because it still misses about 3 in 4 accidents (recall 0.27).
2. **Check the model often and train it again when needed.** The share of accident reports went down from 3.34% in the training years to 1.60% in the test years, and the model gives its highest-risk reports a bit too low a chance.
3. **Do not compare report counts without flight numbers.** There are more reports in the summer (July 10.82% vs February 6.59%), so more reports can just mean more flying.
4. **[RQ3 recommendation from #41]**

In the memo, each recommendation says which result it comes from and what its limit is. None of them is about a named airport, aircraft or operator.

## 9.2 Conclusion

In this project we used Transport Canada's CADORS reports to answer three questions about aviation occurrence reports in Canada.

For **RQ1**, we found clear patterns over time and place. The number of reports went up a lot after the change in reporting around 2000–2001, and there are more reports in the summer months. [RQ1b: one sentence from #62]

For **RQ2**, we found that some characteristics go with a report being recorded as an accident. These include the "Ground handling" label, gliders, ultralights and helicopters, the landing and roll-out phases, and private operators. Our logistic regression model ranked accident reports much better than the baseline on later years that it did not see during training. But it is not accurate enough to work alone. It is most useful for deciding which reports to read first.

For **RQ3**, [one or two sentences from #41].

The biggest limit of our project is that we only had reports and no flight numbers. So we can describe how reports changed, but we cannot say if flying got safer or riskier, or compare the risk of airports, aircraft or operators.

## 9.3 Future work

- Add flight numbers (for example, aircraft movement data) so report counts can be turned into rates.
- Test the RQ2 model on new years when they come in, and only try other models if this simple one stops working well.
- Include the reports with more than one aircraft, which we left out of RQ2, by deciding how to combine the aircraft in one report.