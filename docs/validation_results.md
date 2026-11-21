# CADORS snapshot and relationship validation
Generated 2026-11-20 00:42 UTC | machine-local raw files, not committed
## 1. Snapshot files vs manifest (SHA-256 and size)
- CADORS_Aircraft_Event_Information.csv
  size 30,874,963 bytes | sha256 5ee01d85fc74e2025edc... | MATCH
  file mtime(UTC) 2026-11-14 01:39 (mtime alone does not prove the download date) registered 2026-10-15T04:08:01+00:00
- CADORS_Aircraft_Information.csv
  size 91,008,453 bytes | sha256 539212b506a59013aaba... | DIFFERS FROM MANIFEST ROW (a different snapshot is registered)
  file mtime(UTC) 2026-11-14 01:39 (mtime alone does not prove the download date) registered 2026-10-15T04:07:58+00:00
- CADORS_Occurrence_Category.csv
  size 34,037,055 bytes | sha256 f4c46f712dc661bc9b71... | DIFFERS FROM MANIFEST ROW (a different snapshot is registered)
  file mtime(UTC) 2026-11-14 01:39 (mtime alone does not prove the download date) registered 2026-10-15T04:07:42+00:00
- CADORS_Occurrence_Event_Information.csv
  size 13,135,877 bytes | sha256 999c62f0efff983c0b72... | MATCH
  file mtime(UTC) 2026-11-14 01:39 (mtime alone does not prove the download date) registered 2026-10-15T04:07:43+00:00
- CADORS_Occurrence_Information.csv
  size 98,580,348 bytes | sha256 fe7ddded7b6db686d652... | MATCH
  file mtime(UTC) 2026-11-14 01:39 (mtime alone does not prove the download date) registered 2026-10-15T04:07:39+00:00

## 2-5. Table checks
loaded occurrence_information from CADORS_Occurrence_Information.csv
loaded occurrence_category from CADORS_Occurrence_Category.csv
loaded occurrence_event from CADORS_Occurrence_Event_Information.csv
loaded aircraft_information from CADORS_Aircraft_Information.csv
loaded aircraft_event from CADORS_Aircraft_Event_Information.csv
### occurrence_information
- rows: 407,168 | columns: 23
- missing identifier (cadorsnumber): 0
- fully duplicated rows (every column identical): 0
- rows sharing a duplicated cadorsnumber: 0
### occurrence_category
- rows: 561,530 | columns: 3
- missing identifier (cadorsnumber): 0
- fully duplicated rows (every column identical): 0
- rows sharing a duplicated cadorsnumber: 154,869
### occurrence_event
- rows: 196,743 | columns: 3
- missing identifier (cadorsnumber): 0
- fully duplicated rows (every column identical): 0
- rows sharing a duplicated cadorsnumber: 35,449
### aircraft_information
- rows: 331,248 | columns: 31
- missing identifier (cadorsnumber): 0
- fully duplicated rows (every column identical): 0
- rows sharing a duplicated cadorsnumber: 35,977
### aircraft_event
- rows: 432,533 | columns: 5
- missing identifier (cadorsnumber): 0
- fully duplicated rows (every column identical): 0
- rows sharing a duplicated cadorsnumber: 157,283

### cadorsnumber unique and complete in the occurrence table: True

## 4-5. Identifying columns and orphans per child table
- occurrence_category: best key starting with cadorsnumber = ['cadorsnumber', 'occurrence_category_etxt'] (residual duplicate rows: 0)
  child rows with no matching occurrence: 10
- occurrence_event: best key starting with cadorsnumber = ['cadorsnumber', 'event_name_enm'] (residual duplicate rows: 0)
  child rows with no matching occurrence: 0
- aircraft_information: best key starting with cadorsnumber = ['cadorsnumber', 'aircraftnumber'] (residual duplicate rows: 0)
  child rows with no matching occurrence: 8
- aircraft_event: best key starting with cadorsnumber = ['cadorsnumber', 'event_seq_num'] (residual duplicate rows: 809)
  child rows with no matching occurrence: 0
- documented keys, aircraftnumber as a whole number (finding F-09): aircraft_information aircraftnumber repeats 0; aircraft_event (aircraftnumber, event_seq_num) repeats 0
## 6. Aircraft-event records with no matching aircraft (IDs compared as whole numbers, finding F-09)
- via (cadorsnumber, aircraftnumber): 468 unmatched aircraft-event rows
## 7. Occurrence-level merge test (children summarized to one row per occurrence)
- merged rows: 407,168 | occurrence rows: 407,168 | count preserved: True
- occurrence IDs unique after merge: True
- VERDICT: PASS - proposed joins do not inflate occurrence counts
