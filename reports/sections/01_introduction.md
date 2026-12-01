# 1. Introduction

## 1.1 Context

Canada's civil aviation system, from airlines to flight schools and private pilots, is regulated by Transport Canada, with air traffic services provided by NAV CANADA. Safety management aims to find hazards in operational data before they lead to accidents (International Civil Aviation Organization, 2018). Because accidents are rare, most warning signs appear in everyday occurrences such as bird strikes, runway incursions and declared emergencies.

These occurrences are recorded in the Civil Aviation Daily Occurrence Reporting System (CADORS), which receives thousands of reports a year, most of them from NAV CANADA (Reid, 2021). Transport Canada publishes CADORS as open data in five linked tables (Transport Canada, 2026). The reports are preliminary and may be updated, and the Transportation Safety Board (TSB) remains the official source for accident investigations (Transport Canada, 2025).

## 1.2 Problem

CADORS data are public but hard to learn from in their open form: the release is split into five linked tables, one report can carry several category labels, and the records go back decades. What is missing is a system-level view of which occurrence types are reported most, when they cluster, what separates reports recorded as accidents from incidents, and when an airport's reports rise well above its own normal level. The underlying decision is prioritization: inspectors, airport safety managers and NAV CANADA cannot watch every airport and hazard equally, so they need evidence about where and when to look first.

## 1.3 Objective and research questions

Our objective is to turn CADORS reports into evidence that helps a safety analyst decide where and when to focus attention, while being clear that the data describe reports, not risk. We answer three research questions:

| Research question | Method | Section |
|---|---|---|
| RQ1a. How do reports vary by year, month, region and category, and which categories occur together? | Counts, proportions and category co-occurrence (lift) | 3 |
| RQ1b. Do Bird reports follow a seasonal pattern after accounting for airport and year? | Negative binomial count model with airport and year effects | 3 |
| RQ2. Which characteristics are associated with a report being recorded as an accident, and how well can a model trained on earlier years identify accident reports in later years? | Logistic regression compared with a dummy baseline, chronological split | 4 |
| RQ3. Which airport–category months are well above their own expected level? | Count model with 99% prediction limits compared with a seasonal benchmark, rolling evaluation | 5 |

The proposal's hypotheses are tested within these questions: monthly Bird report counts differ by calendar month (RQ1b), and the odds that a report is recorded as an accident differ by aircraft category and phase of flight (RQ2).

## 1.4 Scope

We use one snapshot of the five CADORS tables, downloaded on 2026-10-15 and registered with checksums (407,168 reports). Descriptive results cover the complete years 1993–2025; the models use 2001–2025, because reporting practice changed around 2000–2001, and only occurrences in Canada. Following instructor feedback, every result is presented as reporting volume rather than risk, and no airport, aircraft or operator is ranked or labelled as unsafe. Flight-movement data were not added (decision log, 2026-11-15), so counts cannot be turned into rates.

## 1.5 Structure of the report

Section 2 describes data collection and preparation. Sections 3 to 5 answer RQ1 to RQ3. Section 6 covers evaluation and limitations, section 7 the dashboard, and section 8 how the project was run. Section 9 gives recommendations and conclusions.

## References

International Civil Aviation Organization. (2018). *Safety management manual* (4th ed., Doc 9859). https://store.icao.int/en/safety-management-manual-doc-9859

Reid, S. (2021, July 15). The Civil Aviation Daily Occurrence Reporting System (CADORS). *Aviation Safety Letter*, Issue 2/2021. https://tc.canada.ca/en/aviation/publications/aviation-safety-letter/issue-2-2021/civil-aviation-daily-occurrence-reporting-system-cadors

Transport Canada. (2025). *Civil Aviation Daily Occurrence Reporting System (CADORS) manual* (5th ed., TP 4044). https://tc.canada.ca/en/aviation/aviation-publications/civil-aviation-daily-occurrence-reporting-system-cadors-manual-tp-4044

Transport Canada. (2026). *Civil Aviation Daily Occurrence Report System* [Data set]. Government of Canada Open Government Portal. https://open.canada.ca/data/en/dataset/a348c1d1-2392-4595-b5e2-c6a244a7e87f