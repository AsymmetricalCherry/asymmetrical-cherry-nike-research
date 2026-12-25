#!/usr/bin/env python3
"""Validate CSV/SQLite parity, source coverage and selected reconciliations."""
from __future__ import annotations
import csv
import math
import re
import sqlite3
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data"
DB = DATA / "nike_research.sqlite"
SOURCE_REGISTER = ROOT / "sources" / "source_register.csv"


def read_csv(path: Path):
    with path.open("r", encoding="utf-8-sig", newline="") as handle:
        reader = csv.DictReader(handle)
        if not reader.fieldnames or len(reader.fieldnames) != len(set(reader.fieldnames)):
            raise AssertionError(f"Missing/duplicate headers: {path.relative_to(ROOT)}")
        return reader.fieldnames, list(reader)


def close(a, b, tol=0.0001):
    return math.isclose(float(a), float(b), rel_tol=0, abs_tol=tol)


def main() -> None:
    csv_paths = sorted(DATA.glob("*.csv"))
    assert len(csv_paths) == 11, f"Expected 11 data CSVs, found {len(csv_paths)}"

    conn = sqlite3.connect(DB)
    try:
        assert conn.execute("PRAGMA integrity_check").fetchone()[0] == "ok"
        tables = {r[0] for r in conn.execute("SELECT name FROM sqlite_master WHERE type='table'")}
        assert tables == {p.stem for p in csv_paths}, f"Table mismatch: {tables}"

        total_rows = 0
        source_ids_used = set()
        key_fields = {
            "annual_financials": ["fiscal_year"],
            "cash_flow_and_balance_sheet_fy2026": ["fiscal_year", "metric"],
            "channel_revenue_fy2024_fy2026": ["channel"],
            "converse_segment_results": ["period", "segment", "metric"],
            "franchise_concentration": ["combined_group"],
            "key_calculations": ["calculation"],
            "management_framework_fy2031": ["period", "metric", "scope"],
            "q2_fy2027_metrics": ["period", "metric", "geography_or_channel"],
            "revenue_bridge_fy2024_fy2026": ["business_region"],
            "selected_income_statement_inputs": ["fiscal_year"],
            "share_price_endpoints": ["security", "observation"],
        }

        for path in csv_paths:
            table = path.stem
            headers, rows = read_csv(path)
            db_headers = [r[1] for r in conn.execute(f'PRAGMA table_info("{table}")')]
            assert headers == db_headers, f"Column/order mismatch: {table}"
            csv_rows = [tuple(row[h] if row[h] is not None else "" for h in headers) for row in rows]
            db_rows = [tuple(row) for row in conn.execute(f'SELECT * FROM "{table}"')]
            assert csv_rows == db_rows, f"CSV/SQLite values/order mismatch: {table}"
            total_rows += len(rows)

            exact_duplicates = [row for row, n in Counter(csv_rows).items() if n > 1]
            assert not exact_duplicates, f"Exact duplicate rows in {table}: {exact_duplicates[:2]}"

            keys = key_fields[table]
            key_rows = [tuple(row[k] for k in keys) for row in rows]
            duplicate_keys = [key for key, n in Counter(key_rows).items() if n > 1]
            assert not duplicate_keys, f"Duplicate natural keys in {table}: {duplicate_keys[:2]}"

            for row in rows:
                raw_ids = row.get("source_ids", "") or ""
                source_ids_used.update(re.findall(r"(?<![A-Za-z0-9])S\d+(?![A-Za-z0-9])", raw_ids))

        assert total_rows == 78, f"Expected 78 data rows, found {total_rows}"

        with SOURCE_REGISTER.open("r", encoding="utf-8-sig", newline="") as handle:
            source_rows = list(csv.DictReader(handle))
        source_map = {row["source_id"]: row for row in source_rows}
        assert len(source_map) == 13, f"Expected 13 unique source IDs, found {len(source_map)}"
        assert source_ids_used <= set(source_map), f"Unregistered source IDs: {source_ids_used - set(source_map)}"
        marked_structured = {sid for sid, row in source_map.items() if row["structured_data_usage"] == "referenced in structured CSV data"}
        assert source_ids_used == marked_structured, f"Source usage mismatch. CSV refs={source_ids_used}; marked structured={marked_structured}"
        assert all(row.get("article_reference_numbers") for row in source_rows), "Missing article citation mapping"
        expected_article_refs = {
            "S1": "2", "S2": "4", "S3": "4", "S4": "3", "S5": "6", "S6": "6",
            "S7": "8", "S8": "1", "S9": "1", "S10": "1", "S11": "5", "S12": "6", "S13": "7"
        }
        assert {row["source_id"]: row["article_reference_numbers"] for row in source_rows} == expected_article_refs, "Article/source citation map mismatch"

        # Reconcile the geography/business bridge to its consolidated TOTAL row.
        _, bridge = read_csv(DATA / "revenue_bridge_fy2024_fy2026.csv")
        total = next(r for r in bridge if r["business_region"] == "TOTAL")
        components = [r for r in bridge if r["business_region"] != "TOTAL"]
        for col in ["fy2024_revenue_usd_bn", "fy2026_revenue_usd_bn", "change_usd_bn"]:
            assert close(sum(float(r[col]) for r in components), total[col]), f"Revenue bridge fails reconciliation for {col}"

        # Reconcile the share-price drawdown and CFO-less-capex calculation.
        _, price_rows = read_csv(DATA / "share_price_endpoints.csv")
        peak = float(next(r["price_usd"] for r in price_rows if "peak" in r["observation"].lower()))
        trough = float(next(r["price_usd"] for r in price_rows if r["observation"].lower() == "closing price"))
        drawdown = (1 - trough / peak) * 100
        _, calculations = read_csv(DATA / "key_calculations.csv")
        calc_drawdown = next(r for r in calculations if r["calculation"] == "Share-price drawdown")
        assert close(drawdown, calc_drawdown["result"], tol=0.06), "Share-price drawdown calculation mismatch"
        assert calc_drawdown["result_unit"] == "percent"

        _, cash_rows = read_csv(DATA / "cash_flow_and_balance_sheet_fy2026.csv")
        cash = {r["metric"]: r["value"] for r in cash_rows}
        assert close(float(cash["Cash provided by operations"]) - float(cash["Capital expenditures"]), cash["Free cash flow (CFO less capex)"])

        # Lock the two explicitly illustrative FY2031 arithmetic formulas and outputs.
        calc_map = {row["calculation"]: row for row in calculations}
        scenario_checks = {
            "FY2031 illustrative revenue (7% FY2027 decline)": ("(46.398*0.93)+5", 48.150),
            "FY2031 illustrative revenue (9% FY2027 decline)": ("(46.398*0.91)+5", 47.222),
        }
        for name, (formula, expected) in scenario_checks.items():
            row = calc_map[name]
            assert row["formula"] == formula, f"Unexpected formula for {name}: {row['formula']}"
            assert close(row["result"], expected, tol=0.001), f"Unexpected result for {name}: {row['result']}"

        # Link-check metadata must exist, and S6 must not be mislabelled as an official transcript.
        with SOURCE_REGISTER.open("r", encoding="utf-8-sig", newline="") as handle:
            source_rows_checked = list(csv.DictReader(handle))
        assert all(row.get("link_checked_on") == "2026-12-25" for row in source_rows_checked), "Missing/stale source link-check date"
        assert all(row.get("link_check_status") in {"verified", "partial", "not checked"} for row in source_rows_checked), "Invalid source link-check status"
        s6 = next(row for row in source_rows_checked if row["source_id"] == "S6")
        assert "prepared remarks" in s6["source_name"].lower(), "S6 must be labelled prepared remarks, not transcript"
        assert "not an official transcript" in s6["notes"].lower(), "S6 transcript limitation missing"

        # Ensure the canonical article drawdown does not retain the superseded 81.4% figure.
        article = (ROOT / "content" / "substack_article.md").read_text(encoding="utf-8")
        fact_check = (ROOT / "docs" / "fact_check_and_calculation_log.md").read_text(encoding="utf-8")
        assert "81.4%" not in article and "81.4%" not in fact_check, "Superseded 81.4% drawdown remains in article/fact-check"
        assert "81.2%" in article and "81.2%" in fact_check, "Canonical 81.2% drawdown missing"
        assert "Methodology: Facts, calculations and our interpretation" in article, "Final article methodology section missing"
        assert "Read the full investigation" not in article, "Substack CTA should not appear in the long-form manuscript"
        s13 = next(row for row in source_rows if row["source_id"] == "S13")
        assert "adidas annual report" in s13["source_name"].lower() and s13["article_reference_numbers"] == "7", "adidas source mapping missing"
        assert "China footwear unit sales fell 14%" not in (ROOT / "drafts" / "social" / "x_thread_draft.md").read_text(encoding="utf-8")
        assert "China footwear units fell 14%" not in (ROOT / "drafts" / "social" / "instagram_carousel_copy_draft.md").read_text(encoding="utf-8")

        print("PASS: SQLite integrity check")
        print("PASS: all 11 CSV files match 11 SQLite tables (headers, order, values, blank cells)")
        print("PASS: 78 data rows across the structured datasets")
        print("PASS: no exact duplicate rows or duplicate natural keys")
        print("PASS: all structured source IDs are registered and consistently classified")
        print("PASS: final Substack manuscript, methodology and eight-note source map")
        print("PASS: source register maps all 13 records to the final article")
        print("PASS: revenue bridge, share-price drawdown and CFO-less-capex arithmetic")
        print("PASS: FY2031 formula strings and illustrative outputs")
        print("PASS: source link-check metadata and S6 prepared-remarks classification")
        print("PASS: superseded 81.4% wording and unsupported China unit-sales claim removed")
    finally:
        conn.close()


if __name__ == "__main__":
    main()
