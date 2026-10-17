"""Register an unchanged local source file with explicit provenance and SHA-256.

Uses the Python standard library. Does not download data or infer source facts.
"""

import argparse
import csv
from datetime import datetime, timezone
import hashlib
from pathlib import Path
from urllib.parse import urlparse


FIELDS = [
    "source_name", "resource_name", "source_url", "filename",
    "downloaded_at_utc", "file_size_bytes", "sha256", "licence", "notes",
]
ROOT = Path(__file__).resolve().parents[1]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file", help="Downloaded file, relative to the repository root")
    parser.add_argument("--source", required=True, help="Publisher or source name")
    parser.add_argument("--resource", required=True, help="Actual resource title")
    parser.add_argument("--url", required=True, help="Actual HTTP(S) resource URL")
    parser.add_argument("--downloaded-at", required=True,
                        help="Actual ISO timestamp with timezone, e.g. 2026-10-16T15:00:00-04:00")
    parser.add_argument("--licence", required=True, help="Licence recorded on the source")
    parser.add_argument("--notes", default="")
    args = parser.parse_args()

    path = (ROOT / args.file).resolve()
    try:
        relative = path.relative_to(ROOT)
    except ValueError:
        parser.error("Source file must be inside this repository.")
    allowed_roots = [(ROOT / "data" / folder).resolve() for folder in ("raw", "metadata")]
    if not any(path.is_relative_to(folder) for folder in allowed_roots):
        parser.error("Source file must be under data/raw or data/metadata.")
    if not path.is_file() or path.name == ".gitkeep":
        parser.error("Provide an actual downloaded file, not a directory or placeholder.")
    parsed_url = urlparse(args.url)
    if parsed_url.scheme not in {"http", "https"} or not parsed_url.netloc:
        parser.error("Source URL must be a complete HTTP(S) URL.")
    if parsed_url.username or parsed_url.password:
        parser.error("Do not record credentials in source URLs.")
    try:
        downloaded = datetime.fromisoformat(args.downloaded_at.replace("Z", "+00:00"))
    except ValueError:
        parser.error("Download timestamp must be valid ISO format with a timezone.")
    if downloaded.tzinfo is None:
        parser.error("Download timestamp must include its timezone.")
    if downloaded > datetime.now(timezone.utc):
        parser.error("Download timestamp cannot be in the future.")
    for key in ("source", "resource", "licence"):
        if not getattr(args, key).strip():
            parser.error(f"--{key} must not be blank.")

    digest = hashlib.sha256()
    size = 0
    with path.open("rb") as stream:
        for block in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(block)
            size += len(block)
    row = dict(zip(FIELDS, [
        args.source.strip(), args.resource.strip(), args.url, relative.as_posix(),
        downloaded.astimezone(timezone.utc).isoformat(), str(size), digest.hexdigest(),
        args.licence.strip(), args.notes,
    ]))

    manifest = ROOT / "data" / "source_manifest.csv"
    exists = manifest.exists() and manifest.stat().st_size > 0
    if exists:
        with manifest.open(newline="", encoding="utf-8") as stream:
            reader = csv.DictReader(stream)
            if reader.fieldnames != FIELDS:
                parser.error("Manifest header differs from the expected schema; inspect it before writing.")
            for existing in reader:
                if None in existing or any(value is None for value in existing.values()):
                    parser.error("Manifest has malformed rows; inspect it before writing.")
                if existing == row:
                    print(f"Already registered: {relative.as_posix()}")
                    return
    with manifest.open("a", newline="", encoding="utf-8") as stream:
        writer = csv.DictWriter(stream, fieldnames=FIELDS)
        if not exists:
            writer.writeheader()
        writer.writerow(row)
    print(f"Registered: {relative.as_posix()} ({size} bytes, SHA-256 {digest.hexdigest()})")


if __name__ == "__main__":
    main()
