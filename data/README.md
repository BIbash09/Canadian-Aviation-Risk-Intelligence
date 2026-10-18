# Data acquisition and provenance

## Sources

Download from the [official CADORS catalogue](https://open.canada.ca/data/en/dataset/a348c1d1-2392-4595-b5e2-c6a244a7e87f). The proposal identifies five resources: occurrence information, occurrence categories, occurrence events, aircraft information, and aircraft events. Verify the actual available resources and metadata; do not infer current filenames or column names from this list.

Place unchanged downloads in `data/raw/` and metadata in `data/metadata/`. These directories are ignored except for their `.gitkeep` files. Do not resave CSVs through Excel. Do not guess an unavailable download URL or replace an official source silently.

The optional movement source is [Statistics Canada Table 23-10-0303-01](https://www150.statcan.gc.ca/n1/en/catalogue/2310030301). Validate airport coverage, definitions, monthly coverage, geographic attribution, and units before calculating reported occurrences per 10,000 movements. Unmatched and missing denominators are not zeros.

## Register each actual download

`source_manifest.csv` is initially header-only. There are no downloaded datasets in the starter repository.

Run `python scripts/source_manifest.py --help`. Supply the actual relative file path, resource name, resource URL, licence, and original download timestamp with a timezone. The utility hashes the local bytes and records file size. It does not download data, infer download dates, or verify source authenticity.

Repeat a registration with identical provenance safely; the tool will report that the row already exists. A different snapshot or download timestamp creates a separate row. Before sharing raw files privately, agree on the same snapshot and verify checksums.

## Meaning of one row

Complete a grain and key assessment for every table before merging. An occurrence with several categories and several aircraft can multiply under a direct join. Maintain normalized child tables or aggregate them deliberately before constructing an occurrence-level dataset.

Store generated data under ignored `data/interim/`, `data/processed/` or `data/profiles/`. Commit code and concise reviewed summaries. Dates, identifiers, status codes, join keys, and study years remain to be verified.

## Licence and attribution

Record the licence shown on each actual source. The Open Government Licence does not imply that source data are verified, complete, or suitable for ranking airports by safety. Record changes in coding, missingness and coverage in the data-quality report.
