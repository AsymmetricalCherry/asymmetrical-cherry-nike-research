> **Status: internal audit archive only. Do not publish these outputs as fair value, valuation ranges or price targets.**

# DCF Model Review — Version Control and Publication Decision

## Decision

The research archive contains two recorded per-share outputs ($38.53 and $40.92), but they are iterations of internal FCFF work, not two independent and fully auditable valuation methods. Neither is approved for publication as intrinsic value, a target price, or a “best” valuation.

## DCF-01 — simplified FCFF proxy

Recorded output: **$38.53/share**.

Documented assumptions: 72.2% FCFF conversion proxy, 8.5% WACC, 2.5% terminal growth, net financial cash of approximately $1.085bn and 1.49bn shares.

Review concerns: the conversion proxy is not a detailed FCFF reconciliation; the net-cash input is stale versus FY2026 balance-sheet figures; and the archive does not establish a fully aligned valuation date and audited forecast bridge. Treat this as an exploratory model, not a fair-value conclusion.

## DCF-02 — later explicit FCFF build

Recorded output: **$40.92/share**.

Review concerns recorded in the research audit:

- Approximately $697m cash-flow reconciliation residual.
- Broad “changes in working capital and other assets/liabilities” line; not a clean change-in-NWC figure.
- Working-capital forecast based on an insufficiently supported proxy.
- An assumed $175m annual Pace charge in FY2028–FY2031 was not supported and was carried into the terminal period.
- WACC inputs were stale or inadequately supported for the valuation date.
- Weighted-average diluted shares used where a point-in-time diluted share count was needed.
- Terminal value represented approximately 83.7% of enterprise value, making the result highly sensitive to terminal assumptions.
- No completed, auditable spreadsheet workbook was found in the reviewed research materials.

## Sensitivity

`dcf_sensitivity_unvalidated.csv` preserves the WACC (8.0%, 8.5%, 9.0%) and terminal growth (2.0%, 2.5%, 3.0%) matrix from the later model. The recorded central cell is $40.91/share, compared with the standalone model summary of $40.92/share. This $0.01 discrepancy is not silently corrected; it remains visible as a version/rounding issue.

## What must happen before a public valuation can be released

1. Rebuild FCFF from audited operating cash flow / EBIT reconciliation with a clear treatment of stock-based compensation, deferred tax, impairment, FX and working capital.
2. Anchor forecast years to an explicit valuation date and latest available filing.
3. Recompute WACC using dated, documented capital-market inputs and a consistent capital structure.
4. Treat leases consistently in operating cash flows, debt and enterprise-to-equity bridge.
5. Use a current diluted share count, not a stale weighted-average denominator.
6. Justify restructuring/Pace charges by source and forecast period; avoid mechanically carrying one-time or temporary costs into perpetuity.
7. Show bear/base/bull operating assumptions, terminal value contribution and WACC/growth sensitivity.
8. Save the actual spreadsheet with formulas, source links and version history.

Until those steps are completed, the correct public disclosure is: **“We reviewed two internal DCF iterations but do not publish a per-share fair value because the models have unresolved reconciliation and forecast assumptions.”**
