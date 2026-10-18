# Initial data-quality worksheet

**Status: no CADORS data has been profiled for this setup.** Complete this worksheet with observed results and source checksums.

## Table inventory

| Actual filename | Snapshot SHA-256 | One row represents | Full row count | Candidate key | Key nulls / repeats | Date coverage |
| --- | --- | --- | --- | --- | --- | --- |

## Required checks

- [ ] Verify delimiter, encoding, headers and parse failures.
- [ ] Count complete-file rows and missing values per field.
- [ ] Preserve and inspect identifiers before conversions.
- [ ] Distinguish exact repeats from legitimate repeated child records.
- [ ] Inspect status values, unknowns and class prevalence.
- [ ] Assess coverage and missingness by month/year and relevant geography.
- [ ] Verify foreign-key matches and unmatched child records.
- [ ] Establish one-to-one, one-to-many and many-to-many relationships.
- [ ] Reconcile distinct occurrence counts after every proposed join.
- [ ] Distinguish observed zero counts from missing coverage.
- [ ] Assess airport matching and movement-data compatibility.
- [ ] Record reporting revisions and coding changes where observable.

## Findings register

| Finding ID | Evidence / reproduction | Affected question | Consequence | Proposed treatment | Reviewer / status |
| --- | --- | --- | --- | --- | --- |

Do not fill rows with hypothetical statistics. Keep raw files unchanged; quantify the effect of every exclusion or transformation.
