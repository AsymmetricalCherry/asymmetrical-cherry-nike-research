# Repository Audit — 25 December 2026

## Result

**PASS for internal data consistency, repository reproducibility and source-link resolution, with documented editorial and valuation limitations.** The source CSV/SQLite data layer is consistent and reproducible. Editorial drafts and unvalidated valuation outputs are clearly segregated and labelled. The audit is not an independent assurance opinion on Nike's disclosures or external market-data providers.

## Pass/fail checklist

| Check | Result | Finding / action |
|---|---|---|
| CSV ↔ SQLite table mapping | PASS | 11 CSV datasets map to 11 SQLite tables. All headers, column order, row order, values and empty strings match. |
| Database row counts | PASS | 78 CSV data rows and 78 SQLite rows. SQLite `integrity_check` returns `ok`. |
| Deterministic database rebuild | PASS | Re-running `python data/build_database.py` from the repository produces the same SQLite SHA-256 hash. |
| FY2031 formula strings | PASS | The actual CSV contains `(46.398*0.93)+5` → 48.150 and `(46.398*0.91)+5` → 47.222. The `+547.222` / `+548.150` strings in the earlier preview were extraction/concatenation artefacts, not stored data. The validator now locks both formulas and results. |
| Duplicate rows / keys | PASS | No exact duplicate CSV rows or duplicate records under the dataset's documented natural-key fields were found. Repeated metric labels occur only where scope/region differs. |
| Source-register coverage | PASS | 13 unique source IDs retained. All 13 source links were rechecked on 25 December 2026; source register records the check date and status. S7, S11, S12 and S13 are narrative-only; the other nine IDs are referenced in structured CSV data. |
| Q2 FY2027 data freshness | PASS | Official NIKE Q2 FY2027 release dated 17 December 2026 was reopened and checked against the values used in the Q2 dataset. Quarter ended 30 November 2026. |
| Q2 management remarks labelling | FIXED | S6 and article note 12 now call the NIKE page “prepared remarks”, not an official transcript. NIKE's page says it is not an official transcript and excludes Q&A. |
| Share-price endpoint | PASS | Macrotrends, Yahoo Finance and StockAnalysis were rechecked for the 24 December 2026 $33.29 close; Macrotrends also displays the $177.51 closing high on 5 November 2021. Price-only drawdown rounds to 81.2%. |
| CEO announcement link | FIXED | Elliott Hill newsroom URL updated to the current canonical NIKE URL and resolved. |
| Reuters Q2 headline | FIXED | S12 source-register title updated to match the current Reuters headline and live page. |
| Unvalidated valuation files | PASS | DCF files remain in `valuation/` intentionally as an audit trail. README top-of-file warning and DCF review state prominently that no output is approved for public fair-value, range or target-price use. |
| Manifest and inventory | PASS | Manifest contains byte sizes, SHA-256 hashes, dataset row counts, table counts and fiscal-year coverage. New `--check` mode verifies it without writing. |
| CI drift guard | ADDED | GitHub Actions workflow rebuilds the DB, runs data/formula/source checks, verifies the manifest and fails if the committed SQLite database was stale. |
| `.gitignore` | PASS | Common OS, Python, IDE, local-secret, temp and SQLite journal exclusions are present. CSV, Markdown, SQL, Python source, workflow YAML, and research SQLite remain trackable. |
| Local paths / secrets / personal notes | PASS WITH LIMITATION | Repository text/CSV/JSON/SQL/Python scan found no absolute local paths, API-key/password patterns, private-key blocks or obvious TODO/FIXME placeholders. This pattern scan is not a guarantee against every possible secret. |

## Exact files modified or added in this follow-up

**Modified**
- `README.md` — warning moved above the fold; explicit internal-only DCF file rationale; source-check log linked.
- `sources/source_register.csv` — source links/titles checked, S6 corrected to prepared remarks, S7 canonical URL corrected, S12 title corrected; added link-check date and status.
- `archive/superseded/substack_article_previously_reviewed_draft.md` — prior working article retained for traceability. The final manuscript is in `content/substack_article.md`.
- `valuation/DCF_model_review.md` — prominent internal-audit-only warning.
- `docs/data_dictionary.md` — source-register link-check fields and S6 limitation documented.
- `scripts/validate_repository.py` — exact FY2031 formula/result checks and source-check metadata validation.
- `scripts/refresh_manifest.py` — added non-writing `--check` mode and exclusions for ignored local/runtime artefacts.
- `data/DATABASE_README.md` — CI and local verification instructions.
- `repository_manifest.json` — refreshed file inventory and hashes.

**Added**
- `.github/workflows/repository-integrity.yml` — CI drift guard.
- `docs/source_verification_2026-12-25.md` — dated source link/freshness review.

## Remaining limitations

1. Link verification means each page resolved to the expected publisher/document on the check date. It does not mean every sentence in the article has been independently audited. See `docs/source_verification_2026-12-25.md`.
2. The DCF outputs remain unvalidated. There is no completed auditable workbook in this archive, and neither per-share output is approved for public valuation use.
3. Editorial copy remains draft material. The Instagram carousel artwork itself is not included in this repository.
4. GitHub Actions has been configured but has not run on GitHub yet because the repository has not been pushed. The equivalent workflow commands were executed locally.


## Final manuscript integration — 25 December 2026

The user-supplied final Substack manuscript is maintained at `content/substack_article.md`. The previous Substack working draft was moved to `archive/superseded/` and is not the authoritative article. The final manuscript now has eight numbered source notes, including S13 for adidas Annual Report 2025, and a dedicated “Methodology: Facts, calculations and our interpretation” section. Instagram and X copy remain unapproved drafts.
