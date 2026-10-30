-- sql/04_reconciliation.sql  (issue #13)
-- Proves that no row was lost or multiplied between staging, core and analytics, and that the
-- database agrees with the profiling notebook (docs/profiling/).
--     psql -d cadors -f sql/04_reconciliation.sql

\echo '1. Every report appears exactly once at every layer (all three must be equal)'
SELECT (SELECT COUNT(DISTINCT cadorsnumber) FROM staging.occurrence_information) AS staging_reports,
       (SELECT COUNT(*) FROM core.occurrence)                                     AS core_reports,
       (SELECT COUNT(*) FROM analytics.occurrence)                                AS analytics_reports;

\echo '2. Child rows from staging to core (nothing dropped: each pair must be equal)'
SELECT '1. categories' AS child_rows, (SELECT COUNT(*) FROM staging.occurrence_category) AS in_staging,
       (SELECT COUNT(*) FROM core.occurrence_category) AS in_core
UNION ALL
SELECT '2. occurrence events', (SELECT COUNT(*) FROM staging.occurrence_event), (SELECT COUNT(*) FROM core.occurrence_event)
UNION ALL
SELECT '3. aircraft', (SELECT COUNT(*) FROM staging.aircraft_information), (SELECT COUNT(*) FROM core.aircraft)
UNION ALL
SELECT '4. aircraft events', (SELECT COUNT(*) FROM staging.aircraft_event), (SELECT COUNT(*) FROM core.aircraft_event)
ORDER BY 1;

\echo '3. Child-row counts carried into analytics.occurrence (each pair must be equal)'
SELECT '1. categories' AS child_rows, (SELECT SUM(n_categories) FROM analytics.occurrence) AS summed_in_analytics,
       (SELECT COUNT(*) FROM core.occurrence_category) AS in_core
UNION ALL
SELECT '2. occurrence events', (SELECT SUM(n_occurrence_events) FROM analytics.occurrence), (SELECT COUNT(*) FROM core.occurrence_event)
UNION ALL
SELECT '3. aircraft', (SELECT SUM(n_aircraft) FROM analytics.occurrence), (SELECT COUNT(*) FROM core.aircraft)
UNION ALL
SELECT '4. aircraft events', (SELECT SUM(n_aircraft_events) FROM analytics.occurrence), (SELECT COUNT(*) FROM core.aircraft_event)
ORDER BY 1;

\echo '4. Panel total = category labels on aerodrome-linked reports (must be equal)'
SELECT (SELECT SUM(reports) FROM analytics.airport_category_month) AS panel_total,
       (SELECT COUNT(*) FROM core.occurrence_category c
        JOIN core.occurrence o USING (cadorsnumber)
        WHERE o.aerodrome_id IS NOT NULL)                           AS category_labels_at_aerodromes;

\echo '5. Accidents and complete years (profiling: 10,026 accidents; complete years 1993 to 2025)'
SELECT SUM(is_accident::int)                       AS accidents,
       MIN(year) FILTER (WHERE in_complete_year)   AS first_complete_year,
       MAX(year) FILTER (WHERE in_complete_year)   AS last_complete_year
FROM analytics.occurrence;

\echo '6. Reports and accidents in selected years (compare with docs/profiling/reports_per_year.csv)'
SELECT year, COUNT(*) AS reports, SUM(is_accident::int) AS accidents
FROM analytics.occurrence
WHERE year IN (1993, 2001, 2019, 2020, 2025, 2026)
GROUP BY year
ORDER BY year;

\echo '7. Why every count uses DISTINCT cadorsnumber: rows from a careless join vs reports'
SELECT COUNT(*)                       AS rows_from_careless_join,
       COUNT(DISTINCT o.cadorsnumber) AS reports
FROM core.occurrence o
LEFT JOIN core.occurrence_category c USING (cadorsnumber)
LEFT JOIN core.occurrence_event e USING (cadorsnumber)
LEFT JOIN core.aircraft a USING (cadorsnumber);
