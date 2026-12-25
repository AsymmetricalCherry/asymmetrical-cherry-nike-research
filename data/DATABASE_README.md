# SQLite database — reproducible build and sync status

`nike_research.sqlite` contains one table for each CSV dataset in this folder. The **CSV files are the source of truth**; the SQLite file is a query-friendly mirror.

## Verified sync status (25 December 2026)

- CSV datasets: **11**
- SQLite tables: **11**
- CSV data rows: **78** (header rows excluded)
- SQLite data rows: **78**
- All 11 CSV headers, column order, row order and cell values match their corresponding SQLite tables exactly.
- Empty CSV fields are stored as empty strings (`''`), not coerced to zero or SQL `NULL`.
- `PRAGMA integrity_check` returns `ok`.
- All columns are stored as `TEXT` intentionally. This preserves numeric formatting, units, empty values and qualitative management language. Cast to numeric types explicitly in analytical queries.

## Rebuild

From the repository root, run:

```bash
python data/build_database.py
```

The builder uses only the Python standard library and reads `data/*.csv` against `data/schema.sql`. It validates table/column alignment, reloads the database, runs SQLite integrity checks and compares every stored row back to the CSV source. The existing database is replaced only after a successful build.

## Tables and row counts

| Table | Rows |
|---|---:|
| `annual_financials` | 6 |
| `cash_flow_and_balance_sheet_fy2026` | 8 |
| `channel_revenue_fy2024_fy2026` | 2 |
| `converse_segment_results` | 7 |
| `franchise_concentration` | 1 |
| `key_calculations` | 12 |
| `management_framework_fy2031` | 9 |
| `q2_fy2027_metrics` | 18 |
| `revenue_bridge_fy2024_fy2026` | 7 |
| `selected_income_statement_inputs` | 6 |
| `share_price_endpoints` | 2 |
| **Total** | **78** |

`data/schema.sql` contains the table definitions. `data/build_database.py` is the reproducible loader. The database intentionally contains only the 11 CSV files in `data/`; source-register and DCF files live in their own folders and are not SQLite tables.

## Pull-request integrity check

The `.github/workflows/repository-integrity.yml` workflow rebuilds SQLite from the CSV source files, runs the repository validator, checks the manifest hashes/inventory, and fails if the rebuilt database differs from the committed database. This prevents a CSV edit from being merged while leaving the SQLite mirror or repository manifest stale.

Run the same checks locally from the repository root:

```bash
python data/build_database.py
python scripts/validate_repository.py
python scripts/refresh_manifest.py --check
```

After an intentional data or repository edit, refresh and commit the generated artefacts before opening a pull request:

```bash
python data/build_database.py
python scripts/validate_repository.py
python scripts/refresh_manifest.py
```
