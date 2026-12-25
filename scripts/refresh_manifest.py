#!/usr/bin/env python3
"""Refresh or check repository_manifest.json file sizes, hashes and counts.

Run from any working directory:
    python scripts/refresh_manifest.py         # write the manifest
    python scripts/refresh_manifest.py --check  # fail if the checked-in manifest is stale
"""
from __future__ import annotations
import argparse
import csv
import hashlib
import json
import sqlite3
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
MANIFEST = ROOT / "repository_manifest.json"


def rows(path: Path):
    with path.open("r", encoding="utf-8-sig", newline="") as handle:
        return list(csv.DictReader(handle))


def is_ignored_artifact(path: Path) -> bool:
    """Keep local/runtime artefacts out of the deliverable manifest inventory."""
    ignored_parts = {".git", ".venv", "venv", "env", "__pycache__", ".idea", ".vscode"}
    if any(part in ignored_parts for part in path.parts):
        return True
    name = path.name
    if name in {".DS_Store", "Thumbs.db", "Desktop.ini"}:
        return True
    if name in {".env"} or (name.startswith(".env.") and name != ".env.example"):
        return True
    if name.endswith((".pyc", ".pyo", ".tmp", ".log", ".bak", "~")):
        return True
    if name.endswith(("-journal", "-wal", "-shm", ".sqlite-journal", ".sqlite-wal", ".sqlite-shm")):
        return True
    return False


def build_manifest() -> dict:
    data_csvs = sorted((ROOT / "data").glob("*.csv"))
    data_counts = {p.name: len(rows(p)) for p in data_csvs}
    source_count = len(rows(ROOT / "sources" / "source_register.csv"))
    dcf_model_count = len(rows(ROOT / "valuation" / "dcf_model_register.csv"))
    annual_rows = rows(ROOT / "data" / "annual_financials.csv")

    conn = sqlite3.connect(ROOT / "data" / "nike_research.sqlite")
    try:
        table_names = sorted(r[0] for r in conn.execute("SELECT name FROM sqlite_master WHERE type='table'"))
        table_counts = {name: conn.execute(f'SELECT COUNT(*) FROM "{name}"').fetchone()[0] for name in table_names}
    finally:
        conn.close()

    inventory = []
    for path in sorted(
        p for p in ROOT.rglob("*")
        if p.is_file() and p != MANIFEST and not is_ignored_artifact(p.relative_to(ROOT))
    ):
        rel = path.relative_to(ROOT).as_posix()
        payload = path.read_bytes()
        inventory.append({"path": rel, "bytes": len(payload), "sha256": hashlib.sha256(payload).hexdigest()})

    draft_files = sorted(
        p.relative_to(ROOT).as_posix()
        for p in (ROOT / "drafts").rglob("*")
        if p.is_file() and p.name != "README.md"
    )
    return {
        "schema_version": "1.2",
        "repository": "asymmetrical-cherry-nike-research",
        "publisher": "Asymmetrical Cherry",
        "company": "NIKE, Inc.",
        "ticker": "NKE",
        "research_cutoff": "2026-12-25",
        "manifest_generated": "2026-12-25",
        "currency": "USD",
        "dataset_format": ["CSV", "SQLite", "Markdown", "SQL", "Python", "JSON", "YAML"],
        "status": "final Substack manuscript included; social drafts segregated; DCF outputs unvalidated",
        "counts": {
            "file_count_excluding_manifest": len(inventory),
            "data_csv_files": len(data_csvs),
            "data_csv_rows_excluding_headers": sum(data_counts.values()),
            "sqlite_tables": len(table_names),
            "sqlite_rows": sum(table_counts.values()),
            "source_register_records": source_count,
            "archived_dcf_model_records": dcf_model_count,
            "social_draft_files": len(draft_files),
            "superseded_editorial_files": sum(1 for p in (ROOT / "archive" / "superseded").rglob("*") if p.is_file()),
        },
        "database": {
            "file": "data/nike_research.sqlite",
            "source_of_truth": "data/*.csv",
            "schema": "data/schema.sql",
            "builder": "data/build_database.py",
            "sync_status": "CSV headers, column order, row order, values and blank strings match SQLite exactly",
            "sqlite_tables_and_rows": table_counts,
            "column_storage": "TEXT by design",
        },
        "fiscal_year_coverage": {
            "annual_financials": [r["fiscal_year"] for r in annual_rows],
            "revenue_bridge": "FY2024 to FY2026",
            "channel_revenue": "FY2024 to FY2026",
            "quarterly_metrics": "Q2 FY2027 (quarter ended 2026-11-30)",
            "converse_segment_results": ["FY2024", "FY2026", "Q2 FY2027", "H1 FY2027"],
            "management_framework": ["FY2027 outlook", "FY2031 framework"],
        },
        "row_counts_by_data_csv": data_counts,
        "valuation_status": {
            "DCF-01_output_usd_per_share": 38.53,
            "DCF-02_output_usd_per_share": 40.92,
            "status": "Archived_unvalidated; outputs are model iterations, not independent validated valuations",
            "sensitivity_file": "valuation/dcf_sensitivity_unvalidated.csv",
            "publication_use": "Internal audit trail only; do not present as fair value, range or target price",
        },
        "final_substack_manuscript": "content/substack_article.md",
        "draft_files": draft_files,
        "manifest_inventory_scope": "All deliverable repository files except repository_manifest.json itself; local/runtime/editor/temp artefacts ignored by repository hygiene rules are excluded.",
        "file_inventory": inventory,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="check the current manifest without writing it")
    args = parser.parse_args()
    expected = build_manifest()

    if args.check:
        if not MANIFEST.exists():
            print("FAIL: repository_manifest.json is missing.", file=sys.stderr)
            return 1
        try:
            actual = json.loads(MANIFEST.read_text(encoding="utf-8"))
        except Exception as exc:
            print(f"FAIL: repository_manifest.json is not valid JSON: {exc}", file=sys.stderr)
            return 1
        if actual != expected:
            old = {x.get("path"): x for x in actual.get("file_inventory", [])}
            new = {x.get("path"): x for x in expected.get("file_inventory", [])}
            changed = sorted(
                path for path in set(old) | set(new)
                if old.get(path) != new.get(path)
            )
            print("FAIL: repository_manifest.json is stale or its counts/metadata differ.", file=sys.stderr)
            if changed:
                print("Changed inventory entries:", file=sys.stderr)
                for path in changed:
                    print(f"  - {path}", file=sys.stderr)
            if actual.get("counts") != expected.get("counts"):
                print("  - top-level counts differ", file=sys.stderr)
            return 1
        print("PASS: repository_manifest.json matches current file inventory, hashes and counts.")
        return 0

    MANIFEST.write_text(json.dumps(expected, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(
        f"Updated repository_manifest.json: {expected['counts']['file_count_excluding_manifest']} files inventoried; "
        f"{expected['counts']['data_csv_rows_excluding_headers']} CSV rows; "
        f"{expected['counts']['sqlite_tables']} SQLite tables."
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
