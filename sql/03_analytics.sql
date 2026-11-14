-- sql/03_analytics.sql  (issue #13)
-- Analytical datasets for RQ1 and RQ3, built from core.
--     psql -d cadors -v ON_ERROR_STOP=1 -f sql/03_analytics.sql
--
-- analytics.occurrence              one row per report, with time fields and child-row counts
-- analytics.airport_category_month  reports per aerodrome x category x month (distinct reports)
--
-- Not decided here (team decisions, issue #13 and agile/decision_log.md):
-- * the study window (complete years 1993-2025, or 2001-2025 because of finding F-10);
-- * whether a month with no reports is an observed zero or not observed. The panel below holds
--   only months with at least one report; zero rows are added once that decision is made.

BEGIN;

CREATE SCHEMA IF NOT EXISTS analytics;
DROP TABLE IF EXISTS analytics.airport_category_month, analytics.occurrence CASCADE;

CREATE TABLE analytics.occurrence AS
WITH year_months AS (     -- a complete year has reports in all 12 months and is not the latest year
    SELECT EXTRACT(YEAR FROM occurrence_date)::int              AS year,
           COUNT(DISTINCT DATE_TRUNC('month', occurrence_date)) AS months_with_reports
    FROM core.occurrence
    GROUP BY 1
),
latest AS (SELECT MAX(EXTRACT(YEAR FROM occurrence_date))::int AS year FROM core.occurrence),
cat AS (SELECT cadorsnumber, COUNT(*) AS n FROM core.occurrence_category GROUP BY 1),
evt AS (SELECT cadorsnumber, COUNT(*) AS n FROM core.occurrence_event GROUP BY 1),
air AS (SELECT cadorsnumber, COUNT(*) AS n FROM core.aircraft GROUP BY 1),
aev AS (SELECT cadorsnumber, COUNT(*) AS n FROM core.aircraft_event GROUP BY 1)
SELECT
    o.cadorsnumber,
    o.occurrence_date,
    EXTRACT(YEAR FROM o.occurrence_date)::int            AS year,
    EXTRACT(MONTH FROM o.occurrence_date)::int           AS month_of_year,
    DATE_TRUNC('month', o.occurrence_date)::date         AS month,
    (ym.months_with_reports = 12 AND ym.year < l.year)   AS in_complete_year,
    o.occurrence_type,
    (o.occurrence_type = 'Accident')                     AS is_accident,
    o.aerodrome_id,
    o.tc_region,
    o.country,
    (o.country = 'Canada')                               AS in_canada,      -- NULL when the country is empty
    COALESCE(cat.n, 0)                                   AS n_categories,
    COALESCE(evt.n, 0)                                   AS n_occurrence_events,
    COALESCE(air.n, 0)                                   AS n_aircraft,
    COALESCE(aev.n, 0)                                   AS n_aircraft_events
FROM core.occurrence o
JOIN year_months ym ON ym.year = EXTRACT(YEAR FROM o.occurrence_date)::int
CROSS JOIN latest l
LEFT JOIN cat ON cat.cadorsnumber = o.cadorsnumber
LEFT JOIN evt ON evt.cadorsnumber = o.cadorsnumber
LEFT JOIN air ON air.cadorsnumber = o.cadorsnumber
LEFT JOIN aev ON aev.cadorsnumber = o.cadorsnumber;
ALTER TABLE analytics.occurrence ADD PRIMARY KEY (cadorsnumber);

-- Each report counts once per category label it carries, so summing over categories counts some
-- reports more than once; use analytics.occurrence for report totals.
CREATE TABLE analytics.airport_category_month AS
SELECT
    o.aerodrome_id,
    c.category,
    o.month,
    BOOL_AND(o.in_complete_year)                                 AS in_complete_year,
    COUNT(DISTINCT o.cadorsnumber)                               AS reports,
    COUNT(DISTINCT o.cadorsnumber) FILTER (WHERE o.is_accident)  AS accident_reports
FROM analytics.occurrence o
JOIN core.occurrence_category c ON c.cadorsnumber = o.cadorsnumber
WHERE o.aerodrome_id IS NOT NULL
GROUP BY o.aerodrome_id, c.category, o.month;
ALTER TABLE analytics.airport_category_month ADD PRIMARY KEY (aerodrome_id, category, month);

COMMIT;

\echo 'Analytics tables'
SELECT '1. analytics.occurrence' AS table_name, COUNT(*) AS row_count FROM analytics.occurrence
UNION ALL SELECT '2. analytics.airport_category_month', COUNT(*) FROM analytics.airport_category_month
ORDER BY 1;
