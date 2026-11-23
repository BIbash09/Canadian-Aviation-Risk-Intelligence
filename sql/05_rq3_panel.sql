-- sql/05_rq3_panel.sql  (RQ3 modelling table)


BEGIN;

DROP TABLE IF EXISTS analytics.rq3_panel;

CREATE TABLE analytics.rq3_panel AS
WITH labelled AS (      -- one row per category label on a report in Canada at a recorded aerodrome
    SELECT o.aerodrome_id, c.category, o.month, o.year, o.cadorsnumber, o.is_accident
    FROM analytics.occurrence o
    JOIN core.occurrence_category c ON c.cadorsnumber = o.cadorsnumber
    WHERE o.in_canada
      AND o.aerodrome_id IS NOT NULL
      AND o.year <= 2025
),
pairs AS (              -- pairs with at least one report in 2001-2025, and where each series starts
    SELECT aerodrome_id, category,
           GREATEST(MIN(month), DATE '2001-01-01') AS first_month
    FROM labelled
    GROUP BY aerodrome_id, category
    HAVING MAX(year) >= 2001
),
grid AS (               -- every month from the series start to December 2025
    SELECT p.aerodrome_id, p.category, m::date AS month
    FROM pairs p
    CROSS JOIN LATERAL generate_series(p.first_month::timestamp, TIMESTAMP '2025-12-01',
                                       INTERVAL '1 month') AS m
),
counts AS (
    SELECT aerodrome_id, category, month,
           COUNT(DISTINCT cadorsnumber)                            AS reports,
           COUNT(DISTINCT cadorsnumber) FILTER (WHERE is_accident) AS accident_reports
    FROM labelled
    WHERE year >= 2001
    GROUP BY aerodrome_id, category, month
)
SELECT g.aerodrome_id,
       g.category,
       g.month,
       EXTRACT(YEAR FROM g.month)::int  AS year,
       EXTRACT(MONTH FROM g.month)::int AS month_of_year,
       COALESCE(c.reports, 0)           AS reports,
       COALESCE(c.accident_reports, 0)  AS accident_reports
FROM grid g
LEFT JOIN counts c USING (aerodrome_id, category, month);

ALTER TABLE analytics.rq3_panel ADD PRIMARY KEY (aerodrome_id, category, month);

COMMIT;

\echo '1. Reports in the panel = category labels on reports in Canada at an aerodrome, 2001-2025 (must be equal)'
SELECT (SELECT SUM(reports) FROM analytics.rq3_panel) AS panel_reports,
       (SELECT COUNT(*)
        FROM core.occurrence_category c
        JOIN analytics.occurrence o ON o.cadorsnumber = c.cadorsnumber
        WHERE o.in_canada AND o.aerodrome_id IS NOT NULL
          AND o.year BETWEEN 2001 AND 2025)          AS labels_in_scope;

\echo '2. Every series runs without gaps to December 2025 (bad_series must be 0)'
SELECT COUNT(*) AS bad_series
FROM (SELECT MIN(month) AS first_month, MAX(month) AS last_month, COUNT(*) AS n_months
      FROM analytics.rq3_panel
      GROUP BY aerodrome_id, category) s
WHERE s.last_month <> DATE '2025-12-01'
   OR s.first_month < DATE '2001-01-01'
   OR s.n_months <> (EXTRACT(YEAR FROM AGE(s.last_month, s.first_month)) * 12
                     + EXTRACT(MONTH FROM AGE(s.last_month, s.first_month)) + 1);

\echo '3. Panel size and share of zero months'
SELECT COUNT(DISTINCT (aerodrome_id, category))  AS series,
       COUNT(*)                                  AS panel_rows,
       ROUND(100.0 * AVG((reports = 0)::int), 1) AS pct_zero_months
FROM analytics.rq3_panel;

\echo '4. Eligible RQ3 series: pairs with at least 12, 36 and 60 reports in 2001-2018 (record in freeze item 2)'
SELECT COUNT(*) FILTER (WHERE n >= 12) AS pairs_12_plus,
       COUNT(*) FILTER (WHERE n >= 36) AS pairs_36_plus,
       COUNT(*) FILTER (WHERE n >= 60) AS pairs_60_plus
FROM (SELECT aerodrome_id, category, SUM(reports) AS n
      FROM analytics.rq3_panel
      WHERE year BETWEEN 2001 AND 2018
      GROUP BY aerodrome_id, category) s;


\echo '5. Every report is counted once: excluded by step, then kept (the parts must add up to all reports)'
SELECT COUNT(*)                                                                      AS all_reports,
       COUNT(*) FILTER (WHERE year < 2001)                                           AS before_2001,
       COUNT(*) FILTER (WHERE year > 2025)                                           AS after_2025,
       COUNT(*) FILTER (WHERE year BETWEEN 2001 AND 2025 AND in_canada IS NOT TRUE)  AS outside_canada_or_unknown,
       COUNT(*) FILTER (WHERE year BETWEEN 2001 AND 2025 AND in_canada
                          AND aerodrome_id IS NULL)                                  AS no_aerodrome,
       COUNT(*) FILTER (WHERE year BETWEEN 2001 AND 2025 AND in_canada
                          AND aerodrome_id IS NOT NULL AND n_categories = 0)         AS no_category_label,
       COUNT(*) FILTER (WHERE year BETWEEN 2001 AND 2025 AND in_canada
                          AND aerodrome_id IS NOT NULL AND n_categories > 0)         AS reports_in_panel
FROM analytics.occurrence;
