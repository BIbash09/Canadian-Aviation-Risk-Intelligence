-- sql/01_staging_checks.sql  (issue #13)
-- Checks on the raw staging tables, run after scripts/load_staging.py:
--     psql -d cadors -f sql/01_staging_checks.sql
-- Expected results for the registered snapshot are in docs/sql_integration.md.
-- In staging an empty cell is NULL (COPY's CSV rule), so "empty" below means NULL or ''.

\echo '1. Row counts (must equal docs/profiling/table_overview.csv)'
SELECT '1. occurrence_information' AS table_name, COUNT(*) AS row_count FROM staging.occurrence_information
UNION ALL SELECT '2. occurrence_category',  COUNT(*) FROM staging.occurrence_category
UNION ALL SELECT '3. occurrence_event',     COUNT(*) FROM staging.occurrence_event
UNION ALL SELECT '4. aircraft_information', COUNT(*) FROM staging.aircraft_information
UNION ALL SELECT '5. aircraft_event',       COUNT(*) FROM staging.aircraft_event
ORDER BY 1;

\echo '2. One row per report: row_count must equal reports, with no empty report numbers'
SELECT COUNT(*)                                                          AS row_count,
       COUNT(DISTINCT cadorsnumber)                                      AS reports,
       COUNT(*) FILTER (WHERE cadorsnumber IS NULL OR cadorsnumber = '') AS empty_report_numbers
FROM staging.occurrence_information;

\echo '3. Repeated keys in each child table (all must be 0)'
SELECT '1. occurrence_category: cadorsnumber + category' AS table_key,
       COUNT(*) - COUNT(DISTINCT (cadorsnumber, occurrence_category_etxt)) AS repeated_rows
FROM staging.occurrence_category
UNION ALL
SELECT '2. occurrence_event: cadorsnumber + event',
       COUNT(*) - COUNT(DISTINCT (cadorsnumber, event_name_enm))
FROM staging.occurrence_event
UNION ALL
SELECT '3. aircraft_information: aircraftnumber (as a number)',
       COUNT(*) - COUNT(DISTINCT aircraftnumber::numeric)
FROM staging.aircraft_information
UNION ALL
SELECT '4. aircraft_event: aircraftnumber + event_seq_num (as numbers)',
       COUNT(*) - COUNT(DISTINCT (aircraftnumber::numeric, event_seq_num::int))
FROM staging.aircraft_event
ORDER BY 1;

\echo '4. Orphans: child rows whose parent does not exist (all must be 0)'
SELECT '1. occurrence_category -> occurrence_information' AS link, COUNT(*) AS orphan_rows
FROM staging.occurrence_category c
WHERE NOT EXISTS (SELECT 1 FROM staging.occurrence_information o WHERE o.cadorsnumber = c.cadorsnumber)
UNION ALL
SELECT '2. occurrence_event -> occurrence_information', COUNT(*)
FROM staging.occurrence_event c
WHERE NOT EXISTS (SELECT 1 FROM staging.occurrence_information o WHERE o.cadorsnumber = c.cadorsnumber)
UNION ALL
SELECT '3. aircraft_information -> occurrence_information', COUNT(*)
FROM staging.aircraft_information c
WHERE NOT EXISTS (SELECT 1 FROM staging.occurrence_information o WHERE o.cadorsnumber = c.cadorsnumber)
UNION ALL
SELECT '4. aircraft_event -> occurrence_information', COUNT(*)
FROM staging.aircraft_event c
WHERE NOT EXISTS (SELECT 1 FROM staging.occurrence_information o WHERE o.cadorsnumber = c.cadorsnumber)
UNION ALL
SELECT '5. aircraft_event -> aircraft_information (aircraftnumber as a number)', COUNT(*)
FROM staging.aircraft_event e
WHERE NOT EXISTS (SELECT 1 FROM staging.aircraft_information a WHERE a.aircraftnumber::numeric = e.aircraftnumber::numeric)
ORDER BY 1;

\echo '5. Why aircraftnumber must be converted: matches compared as text vs as numbers'
SELECT (SELECT COUNT(*) FROM staging.aircraft_event e
        JOIN staging.aircraft_information a ON a.aircraftnumber = e.aircraftnumber)                   AS matches_as_text,
       (SELECT COUNT(*) FROM staging.aircraft_event e
        JOIN staging.aircraft_information a ON a.aircraftnumber::numeric = e.aircraftnumber::numeric) AS matches_as_numbers;

\echo '6. Aircraft events whose report differs from their aircraft''s report (must be 0)'
SELECT COUNT(*) AS mismatches
FROM staging.aircraft_event e
JOIN staging.aircraft_information a ON a.aircraftnumber::numeric = e.aircraftnumber::numeric
WHERE a.cadorsnumber <> e.cadorsnumber;

\echo '7. Columns stored as decimal text, which sql/02_core.sql converts to numbers'
SELECT '1. occurrence_information.fatalities' AS column_name,
       COUNT(*) FILTER (WHERE fatalities ~ '[.E]') AS decimal_text, COUNT(*) FILTER (WHERE fatalities IS NULL) AS empty
FROM staging.occurrence_information
UNION ALL
SELECT '2. occurrence_information.injuries',
       COUNT(*) FILTER (WHERE injuries ~ '[.E]'), COUNT(*) FILTER (WHERE injuries IS NULL)
FROM staging.occurrence_information
UNION ALL
SELECT '3. aircraft_information.aircraftnumber',
       COUNT(*) FILTER (WHERE aircraftnumber ~ '[.E]'), COUNT(*) FILTER (WHERE aircraftnumber IS NULL)
FROM staging.aircraft_information
UNION ALL
SELECT '4. aircraft_information.aircraftyearbuilt',
       COUNT(*) FILTER (WHERE aircraftyearbuilt ~ '[.E]'), COUNT(*) FILTER (WHERE aircraftyearbuilt IS NULL)
FROM staging.aircraft_information
ORDER BY 1;
