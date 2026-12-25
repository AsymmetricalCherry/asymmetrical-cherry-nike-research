-- SQLite schema for the curated CSV datasets.
-- All columns are TEXT intentionally to preserve source formatting, empty strings and qualitative values.
-- Rebuild with: python data/build_database.py

CREATE TABLE "annual_financials" (
    "fiscal_year" TEXT,
    "fiscal_year_end" TEXT,
    "revenue_usd_bn" TEXT,
    "net_income_usd_bn" TEXT,
    "source_ids" TEXT,
    "classification" TEXT,
    "notes" TEXT
);

CREATE TABLE "cash_flow_and_balance_sheet_fy2026" (
    "fiscal_year" TEXT,
    "metric" TEXT,
    "value" TEXT,
    "value_unit" TEXT,
    "source_ids" TEXT,
    "classification" TEXT,
    "formula_or_notes" TEXT
);

CREATE TABLE "channel_revenue_fy2024_fy2026" (
    "channel" TEXT,
    "fy2024_revenue_usd_bn" TEXT,
    "fy2026_revenue_usd_bn" TEXT,
    "change_usd_bn" TEXT,
    "change_pct" TEXT,
    "source_ids" TEXT,
    "classification" TEXT,
    "notes" TEXT
);

CREATE TABLE "converse_segment_results" (
    "period" TEXT,
    "segment" TEXT,
    "metric" TEXT,
    "value" TEXT,
    "value_unit" TEXT,
    "source_ids" TEXT,
    "classification" TEXT,
    "notes" TEXT
);

CREATE TABLE "franchise_concentration" (
    "franchise" TEXT,
    "combined_group" TEXT,
    "fy2024_peak_revenue_usd_bn" TEXT,
    "fy2027_expected_revenue_usd_bn" TEXT,
    "change_usd_bn" TEXT,
    "source_ids" TEXT,
    "classification" TEXT,
    "notes" TEXT
);

CREATE TABLE "key_calculations" (
    "calculation" TEXT,
    "formula" TEXT,
    "result" TEXT,
    "result_unit" TEXT,
    "period" TEXT,
    "source_ids" TEXT,
    "classification" TEXT,
    "caveat" TEXT
);

CREATE TABLE "management_framework_fy2031" (
    "period" TEXT,
    "metric" TEXT,
    "value" TEXT,
    "value_unit" TEXT,
    "scope" TEXT,
    "source_ids" TEXT,
    "classification" TEXT,
    "notes" TEXT
);

CREATE TABLE "q2_fy2027_metrics" (
    "period" TEXT,
    "metric" TEXT,
    "geography_or_channel" TEXT,
    "value" TEXT,
    "value_unit" TEXT,
    "yoy_change_pct" TEXT,
    "source_ids" TEXT,
    "classification" TEXT,
    "notes" TEXT
);

CREATE TABLE "revenue_bridge_fy2024_fy2026" (
    "business_region" TEXT,
    "fy2024_revenue_usd_bn" TEXT,
    "fy2026_revenue_usd_bn" TEXT,
    "change_usd_bn" TEXT,
    "source_ids" TEXT,
    "classification" TEXT,
    "notes" TEXT
);

CREATE TABLE "selected_income_statement_inputs" (
    "fiscal_year" TEXT,
    "revenue_usd_bn" TEXT,
    "gross_profit_usd_bn" TEXT,
    "selling_admin_expense_usd_bn" TEXT,
    "derived_gross_profit_less_sga_usd_bn" TEXT,
    "net_income_usd_bn" TEXT,
    "gross_margin_pct" TEXT,
    "source_ids" TEXT,
    "classification" TEXT,
    "notes" TEXT
);

CREATE TABLE "share_price_endpoints" (
    "security" TEXT,
    "observation" TEXT,
    "price_usd" TEXT,
    "observation_date" TEXT,
    "source_ids" TEXT,
    "classification" TEXT,
    "notes" TEXT
);
