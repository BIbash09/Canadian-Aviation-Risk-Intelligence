"""Load the five registered CADORS CSV files into PostgreSQL schema `staging`, exactly as published.

Run from the repository root (issue #13):

    python scripts/load_staging.py

Connection
----------
By default this connects to database `cadors` on localhost:5432 as your own user, which is how
Postgres.app on a Mac works (no password). Anything else goes in the CADORS_DSN environment
variable, for example:

    export CADORS_DSN="dbname=cadors host=localhost port=5432 user=postgres"

Never write a password into this file or commit it; PostgreSQL can read one from ~/.pgpass.

What this script does
---------------------
1. Refuses to load unless every file in data/raw/ has the SHA-256 recorded in
   data/source_manifest.csv, so the database always holds the registered snapshot.
2. Creates one table per CSV in schema `staging`, every column as TEXT, named exactly as the
   file's header (lower case). Nothing is converted, trimmed or dropped here: conversions happen
   in sql/02_core.sql, where every change can be counted.
3. Streams each file into PostgreSQL with COPY (seconds, not minutes) and prints the row counts.

Note: in COPY's CSV format an unquoted empty value is loaded as NULL, so in `staging` an empty
cell is NULL (the profiling notebook shows the same cells as "").
"""

import csv
import hashlib
import os
import sys
from pathlib import Path

import psycopg2

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "data" / "raw"
DSN = os.environ.get("CADORS_DSN", "dbname=cadors host=localhost port=5432")

# staging table name -> registered file name (data/source_manifest.csv)
TABLES = {
    "occurrence_information": "CADORS_Occurrence_Information.csv",
    "occurrence_category": "CADORS_Occurrence_Category.csv",
    "occurrence_event": "CADORS_Occurrence_Event_Information.csv",
    "aircraft_information": "CADORS_Aircraft_Information.csv",
    "aircraft_event": "CADORS_Aircraft_Event_Information.csv",
}


def sha256(path: Path, chunk: int = 1 << 20) -> str:
    """SHA-256 of a file, read in 1 MB blocks so large files never fill memory."""
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for block in iter(lambda: handle.read(chunk), b""):
            digest.update(block)
    return digest.hexdigest()


def check_snapshot() -> None:
    """Stop unless data/raw/ holds exactly the registered files."""
    manifest_path = ROOT / "data" / "source_manifest.csv"
    with manifest_path.open(encoding="utf-8", newline="") as handle:
        registered = {Path(row["filename"]).name: row["sha256"] for row in csv.DictReader(handle)}

    raw_files = {path.name for path in RAW.iterdir() if path.is_file() and path.name != ".gitkeep"}
    extra_files = sorted(raw_files - set(registered))
    if extra_files:
        sys.exit(
            "Unexpected files in data/raw/ not listed in data/source_manifest.csv:\n  "
            + "\n  ".join(extra_files)
            + "\nRemove them or re-register the snapshot before running the loader."
        )

    mismatches: list[str] = []
    for file_name in TABLES.values():
        path = RAW / file_name
        if not path.exists():
            sys.exit(f"Missing {path.relative_to(ROOT)}: copy the registered snapshot into data/raw/ first.")
        if file_name not in registered:
            sys.exit(f"{file_name} is not registered in data/source_manifest.csv.")
        actual_sha = sha256(path)
        if actual_sha != registered[file_name]:
            mismatches.append(
                f"{file_name}: expected {registered[file_name]} but found {actual_sha}"
            )

    if mismatches:
        sys.exit(
            "Snapshot check failed. The files in data/raw/ do not match data/source_manifest.csv:\n  "
            + "\n  ".join(mismatches)
            + "\nRe-copy the official snapshot unchanged, or update the manifest only after a verified new source snapshot."
        )

    print("Snapshot check: all five files match data/source_manifest.csv")


def header_of(path: Path) -> list[str]:
    """Column names from the first line; utf-8-sig removes the byte-order mark."""
    with path.open(encoding="utf-8-sig", newline="") as handle:
        return [name.strip().lower() for name in next(csv.reader(handle))]


def main() -> None:
    check_snapshot()
    with psycopg2.connect(DSN) as connection, connection.cursor() as cursor:
        cursor.execute("CREATE SCHEMA IF NOT EXISTS staging")
        for table, file_name in TABLES.items():
            path = RAW / file_name
            columns = ", ".join(f'"{name}" text' for name in header_of(path))
            cursor.execute(f'DROP TABLE IF EXISTS staging."{table}" CASCADE')
            cursor.execute(f'CREATE TABLE staging."{table}" ({columns})')
            with path.open(encoding="utf-8-sig", newline="") as handle:
                # HEADER true skips the first line; the column order comes from CREATE TABLE above.
                cursor.copy_expert(f'COPY staging."{table}" FROM STDIN WITH (FORMAT csv, HEADER true)', handle)
            cursor.execute(f'SELECT COUNT(*) FROM staging."{table}"')
            print(f"{table:<24} {cursor.fetchone()[0]:>9,} rows loaded")
    print("Done. Next: psql -d cadors -f sql/01_staging_checks.sql")


if __name__ == "__main__":
    main()
