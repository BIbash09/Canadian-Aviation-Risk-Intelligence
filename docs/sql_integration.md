# SQL integration: staging, core and analytics (issue #13)

The registered snapshot is loaded into PostgreSQL in three layers, and every layer is reconciled with the one before it and with the profiling notebook (`docs/profiling/`). The results below come from a full run on the registered snapshot on 2026-10-29; a reviewer must get identical numbers.

| Layer | What it holds | Built by |
|---|---|---|
| `staging` | The five CSV files exactly as published, every column as text (identifying fields included; never exported) | `scripts/load_staging.py` |
| `core` | Typed tables with primary and foreign keys; English columns only; identifying fields left out | `sql/02_core.sql` |
| `analytics` | One row per report (`analytics.occurrence`) and the aerodrome × category × month panel (`analytics.airport_category_month`) | `sql/03_analytics.sql` |
| `analytics` (RQ3) | The aerodrome × category × month panel with zero months: reports in Canada, 2001–2025 (`analytics.rq3_panel`) | `sql/05_rq3_panel.sql` |

## How to run (about one minute)

1. **Install PostgreSQL 16 once.**
   - **Mac:** install Postgres.app, open it, click **Initialize**, then run:
     ```bash
     sudo mkdir -p /etc/paths.d && echo /Applications/Postgres.app/Contents/Versions/latest/bin | sudo tee /etc/paths.d/postgresapp
     ```
     Open a new terminal afterwards.
   - **Windows:** use the EDB installer, then use "SQL Shell (psql)", or add PostgreSQL's `bin` folder to `PATH`.
2. **Install the driver and create the database:**
   ```bash
   pip install psycopg2-binary
   createdb cadors
   ```
3. **Get the registered snapshot.** Nobody in the team still has the registered copies of `CADORS_Aircraft_Information.csv` and `CADORS_Occurrence_Category.csv`, so the snapshot is shared as a copy of a database that was loaded from the registered files (decision log, 2026-11-26). Download `cadors_2026-10-15.zip` from the team's Drive folder, unzip it, and restore it into an empty `cadors` database:
```bash
   psql -d cadors -f cadors_2026-10-15.sql
```
   This gives the `staging`, `core` and `analytics` tables, so step 4 is not needed; running `sql/01` to `sql/05` afterwards rebuilds `core` and `analytics` from `staging` with the same results. Anyone who has all five registered CSV files can instead copy them unchanged into `data/raw/` and run step 4; the loader refuses any file whose SHA-256 differs from `data/source_manifest.csv`.
4. **From the repository root, run:**
   ```bash
   python scripts/load_staging.py
   psql -d cadors -f sql/01_staging_checks.sql
   psql -d cadors -v ON_ERROR_STOP=1 -f sql/02_core.sql
   psql -d cadors -v ON_ERROR_STOP=1 -f sql/03_analytics.sql
   psql -d cadors -f sql/04_reconciliation.sql
   psql -d cadors -v ON_ERROR_STOP=1 -f sql/05_rq3_panel.sql
   ```
5. **If PostgreSQL needs a user name or password** (common on Windows), first verify the login:
   ```powershell
   psql "host=localhost port=5432 dbname=postgres user=postgres" -W
   ```
   Enter the password when prompted. Use `postgres` without a trailing period as the username. If authentication fails, use the password configured for that PostgreSQL role or reset it through an administrator account in pgAdmin; the loader cannot recover or reset a database password.

   For the loader, set the DSN in PowerShell (replace `postgres` only if you use a different database role):
   ```powershell
   $env:CADORS_DSN = "dbname=cadors host=localhost port=5432 user=postgres"
   ```
   To avoid placing a password in shell history or the DSN, save it in PostgreSQL's password file at `%APPDATA%\postgresql\pgpass.conf`, using this format:
   ```text
   localhost:5432:*:postgres:YOUR_PASSWORD
   ```
   Then run `createdb -h localhost -p 5432 -U postgres cadors` and the loader from the same PowerShell session. Never commit the password file or a password.

All scripts can be rerun: each one drops and rebuilds its own tables.

## Expected results for the registered snapshot

**Staging checks (`sql/01_staging_checks.sql`)**

| Check | Result |
|---|---|
| Rows: occurrence_information / occurrence_category / occurrence_event / aircraft_information / aircraft_event | 407,168 / 562,134 / 196,743 / 331,621 / 432,533 (same as `docs/profiling/table_overview.csv`) |
| One row per report | 407,168 rows, 407,168 distinct `cadorsnumber`, 0 empty |
| Repeated keys in each child table | 0 in all four |
| Orphan rows on the five links | 0 on all five |
| Aircraft events matched to their aircraft, comparing `aircraftnumber` as text / as a number | 0 / 432,533 |
| Aircraft events whose report differs from their aircraft's report | 0 |
| Decimal-text values converted in core | fatalities 407,168; injuries 407,168; aircraftnumber 331,621; aircraftyearbuilt 196,595 (135,026 empty) |

**Core and analytics row counts:** core has 407,168 / 562,134 / 196,743 / 331,621 / 432,533 rows (nothing dropped); `analytics.occurrence` has 407,168 rows; `analytics.airport_category_month` has 193,702 rows.

**Reconciliation (`sql/04_reconciliation.sql`)**

| Check | Result |
|---|---|
| Reports in staging / core / analytics | 407,168 / 407,168 / 407,168 |
| Child rows, staging vs core vs summed in analytics | identical for categories, events, aircraft and aircraft events |
| Panel total vs category labels on aerodrome-linked reports | 434,928 = 434,928 |
| Accidents; complete years | 10,026; 1993 to 2025 |
| Reports (accidents) in 1993, 2001, 2019, 2020, 2025, 2026 | 3,083 (312); 6,125 (411); 19,261 (239); 12,683 (170); 23,383 (207); 12,969 (55) |
| Rows from a careless four-table join vs reports | 732,911 vs 407,168 (same as `docs/profiling/join_inflation.csv`) |

## Design rules

- **Counts:** every count of reports is a count of distinct `cadorsnumber`. `analytics.occurrence` already holds one row per report.
- **Identifying fields:** registration, foreign registration, flight number, operator and owner exist only in `staging`; `core` and `analytics` never contain them.
- **`aircraftnumber`** is an aircraft-record ID written as decimal text in Aircraft_Information and as a whole number in Aircraft_Event. Core stores it as `aircraft_id` (bigint); compared as text, no aircraft event would match (finding F-09).
- **Decimal text:** `fatalities`, `injuries` and `aircraftyearbuilt` are stored as decimal text (`0E-18`, `1.000000000000000000`) and are converted with `ROUND(...::numeric)`.
- **Empty values:** COPY loads some empty cells as NULL and some as quoted empty text (`''`; 53,483 in `dayornight`). Core converts both to NULL.
- **Outcome fields:** `fatalities`, `injuries`, `damage` and `tsb_class` are kept for description and must never be used as RQ2 predictors (issue #4).
- **Panel:** `analytics.airport_category_month` counts each report once per category label it carries, so totals over categories count some reports more than once. Use `analytics.occurrence` for report totals.

## Decisions made on 2026-11-14 (`agile/decision_log.md`)

1. **Months with no reports:** a month with no reports counts as 0 from the aerodrome–category pair's first report. `sql/05_rq3_panel.sql` builds `analytics.rq3_panel` this way and checks that its report total equals the category labels in scope.
2. **Study window:** describe the complete years 1993–2025; fit models on 2001–2025 because of the 2000–2001 reporting change (finding F-10).
3. **Study population:** models use reports that occurred in Canada (`in_canada`).
