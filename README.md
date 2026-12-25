# Asymmetrical Cherry — Nike Research Dataset

**Research cut-off:** 25 December 2026  
**Company:** NIKE, Inc. (NYSE: NKE)  
**Reporting currency:** US dollars  
**Repository status:** Final Substack manuscript included in `content/`; social copy remains draft; DCF outputs are unvalidated.

> **Valuation warning — do not use the archived DCF outputs as fair value or price targets.** The $38.53 and $40.92 per-share figures are unvalidated historical model iterations, not approved valuations and not independent valuation methods. This repository does not publish a Nike fair-value estimate or an investment recommendation.
>
> This is a research archive, not investment advice or a recommendation to buy, hold, or sell securities. It separates company-reported data, Asymmetrical Cherry calculations, management statements/targets, external market data and unvalidated model outputs.

## Start here

1. `docs/methodology.md` — evidence hierarchy, calculation conventions and limitations.
2. `docs/data_dictionary.md` — dataset coverage, field units and classification labels.
3. `sources/source_register.csv` — all 13 source records, mapped to the numbered references in the final Substack manuscript, with link-check dates/statuses and a distinction between structured-data and narrative-only sources.
4. `data/` — 11 CSV datasets (78 data rows) and a matching SQLite mirror.
5. `valuation/` — retained model-review records and sensitivity diagnostics for audit transparency only. **Every file in this folder is unvalidated and must not be used publicly as a fair-value estimate, range or price target.**
6. `content/substack_article.md` — final Substack manuscript supplied for publication, with numbered sources and a transparent methodology section. It is a manuscript, not a claim that the Substack post is live.
7. `docs/fact_check_and_calculation_log.md` — numerical checks and claim boundaries for the final manuscript.
8. `drafts/` — working Instagram and X copy only; neither is approved or published.
9. `archive/superseded/` — previous Substack working draft retained only for editorial traceability.
10. `docs/source_verification_2026-12-25.md` — dated link/freshness review and source-specific limits.
11. `docs/repository_audit.md` — what was checked and what was fixed in the repository audit.
12. `repository_manifest.json` — file sizes, SHA-256 hashes, dataset row counts, database status and fiscal-year coverage. The manifest excludes its own hash and local/runtime/editor/temp artefacts ignored by repository hygiene rules.

## Data inventory

All 11 `data/*.csv` datasets are mirrored 1:1 in `data/nike_research.sqlite`. The builder and validator use only the Python standard library.

| File | Rows | Contents | Classification / caveat |
|---|---:|---|---|
| `data/annual_financials.csv` | 6 | FY2021–FY2026 revenue and net income | Company-reported |
| `data/selected_income_statement_inputs.csv` | 6 | Selected gross profit, S&A and derived subtotal inputs | Company-reported / calculated; derived subtotal is not Nike-defined EBIT |
| `data/revenue_bridge_fy2024_fy2026.csv` | 7 | Regional/business revenue bridge, including total | Reported values; changes calculated; not causal attribution |
| `data/channel_revenue_fy2024_fy2026.csv` | 2 | NIKE Direct and wholesale revenue | Reported values; changes calculated |
| `data/q2_fy2027_metrics.csv` | 18 | Q2 FY2027 consolidated, regional, channel and category data | Company-reported or management commentary, explicitly labelled |
| `data/converse_segment_results.csv` | 7 | Converse revenue and segment EBIT | Company-reported; EBIT is not cash flow |
| `data/franchise_concentration.csv` | 1 | Four franchise revenue estimate | Management estimate, not a separate audited segment |
| `data/management_framework_fy2031.csv` | 9 | FY2027 outlook and FY2031 framework | Management targets/outlook, not achieved results |
| `data/cash_flow_and_balance_sheet_fy2026.csv` | 8 | CFO, capex, FCF, cash, debt, leases and dividends | Company-reported / calculated; CFO less capex is not DCF FCFF |
| `data/share_price_endpoints.csv` | 2 | Historical peak and latest close used in drawdown | External market data; endpoints only, no daily price series |
| `data/key_calculations.csv` | 12 | Drawdown, declines, bridge contributions, FCF and scenario arithmetic | Asymmetrical Cherry calculations |
| **Total** | **78** | **11 CSV datasets** | |

