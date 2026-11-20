"""Validate the local CADORS snapshot against the manifest and test table relationships.

Week 3, issues #2 and #3. Checks:
  1. File sizes and SHA-256 hashes vs data/source_manifest.csv.
  2. Row counts, missing identifiers, fully duplicated rows per table.
  3. cadorsnumber uniqueness in the occurrence table.
  4. Smallest identifying column combination per child table.
  5. Exact counts of child records with no matching occurrence.
  6. Aircraft-event records with no matching aircraft row.
  7. Occurrence-level merge test: summarized children must not inflate counts.

Reads only; never modifies data/raw/. Runtime ~2-4 minutes, ~2 GB RAM.

Usage (from the repository root):
    python scripts/validate_cadors.py --out docs/validation_results.md
"""

import argparse
import csv
import hashlib
from datetime import datetime, timezone
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[1]

TABLES = {
    "occurrence_information": "occurrence_information",
    "occurrence_category": "occurrence_category",
    "occurrence_event": "occurrence_event",
    "aircraft_information": "aircraft_information",
    "aircraft_event": "aircraft_event",
}

KEY_CANDIDATES = ("cadorsnumber", "cadors_number", "cadors_no", "report_id")

REPORT = []


def emit(text=""):
    print(text)
    REPORT.append(text)


def norm(c):
    return "".join(ch if ch.isalnum() else "_" for ch in str(c).lower()).strip("_")


def find_col(df, *cands, required=True):
    nmap = {norm(c): c for c in df.columns}
    for cand in cands:
        if norm(cand) in nmap:
            return nmap[norm(cand)]
    if required:
        raise KeyError("None of " + str(cands) + " in columns: " + str(list(df.columns)))
    return None


def read_robust(path):
    for enc in ("utf-8-sig", "utf-8", "cp1252"):
        try:
            return pd.read_csv(path, encoding=enc, low_memory=False)
        except UnicodeDecodeError:
            continue
    return pd.read_csv(path, encoding="latin-1", low_memory=False)


def hash_file(path):
    digest = hashlib.sha256()
    size = 0
    with open(path, "rb") as stream:
        for block in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(block)
            size += len(block)
    return digest.hexdigest(), size


def check_files_against_manifest(raw_dir, manifest_path):
    emit("## 1. Snapshot files vs manifest (SHA-256 and size)")
    manifest = {}
    if manifest_path.exists():
        with open(manifest_path, newline="", encoding="utf-8") as fh:
            for row in csv.DictReader(fh):
                manifest[Path(row["filename"]).name] = row
    for path in sorted(raw_dir.glob("*.csv")):
        digest, size = hash_file(path)
        mtime = datetime.fromtimestamp(path.stat().st_mtime, tz=timezone.utc)
        row = manifest.get(path.name)
        if row is None:
            status = "NOT REGISTERED IN MANIFEST"
            registered = ""
        elif row["sha256"] == digest and int(row["file_size_bytes"]) == size:
            status = "MATCH"
            registered = "registered " + row["downloaded_at_utc"]
        else:
            status = "DIFFERS FROM MANIFEST ROW (a different snapshot is registered)"
            registered = "registered " + row["downloaded_at_utc"]
        emit("- " + path.name)
        emit("  size " + f"{size:,}" + " bytes | sha256 " + digest[:20] + "... | " + status)
        emit("  file mtime(UTC) " + f"{mtime:%Y-%m-%d %H:%M}" + " (mtime alone does not prove the download date) " + registered)
    for name, row in sorted(manifest.items()):
        if not (raw_dir / name).exists():
            emit("- manifest row with no local file: " + row["filename"] + " (registered " + row["downloaded_at_utc"] + ")")


def table_checks(name, df, key_col):
    emit("### " + name)
    emit("- rows: " + f"{len(df):,}" + " | columns: " + str(len(df.columns)))
    emit("- missing identifier (" + key_col + "): " + f"{int(df[key_col].isna().sum()):,}")
    emit("- fully duplicated rows (every column identical): " + f"{int(df.duplicated().sum()):,}")
    emit("- rows sharing a duplicated " + key_col + ": " + f"{int(df.duplicated(subset=[key_col]).sum()):,}")


def identifying_combo(df, key_col):
    """Smallest set of columns that uniquely identifies rows of a child table."""
    base_dups = int(df.duplicated(subset=[key_col]).sum())
    if base_dups == 0:
        return [key_col], 0
    others = [c for c in df.columns if c != key_col and df[c].notna().mean() >= 0.95]

    def pref(c):
        low = c.lower()
        return (0 if any(t in low for t in ("id", "number", "no", "code")) else 1, c)

    others.sort(key=pref)
    best_combo, best_dups = [key_col], base_dups
    for c in others[:12]:
        d = int(df.duplicated(subset=[key_col, c]).sum())
        if d == 0:
            return [key_col, c], 0
        if d < best_dups:
            best_combo, best_dups = [key_col, c], d
    return best_combo, best_dups


def as_id_text(series):
    """IDs as text; whole-number decimals such as 521473.0 become 521473 (finding F-09)."""
    numbers = pd.to_numeric(series, errors="coerce")
    if numbers.notna().all() and (numbers == numbers.round()).all():
        return numbers.round().astype("int64").astype(str)
    return series.astype(str)


