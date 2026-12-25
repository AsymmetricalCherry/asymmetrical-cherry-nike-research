#!/usr/bin/env python3
"""Rebuild data/nike_research.sqlite from the 11 curated CSV files.

Uses only the Python standard library. Run from any working directory:
    python data/build_database.py
"""
from __future__ import annotations

import csv
import os
import sqlite3
import tempfile
from pathlib import Path

DATA_DIR = Path(__file__).resolve().parent
SCHEMA_PATH = DATA_DIR / "schema.sql"
DB_PATH = DATA_DIR / "nike_research.sqlite"


def main() -> None:
    csv_paths = sorted(DATA_DIR.glob("*.csv"))
    if not csv_paths:
        raise SystemExit("No CSV datasets found in data/.")

    tmp_handle = tempfile.NamedTemporaryFile(prefix="nike_research_", suffix=".sqlite", dir=DATA_DIR, delete=False)
    tmp_path = Path(tmp_handle.name)
    tmp_handle.close()

    try:
        conn = sqlite3.connect(tmp_path)
        try:
            conn.executescript(SCHEMA_PATH.read_text(encoding="utf-8"))
            tables = {row[0] for row in conn.execute("SELECT name FROM sqlite_master WHERE type='table'")}
            expected_tables = {p.stem for p in csv_paths}
            if tables != expected_tables:
                raise RuntimeError(f"Schema/CSV table mismatch. Schema={sorted(tables)}, CSV={sorted(expected_tables)}")

            total_rows = 0
            for csv_path in csv_paths:
                table = csv_path.stem
                with csv_path.open("r", encoding="utf-8-sig", newline="") as handle:
                    reader = csv.DictReader(handle)
                    headers = reader.fieldnames
                    if not headers or len(headers) != len(set(headers)):
                        raise RuntimeError(f"Missing or duplicate CSV headers: {csv_path.name}")
                    db_headers = [row[1] for row in conn.execute(f'PRAGMA table_info("{table}")')]
                    if headers != db_headers:
                        raise RuntimeError(f"Column mismatch for {table}: CSV={headers}, DB={db_headers}")
                    placeholders = ",".join("?" for _ in headers)
                    quoted_cols = ",".join('"' + h.replace('"', '""') + '"' for h in headers)
                    insert_sql = f'INSERT INTO "{table}" ({quoted_cols}) VALUES ({placeholders})'
                    batch = []
                    for row in reader:
                        if None in row:
                            raise RuntimeError(f"Row has more fields than the header in {csv_path.name}")
                        batch.append(tuple(row[h] if row[h] is not None else "" for h in headers))
                    conn.executemany(insert_sql, batch)
                    total_rows += len(batch)

            conn.commit()
            check = conn.execute("PRAGMA integrity_check").fetchone()[0]
            if check != "ok":
                raise RuntimeError(f"SQLite integrity check failed: {check}")

            # Exact in-database check against each source CSV, including order and empty strings.
            for csv_path in csv_paths:
                table = csv_path.stem
                with csv_path.open("r", encoding="utf-8-sig", newline="") as handle:
                    reader = csv.reader(handle)
                    headers = next(reader)
                    csv_rows = [tuple(row) for row in reader]
                db_rows = [tuple(row) for row in conn.execute(f'SELECT * FROM "{table}"')]
                if csv_rows != db_rows:
                    raise RuntimeError(f"Row/value mismatch after loading {table}")
                if len(headers) != len([x[1] for x in conn.execute(f'PRAGMA table_info("{table}")')]):
                    raise RuntimeError(f"Schema width mismatch after loading {table}")
        finally:
            conn.close()

        os.replace(tmp_path, DB_PATH)
        print(f"Built {DB_PATH.name}: {len(csv_paths)} tables, {total_rows} rows.")
        print("CSV columns, row order, values and blank strings match the database.")
    except Exception:
        if tmp_path.exists():
            tmp_path.unlink()
        raise


if __name__ == "__main__":
    main()