## SQLite: rebuild and verify

From the repository root:

```bash
python data/build_database.py
python scripts/validate_repository.py
python scripts/refresh_manifest.py
```

- `data/schema.sql` defines 11 tables using `TEXT` columns intentionally, preserving empty strings, units, number formatting and qualitative fields.
- `data/build_database.py` rebuilds SQLite from the CSV source files and checks row-level equality before replacing the existing database.
- `scripts/validate_repository.py` checks CSV/SQLite parity, source-ID coverage, duplicate keys and selected arithmetic reconciliations.
- `scripts/refresh_manifest.py` refreshes the file inventory, sizes and SHA-256 hashes after an intentional repository edit. Use `python scripts/refresh_manifest.py --check` in CI to fail if the checked-in manifest is stale.

The latest audited state has **11 tables and 78 rows**, matching all 11 CSV files exactly, including column order, row order, values and empty strings. See `data/DATABASE_README.md` for the table-by-table counts.

## Valuation status — internal archive only

The DCF files remain in `valuation/` deliberately so readers can inspect the model history, recorded assumptions and reasons the work was not approved. Their folder location does not imply that the outputs are ready for external valuation use. No standalone fair-value range is published.

Two per-share outputs were recorded in prior written model iterations: **$38.53** (simplified FCFF proxy) and **$40.92** (later explicit FCFF build). They are not two independent, validated valuation methods. The later build still had unresolved cash-flow reconciliation and forecast issues, and no completed auditable workbook was established in the reviewed research files. They are preserved for version control and transparency only. Do not present either as a current intrinsic value, “best price”, price target, or investment recommendation.

`valuation/dcf_sensitivity_unvalidated.csv` is an archived diagnostic from DCF-02, not a validated fair-value range. Its central cell is $40.91/share, while the separate model summary recorded $40.92/share; the $0.01 version/rounding difference is preserved rather than silently overwritten. Read `valuation/DCF_model_review.md` before using any valuation-related file.

## Source register mapping

The source register contains 13 entries and maps them to numbered references in the final Substack manuscript. It includes link-check dates and statuses. S7 (leadership announcements), S11 (Reuters China context), S12 (Reuters Q2 context) and S13 (adidas annual report comparison) are narrative-only sources and are not expected to appear in numeric data rows. The remaining nine source IDs are referenced by structured CSV data. Link checks confirm that pages resolved on the check date; they do not mean every statement on those pages has been independently audited.

## Data and editorial policy

- Blank fields mean the value was not included in the reviewed research; blanks are not zero.
- Figures are not silently interpolated. No synthetic daily share-price series is included.
- Management targets and expectations are not actual results.
- Derived metrics are identified as calculated, with formulas in `docs/methodology.md` and `data/key_calculations.csv`.
- Revenue bridges are arithmetic reconciliations, not causal attribution.
- Segment EBIT is not segment cash flow.
- Share-price drawdown excludes dividends and is not total shareholder return.
- The final Substack manuscript is in `content/`; Instagram and X working copy remains under `drafts/social/`. A previous Substack working draft is retained under `archive/superseded/`. No rendered carousel images are included.
- Company filings and external articles remain the intellectual property of their respective publishers. This repository stores selected numeric extracts and citations, not copies of source documents.

## Suggested GitHub repository description

`Nike company research: financial datasets, revenue bridges, strategy disclosures, calculation log and DCF model audit by Asymmetrical Cherry.`

## Suggested topics

`nike`, `financial-analysis`, `equity-research`, `business-strategy`, `dcf`, `financial-modeling`, `asymmetrical-cherry`
