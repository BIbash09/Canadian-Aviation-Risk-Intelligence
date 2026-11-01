# Reference figures from an external dataset (sanity checks only, not project data)

**Recorded by:** Bishal Dahal (2026-10-24) · **Corrected and compared:** 2026-10-29

Use these figures only to sanity-check that the project's own profiling runs correctly. No project number is taken from this source. Differences are expected; investigate any large gap and never force a match.

## Source

Kolomiiets, D. (2026). *Transport Canada CADORS: civil aviation occurrences in Canada (1993–2026)* (Version 1.0.0) [Data set]. FlightFinder. https://doi.org/10.5281/zenodo.23023435

- It is a cleaned summary of the same Transport Canada CADORS data, released 2026-09-28 (FlightFinder table snapshot).
- It is **not Canada-only**: 97.5% of its reports occurred in Canada; the rest involve Canadian-registered aircraft abroad or airspace for which Canada is responsible.
- Licences: underlying data under the Open Government Licence – Canada; the cleaning and summaries under CC BY 4.0.
- Listing checked: [Hugging Face dataset page](https://huggingface.co/datasets/himaxym/transport-canada-cadors-occurrences).

## Reference figures compared with the registered snapshot

The project column comes from `notebooks/01_data_profiling.ipynb` on the registered snapshot (downloaded 2026-10-15, so about two weeks later than the reference, with more late-filed reports). Reference values are as recorded by Bishal from the external dataset and have not been re-verified.

| Measure | Reference (external) | Project snapshot | Comment |
|---|---|---|---|
| Reports | about 406,322 (1993 to 2026 year to date) | 407,168 (all dates) | Project includes 8 reports dated before 1993 and a later download |
| Accidents | 10,016 | 10,026 | `occurrencetypedescriptione` = Accident |
| Fatalities | 2,629 people | 1,248 reports with at least one fatality | Not comparable: people vs reports |
| Start of systematic coverage | 1993 (a handful of earlier rows are late-filed old events) | Yearly series continuous from 1992 (4 reports in 1992), 4 reports dated 1964–1986 | Consistent |
| Outside Canada | about 2.5% | 1.43% other countries, 1.04% country empty | 2.47% not "Canada" in total: consistent |
| Category labels per report | about 1.4 | 1.381 | Consistent |
| Distinct aerodromes | about 1,437 | 1,437 | Consistent |
| Reports in 1993 | about 3,300 | 3,083 | Investigate if it matters for the study window |
| Reports in 2019 | about 19,300 | 19,261 | Consistent |
| Reports in 2020 | about 12,700 (COVID dip) | 12,683 | Consistent |
| Reports in 2024 | about 23,000 | 23,214 | Consistent |
| Reports in 2025 | about 22,300 | 23,383 | Gap of about 1,100; the later download and reports outside Canada explain part of it |
| Reports in 2026 | about 12,100 (partial year) | 12,969 (10 months) | Partial year: exclude from trends |

Reference note, not re-verified: the filing year in the report number can differ from the occurrence year (about 0.2% of reports, mostly December events filed in January), so group by occurrence date, not by report number.

## Official files

The authoritative list, with fingerprints and download times, is `data/source_manifest.csv` (issue #2). Licence: Open Government Licence – Canada. Manual: TP 4044 (5th ed., 2025). Context: Aviation Safety Letter, Issue 2/2021 (about 16,750 reports a year on average in 2016–2020; about 80% from NAV CANADA; data are preliminary).