def aircraft_event_orphans(air_info, air_event, key_col):
    """Aircraft-event rows whose (cadorsnumber, shared column) pair matches no aircraft row."""
    common = [c for c in air_event.columns if c in air_info.columns and norm(c) != norm(key_col)]
    results = []
    for c in common:
        parent = air_info[[key_col, c]].dropna()
        parent = pd.DataFrame({key_col: parent[key_col].astype(str), c: as_id_text(parent[c])}).drop_duplicates()
        child = air_event[[key_col, c]].dropna()
        child = pd.DataFrame({key_col: child[key_col].astype(str), c: as_id_text(child[c])})
        merged = child.merge(parent, on=[key_col, c], how="left", indicator=True)
        results.append((int((merged["_merge"] == "left_only").sum()), c))
    results.sort()
    emit("## 6. Aircraft-event records with no matching aircraft (IDs compared as whole numbers, finding F-09)")
    for orphans, c in results[:5]:
        emit("- via (" + key_col + ", " + c + "): " + f"{orphans:,}" + " unmatched aircraft-event rows")
    return results[0] if results else (None, None)


def merge_test(occ_key_series, occ_n, children, key_cols):
    emit("## 7. Occurrence-level merge test (children summarized to one row per occurrence)")
    merged = pd.DataFrame({"cadorsnumber": occ_key_series.astype(str)})
    for name, df in children.items():
        s = df[key_cols[name]].astype(str).value_counts()
        s.index.name = "cadorsnumber"
        summ = s.reset_index().rename(columns={"count": name + "_rows"})
        merged = merged.merge(summ, on="cadorsnumber", how="left")
    ok_rows = len(merged) == occ_n
    ok_unique = bool(merged["cadorsnumber"].is_unique)
    emit("- merged rows: " + f"{len(merged):,}" + " | occurrence rows: " + f"{occ_n:,}" + " | count preserved: " + str(ok_rows))
    emit("- occurrence IDs unique after merge: " + str(ok_unique))
    verdict = "PASS - proposed joins do not inflate occurrence counts" if (ok_rows and ok_unique) else "FAIL - do not join at occurrence level until investigated"
    emit("- VERDICT: " + verdict)
    return ok_rows and ok_unique


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--raw-dir", default="data/raw")
    parser.add_argument("--manifest", default="data/source_manifest.csv")
    parser.add_argument("--out", default=None, help="optional report path, e.g. docs/validation_results.md")
    args = parser.parse_args()

    raw_dir = (ROOT / args.raw_dir).resolve()
    manifest_path = (ROOT / args.manifest).resolve()
    if not raw_dir.is_dir():
        raise SystemExit("Raw directory not found: " + str(raw_dir))

    emit("# CADORS snapshot and relationship validation")
    emit("Generated " + f"{datetime.now(timezone.utc):%Y-%m-%d %H:%M}" + " UTC | machine-local raw files, not committed")

    check_files_against_manifest(raw_dir, manifest_path)

    emit("")
    emit("## 2-5. Table checks")
    tables = {}
    for name, hint in TABLES.items():
        matches = sorted(f for f in raw_dir.glob("*.csv") if hint in f.name.lower())
        if not matches:
            emit("MISSING CSV for " + name)
            continue
        tables[name] = read_robust(matches[0])
        emit("loaded " + name + " from " + matches[0].name)

    key_cols = {name: find_col(df, *KEY_CANDIDATES) for name, df in tables.items()}
    for name, df in tables.items():
        table_checks(name, df, key_cols[name])

    occ = tables["occurrence_information"]
    occ_key = key_cols["occurrence_information"]
    occ_key_ok = bool(occ[occ_key].notna().all() and occ[occ_key].is_unique)
    emit("")
    emit("### cadorsnumber unique and complete in the occurrence table: " + str(occ_key_ok))

    children = {n: d for n, d in tables.items() if n != "occurrence_information"}
    occ_keys = set(occ[occ_key].dropna().astype(str))
    emit("")
    emit("## 4-5. Identifying columns and orphans per child table")
    for name, df in children.items():
        combo, residual = identifying_combo(df, key_cols[name])
        emit("- " + name + ": best key starting with cadorsnumber = " + str(combo) + " (residual duplicate rows: " + f"{residual:,}" + ")")
        k = df[key_cols[name]].dropna().astype(str)
        emit("  child rows with no matching occurrence: " + f"{int((~k.isin(occ_keys)).sum()):,}")

    air, aev = tables["aircraft_information"], tables["aircraft_event"]
    air_id = as_id_text(air[find_col(air, "aircraftnumber")])
    aev_key = pd.DataFrame({"aircraftnumber": as_id_text(aev[find_col(aev, "aircraftnumber")]),
                            "event_seq_num": aev[find_col(aev, "event_seq_num")].astype(str)})
    emit("- documented keys, aircraftnumber as a whole number (finding F-09): aircraft_information "
         + "aircraftnumber repeats " + f"{int(air_id.duplicated().sum()):,}"
         + "; aircraft_event (aircraftnumber, event_seq_num) repeats " + f"{int(aev_key.duplicated().sum()):,}")
    aircraft_event_orphans(tables["aircraft_information"], tables["aircraft_event"], key_cols["aircraft_information"])
    merge_test(occ[occ_key], len(occ), children, key_cols)

    if args.out:
        out_path = (ROOT / args.out).resolve()
        out_path.parent.mkdir(parents=True, exist_ok=True)
        with open(out_path, "w", encoding="utf-8") as fh:
            fh.write("\n".join(REPORT) + "\n")
        emit("")
        emit("Report written to " + args.out)


if __name__ == "__main__":
    main()