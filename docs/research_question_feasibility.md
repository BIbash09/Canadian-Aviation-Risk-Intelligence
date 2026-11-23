# Research-question feasibility assessment (issue #3 evidence)

**Author:** Bishal Dahal (statistics) | **Date:** 2026-10-23 | **Status:** draft for team review
**Numbers updated:** 2026-10-29, from a rerun of `notebooks/01_data_profiling.ipynb` on the registered snapshot (`data/source_manifest.csv`, downloaded 2026-10-15). Every number below is in `docs/profiling/`.
**Basis:** `notebooks/01_data_profiling.ipynb` plus the documented properties of CADORS (TP 4044, 5th ed.; Aviation Safety Letter 2/2021).
Verdicts: **Yes** = data can answer as scoped; **Change** = answerable only with the stated modification; **Drop** = not answerable with CADORS.

| RQ | Question (short) | Verdict | One-line reason |
|----|------------------|---------|-----------------|
| RQ1a | Reports by time, place, category | **Yes** | Dated, aerodrome-coded, multi-category records; continuous yearly series from 1992, complete years 1993–2025 |
| RQ1b | Seasonality net of airport differences | **Change** | Seasonality yes; no exposure term, because movement data is not used (decision of 2026-11-15) |
| RQ2a | Characteristics associated with accident status | **Change** | Target exists (2.46% accidents); retrospective association only |
| RQ2b | Classify later reported occurrences | **Change** | Chronological holdout fine; category/event features need leakage review (issue #4) |
| RQ3a | Airport-category-months above expectation | **Yes** | Monthly panel feasible on occurrence information plus categories; zeros vs missing must be defined |
| RQ3b | Stability and manageability of flags | **Yes** | Purely retrospective evaluation on the frozen snapshot; not prospective proof |

## RQ1a: Variation by time, place, category = Yes

- Evidence: occurrence dates run from 1964-06-09 to 2026-10-05, but the yearly series is continuous only from 1992 (4 reports carry older dates); complete years are 1993–2025, and 2026 is partial (10 months). Region (`tc_region_enm`) is filled for every report; 99.99% of reports carry at least one category label (mean 1.38 labels per report, 37 distinct labels).
- Conditions: (1) counts only ever from occurrence information (child joins multiply rows: a careless four-table join returns 1.80 rows per report); (2) partial final year excluded or flagged; (3) 22.74% of reports lack an aerodrome and 1.43% occurred outside Canada (country empty for 1.04%): define the study-population gate from `project_scope.md` before ranking places; (4) strong reporting growth over time (3,083 reports in 1993; 23,383 in 2025) means levels are not comparable across decades without care; (5) reporting practice changed around 2000–2001: `aornumber` is empty for 100% of 1993 reports and filled for 96.2% of 2025 reports, and `aerodromeid` drops from 54.9% empty in 2000 to 13.5% in 2001.

## RQ1b: Seasonality net of airport differences = Change

- Seasonality itself is answerable: every occurrence date parses (0 unparsed), which supports monthly counts, Poisson/negative-binomial benchmarks, and H1 (monthly bird-strike counts differ by month). Candidate series: category "Bird" (22,827 reports) and aircraft event "Bird strike" (21,172 reports); the team chooses one and logs the choice.
- Exposure: movement data is not used (decision of 2026-11-15, issue #5), because public movement tables cover only airports with NAV CANADA services and other selected airports, and 22.74% of reports have no aerodrome. Report raw counts plus airport fixed effects, never rates.

## RQ2a: Association with accident status = Change

- Target: `occurrencetypedescriptione`, with exactly two labels: Accident (10,026) and Incident (397,142), no blanks; 2.46% of all reports. All 1,248 reports with a fatality are labelled Accident. Logistic regression with odds ratios is feasible.
- The accident share falls from 10.12% of reports in 1993 to 0.89% in 2025, so any split or model must allow for time.
- Required changes: one row per occurrence with a documented multi-aircraft strategy (27.40% of all reports have no aircraft row, 65.15% exactly one, 7.44% two or more); expect sparse cells and separation in aircraft-category-by-phase groups (Firth or grouped categories may be needed); interpretation is associational, not causal, on preliminary reports.
- Joining aircraft events to aircraft requires converting `aircraftnumber`: it is written as decimal text in Aircraft Information (`521473.000000000000000000`) and as a whole number in Aircraft Event (`521473`). After conversion every aircraft event matches its aircraft and its report.

## RQ2b: Out-of-time classification = Change

- Chronological train/holdout split is natural given dated records.
- Required changes (issue #4, Milan): categories, events, damage and injury fields may be coded after the occurrence; feature availability at the assumed decision point must be verified, or the claim limited to retrospective discrimination. `flight_rule_enm` is empty for 48.26% of single-aircraft reports and `dayornight` for 15.66%. Judge with precision, recall, PR-AUC and calibration against a dummy baseline, never accuracy alone.

## RQ3a: Unusual airport-category-months = Yes

- Monthly counts per aerodrome and category can be built from occurrence information plus the category table (1,437 distinct aerodromes; the 30 busiest hold 46.7% of aerodrome-linked reports), compared against each airport-category's own seasonal history (`project_scope.md` already scopes this to internal benchmarks).
- Conditions: use only complete years; observed-zero vs not-yet-reported must be distinguished; small airports have near-zero counts, so prediction limits from a count model (or a seasonal benchmark) are more honest than z-scores.

## RQ3b: Flag stability = Yes

- All measurable retrospectively on the frozen snapshot: flags per month, persistence, threshold sensitivity, interval coverage.
- Limitation to state explicitly: retrospective flags on a revised archive do not by themselves prove prospective early-warning performance.

## Cross-cutting caveats (from TP 4044 / Aviation Safety Letter)

CADORS records are preliminary, unsubstantiated, and subject to change; about 80% originate from NAV CANADA occurrence reports; the TSB is the official accident source. Counts are reporting volume, not underlying risk. Filing year (report number) can differ from occurrence year, so always group by occurrence date. One frozen snapshot with checksums is the basis for all claims.
