-- sql/02_core.sql  (issue #13)
-- Typed core tables with primary and foreign keys, built from staging.
--     psql -d cadors -v ON_ERROR_STOP=1 -f sql/02_core.sql
--
-- Rules
-- * Nothing is dropped: every staging row becomes one core row (checked in sql/04_reconciliation.sql).
-- * Identifying fields (aircraft registration, foreign registration, flight number, operator, owner)
--   are NOT copied; they stay in staging only. English columns only; French twins stay in staging.
-- * Decimal text is converted with ROUND(...::numeric): fatalities, injuries, aircraftnumber and
--   aircraftyearbuilt are stored like "1.000000000000000000" or "0E-18".
-- * aircraftnumber is an aircraft-record ID, not 1, 2, ... per report (finding F-09).
-- * Outcome fields (fatalities, injuries, damage, TSB class) are kept for description but must
--   never be used as RQ2 predictors (issue #4).
-- * Empty means NULL everywhere in core: staging holds some empty cells as NULL and some as ''
--   (quoted empty text, e.g. 53,483 in dayornight), so text columns go through NULLIF(..., '').

BEGIN;

CREATE SCHEMA IF NOT EXISTS core;
DROP TABLE IF EXISTS core.aircraft_event, core.aircraft, core.occurrence_event,
                     core.occurrence_category, core.occurrence CASCADE;

-- One row per occurrence report.
CREATE TABLE core.occurrence AS
SELECT
    cadorsnumber,
    occurrencedate::date                         AS occurrence_date,      -- every value is yyyy-mm-dd
    NULLIF(occurrencetime, '')                   AS occurrence_time_utc,  -- text "HHMM Z" (Z = UTC)
    NULLIF(dayornight, '')                       AS day_or_night,
    occurrencetypedescriptione                   AS occurrence_type,      -- Accident / Incident: the RQ2 target
    ROUND(fatalities::numeric)::int              AS fatalities,           -- outcome field
    ROUND(injuries::numeric)::int                AS injuries,             -- outcome field
    NULLIF(aerodromeid, '')                      AS aerodrome_id,
    NULLIF(aerodromelocation, '')                AS aerodrome_location,
    NULLIF(occurrencelocation, '')               AS occurrence_location,
    NULLIF(subdivision_enm, '')                  AS subdivision,
    NULLIF(tc_region_enm, '')                    AS tc_region,
    NULLIF(country_enm, '')                      AS country,
    NULLIF(worldareanamee, '')                   AS world_area,
    NULLIF(aornumber, '')                        AS aor_number,
    NULLIF(occurrence_class_type_elbl, '')       AS tsb_class,            -- outcome-related; never an RQ2 predictor
    NULLIF(tsboccurrencenumber, '')              AS tsb_occurrence_number
FROM staging.occurrence_information;
ALTER TABLE core.occurrence ADD PRIMARY KEY (cadorsnumber);
CREATE INDEX ON core.occurrence (occurrence_date);
CREATE INDEX ON core.occurrence (aerodrome_id);

-- One row per category label on a report.
CREATE TABLE core.occurrence_category AS
SELECT cadorsnumber, occurrence_category_etxt AS category
FROM staging.occurrence_category;
ALTER TABLE core.occurrence_category
    ADD PRIMARY KEY (cadorsnumber, category),
    ADD FOREIGN KEY (cadorsnumber) REFERENCES core.occurrence (cadorsnumber);

-- One row per occurrence-level event label on a report.
CREATE TABLE core.occurrence_event AS
SELECT cadorsnumber, event_name_enm AS event
FROM staging.occurrence_event;
ALTER TABLE core.occurrence_event
    ADD PRIMARY KEY (cadorsnumber, event),
    ADD FOREIGN KEY (cadorsnumber) REFERENCES core.occurrence (cadorsnumber);

-- One row per aircraft involved in a report.
CREATE TABLE core.aircraft AS
SELECT
    ROUND(aircraftnumber::numeric)::bigint       AS aircraft_id,
    cadorsnumber,
    NULLIF(categorydescriptione, '')             AS aircraft_category,
    NULLIF(flight_rule_enm, '')                  AS flight_rule,
    NULLIF(phasenamee, '')                       AS flight_phase,
    NULLIF(operatortypedescriptione, '')         AS operator_type,
    NULLIF(operation_sector_elbl, '')            AS operation_sector,
    NULLIF(country_enm, '')                      AS aircraft_country,
    NULLIF(aircraft_make_name_nm, '')            AS make,
    NULLIF(aircraft_model_name_nm, '')           AS model,
    ROUND(NULLIF(aircraftyearbuilt, '')::numeric)::int AS year_built,
    CASE homebuiltaircraft WHEN 'Yes' THEN true WHEN 'No' THEN false END AS homebuilt,
    NULLIF(enginetypedescriptione, '')           AS engine_type,
    NULLIF(geartypedescriptione, '')             AS gear_type,
    NULLIF(damagedescriptione, '')               AS damage            -- outcome field; never an RQ2 predictor
FROM staging.aircraft_information;
ALTER TABLE core.aircraft
    ADD PRIMARY KEY (aircraft_id),
    ADD FOREIGN KEY (cadorsnumber) REFERENCES core.occurrence (cadorsnumber);
CREATE INDEX ON core.aircraft (cadorsnumber);

-- One row per event recorded for one aircraft, in sequence.
CREATE TABLE core.aircraft_event AS
SELECT
    ROUND(aircraftnumber::numeric)::bigint AS aircraft_id,
    event_seq_num::int                     AS event_seq,
    cadorsnumber,
    event_name_enm                         AS event
FROM staging.aircraft_event;
ALTER TABLE core.aircraft_event
    ADD PRIMARY KEY (aircraft_id, event_seq),
    ADD FOREIGN KEY (aircraft_id) REFERENCES core.aircraft (aircraft_id),
    ADD FOREIGN KEY (cadorsnumber) REFERENCES core.occurrence (cadorsnumber);
CREATE INDEX ON core.aircraft_event (cadorsnumber);

COMMIT;

\echo 'Core row counts (must equal the staging row counts: nothing is dropped)'
SELECT '1. occurrence' AS table_name, COUNT(*) AS row_count FROM core.occurrence
UNION ALL SELECT '2. occurrence_category', COUNT(*) FROM core.occurrence_category
UNION ALL SELECT '3. occurrence_event',    COUNT(*) FROM core.occurrence_event
UNION ALL SELECT '4. aircraft',            COUNT(*) FROM core.aircraft
UNION ALL SELECT '5. aircraft_event',      COUNT(*) FROM core.aircraft_event
ORDER BY 1;
