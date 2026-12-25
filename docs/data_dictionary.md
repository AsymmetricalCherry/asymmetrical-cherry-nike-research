# Data Dictionary

All CSV files are UTF-8 with a header row. Numeric decimal values use a dot. Empty cells mean “not provided in the reviewed research”, not zero. The 11 CSV files in `data/` contain 78 data rows in total and are the source of truth for the SQLite mirror.

## Classification labels used in the structured data

- `company_reported`: value disclosed by Nike in a filing or earnings release.
- `company_reported_and_calculated`: reported input(s) with a derived change or subtotal.
- `management_statement`: management commentary; not an independently verified market fact.
- `management_target`, `management_outlook`, `management_estimate`: company management goals, outlook or estimates; not achieved results.
- `external_market_data`: price observations from named market-data sources.
- `calculated`: arithmetic performed by Asymmetrical Cherry using referenced inputs.
- DCF sensitivity rows use a separate `status=unvalidated` field. DCF register rows use `status=Archived_unvalidated`; these are not approved valuations.

## Units and conventions

- Monetary values in the structured datasets are in US dollars, billions (`USD_bn`), unless the field name explicitly states otherwise.
- `value_unit=percent` stores a percentage value. In `q2_fy2027_metrics.csv`, the gross-margin row's `yoy_change_pct=0.2` means a 0.2 percentage-point increase (20 basis points), not 0.2% relative growth.
- `value_unit=qualitative` stores a text description such as “Flat” or “Target”.
- `wacc` and `terminal_growth` in `valuation/dcf_sensitivity_unvalidated.csv` are decimals (0.085 = 8.5%).
- SQLite columns are intentionally `TEXT`. Preserve source values as text, and cast explicitly when analysing.

## Dataset coverage

| File | Rows | Coverage / primary key concept |
|---|---:|---|
| `annual_financials.csv` | 6 | FY2021–FY2026; one row per fiscal year; fiscal year ends 31 May. Revenue and net income in USD billions. |
| `selected_income_statement_inputs.csv` | 6 | FY2021–FY2026 selected line items. Derived gross-profit-less-S&A subtotal is not Nike-defined EBIT. |
| `revenue_bridge_fy2024_fy2026.csv` | 7 | FY2024 to FY2026 by geography/business, including total; `change_usd_bn` = FY2026 less FY2024. |
| `channel_revenue_fy2024_fy2026.csv` | 2 | NIKE Direct and wholesale, FY2024 to FY2026. Percentage change is calculated from FY2024. |
| `q2_fy2027_metrics.csv` | 18 | Quarter ended 30 November 2026; consolidated, category, regional and channel values. Greater China reported decline (-29%) differs from currency-neutral management commentary (-32%). |
| `converse_segment_results.csv` | 7 | FY2024, FY2026, Q2 FY2027 and H1 FY2027 revenue/segment EBIT. Segment EBIT is not cash flow. |
| `franchise_concentration.csv` | 1 | Combined management estimate for four franchises, not separate shoe-level line items. |
| `management_framework_fy2031.csv` | 9 | FY2027 outlook, FY2031 management framework, and Converse targets. Targets are not actual results. |
| `cash_flow_and_balance_sheet_fy2026.csv` | 8 | FY2026 CFO, capex, CFO-less-capex FCF, cash, debt, net financial cash, lease liabilities and dividends. CFO less capex is not DCF FCFF. |
| `share_price_endpoints.csv` | 2 | $177.51 split-adjusted closing peak on 5 Nov 2021 and $33.29 close on 24 Dec 2026. Only endpoints; not a complete price history. |
| `key_calculations.csv` | 12 | Drawdown, growth/decline rates, revenue bridge contribution, simple FCF and illustrative FY2031 scenario calculations. |

## Provenance and source IDs

`source_ids` point to `sources/source_register.csv`. That register contains 13 sources and maps each source to its numbered citation(s) in the final Substack manuscript. It includes `link_checked_on` and `link_check_status` columns documenting the most recent link-resolution review; a resolved link is not, by itself, a claim-level audit. S6 is specifically NIKE's prepared earnings-call remarks page, not an official transcript; it excludes Q&A. S7 (leadership announcements), S11 (Reuters China context), S12 (Reuters Q2 context) and S13 (adidas Annual Report 2025 comparison) are editorial/narrative sources and are intentionally not attached to numeric CSV rows. Their absence from the structured tables is not a missing-source error.

## Additional files

- `valuation/dcf_model_register.csv` records two historic FCFF iterations and their known issues.
- `valuation/dcf_sensitivity_unvalidated.csv` contains nine unvalidated sensitivity outputs from DCF-02. Do not present the values as a validated fair-value range.
- The final Substack manuscript is stored at `content/substack_article.md`. Instagram and X copy remains draft material under `drafts/social/`. The earlier Substack working draft is retained under `archive/superseded/`.
