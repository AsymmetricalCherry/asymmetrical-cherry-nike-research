# Methodology and Definitions

## Research scope

This pack supports the Nike investigation using information compiled and checked through 25 December 2026. Nike fiscal years end on 31 May. Monetary amounts are US dollars. The structured CSV datasets use USD billions (`USD_bn`) for monetary values; percentages and qualitative values carry their own unit labels. No USD-million-denominated dataset is included in this pack.

## Evidence hierarchy

1. Nike Forms 10-K and official quarterly earnings releases for reported financial results.
2. Nike Investor Day presentation/transcript and earnings-call transcript for management targets, plans and explanations. These are labelled as management statements, not independently verified outcomes.
3. Independent reporting for market context where company filings do not disclose the relevant market fact.
4. External market-price history for share-price endpoints.
5. Asymmetrical Cherry calculations, explicitly labelled as derived.

## Definitions and formulas

### Share-price drawdown

`1 - (ending_price / peak_price)`

The calculation uses the $177.51 split-adjusted closing high on 5 November 2021 and the $33.29 close on 24 December 2026. Result: approximately 81.2%. It is price-only, excludes dividends, and is not total shareholder return. The dataset stores only those two endpoints; it does not claim to contain a complete daily price history.

### Revenue change

`(ending_period_revenue / starting_period_revenue) - 1`

FY2024 to FY2026 consolidated revenue change is approximately -9.7%.

### Revenue bridge

For each region/business: `FY2026 revenue - FY2024 revenue`. The line items reconcile to the consolidated change of -$4.964bn. The bridge shows where the arithmetic decline sits; it does not prove why sales changed.

Greater China and Converse together account for 52.5% of the net consolidated decline in this bridge. This is a contribution calculation, not a causal attribution.

### Derived operating subtotal

Where explicitly shown, `gross profit - total selling and administrative expense`. This is a derived subtotal for analytical comparison. It is not presented as Nike's separately defined EBIT or as a replacement for GAAP operating income.

### Free cash flow

For the FY2026 summary in this pack: `cash provided by operations - capital expenditures` = `$2.868bn - $0.684bn = $2.184bn`. This is the simple CFO-less-capex definition used here. Do not confuse it with levered/unlevered FCFF in a DCF.

### FY2031 illustrative revenue arithmetic

Nike described FY2027 revenue outlook as a high-single-digit decline and set a FY2031 framework of approximately $5bn incremental revenue relative to FY2027. The article's arithmetic uses 7% and 9% as **illustrative interpretations**, not company-published bounds:

- FY2027 at -7%: `$46.398bn × 0.93 = $43.150bn`; plus $5bn = `$48.150bn`.
- FY2027 at -9%: `$46.398bn × 0.91 = $42.222bn`; plus $5bn = `$47.222bn`.

The resulting $47.2bn–$48.2bn is an Asymmetrical Cherry scenario, not Nike guidance. Nike management said the published framework is not its ambition and that it intends to do better.

## DCF treatment

The DCF work is retained as model-version history, not a current investment valuation. Two written outputs were found: $38.53/share for an earlier simplified FCFF proxy and $40.92/share for a later explicit FCFF build. The models were not established as two independent, fully auditable valuation methods.

The simplified version used an FCFF proxy conversion assumption of 72.2%, WACC of 8.5%, terminal growth of 2.5%, net financial cash of approximately $1.085bn and 1.49bn shares. It produced $38.53/share. These are model inputs, not verified facts; the net-cash input was stale relative to FY2026 balance-sheet figures.

The later explicit build produced $40.92/share, but its review identified a cash-flow reconciliation residual of approximately $697m, a broad working-capital-and-other line, an inadequately supported working-capital forecast, unresolved restructuring-cost timing (including a $175m annual Pace charge assumption carried into FY2028–FY2031), stale/insufficiently supported WACC inputs, weighted-average diluted shares rather than a current spot share count, and terminal value at approximately 83.7% of enterprise value. No completed auditable workbook was present in the reviewed research materials.

The WACC/terminal-growth sensitivity matrix in `valuation/dcf_sensitivity_unvalidated.csv` is archived from that later written model. It is not a validated range. The $40.91 central sensitivity cell and the $40.92 model summary differ by rounding/version precision; preserve both records rather than silently reconcile them.

**Publication rule:** Do not cite $38.53 or $40.92 as current fair value, a target price, or the “best two prices.” A public DCF needs a rebuilt, reconciled FCFF forecast, explicit valuation date, refreshed WACC, debt/cash/lease treatment, diluted share count, terminal assumptions and transparent sensitivity. No such approved model is included here.

## Limitations

- This is a curated research dataset, not a full XBRL database or a complete historical time series.
- Data points not present in the reviewed research are left out rather than estimated.
- Segment EBIT, operating income, net income, CFO-less-capex FCF and DCF FCFF are different measures.
- Company disclosures are not independently audited by Asymmetrical Cherry beyond the checks described in the fact-check log.
- A reported figure may be rounded in prose but retain the source precision in CSV where available.

## Editorial evidence labels

The final Substack manuscript separates four categories: (1) reported information from company disclosures or cited external reporting; (2) Asymmetrical Cherry calculations performed from cited inputs; (3) independent interpretation of strategy and business implications; and (4) illustrative scenarios based on assumptions that are explicitly identified as such. A link resolving does not establish that every claim on a page has been independently audited. No unvalidated DCF per-share output is published as fair value.
