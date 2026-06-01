# AI Handoff: Three-Index Backtest Lab

This folder is the backend for `raw_data/02_模型與數據/三大指數整合分析/`.

## Current Folder Contract

The parent folder should stay clean and contain only:

- `backtest_lab.html`
- `portfolio_backtest_data_since_1985.csv`
- `backend/`

All scripts, intermediate analysis files, source notes, and internal documentation belong in `backend/`.

## Frontend Files

- `../backtest_lab.html`: interactive dashboard for asset allocation, backtesting, and stock-pledge stress testing.
- `../portfolio_backtest_data_since_1985.csv`: the core embedded dataset. It contains weekly `SPX_Price`, `SOX_Price`, `NDX_Price`, `T_Bill_Yield_Annual_Percent`, `BOXX_Proxy_Price`, and `QLD_Proxy_Price`.

## Backend Files

- `compile_backtest_data.py`: rebuilds `../portfolio_backtest_data_since_1985.csv`.
- `generate_backtest_lab.py`: rebuilds `../backtest_lab.html` from the CSV.
- `market_indices_adj_close_from_sox_start.csv`: intermediate aligned SPX/NDX/SOX Adj Close data from SOX's first week.
- `market_indices_analysis_from_sox_start.csv`: intermediate SPX/NDX/SOX return and growth analysis from SOX's first week.
- `market_indices_combined_source.md`: source note for the intermediate three-index files.
- `calculation_guide.html`: user-facing backend explanation of the calculation logic and modification workflow.
- `ai_handoff.md`: this handoff file.

## Calculation Logic

1. `compile_backtest_data.py` reads the weekly Adj Close source files for NDX, SPX, and SOX from sibling folders under `raw_data/02_模型與數據/`.
2. The master timeline starts from NDX's first weekly row, `1985-09-30`.
3. The script fetches daily `^IRX` data from Yahoo Finance Chart API and maps each weekly row to the nearest available yield within the previous 7 days.
4. BOXX proxy starts at 10.00 and compounds weekly from `^IRX - 0.20% annual fee`.
5. QLD proxy starts at 10.00 and compounds from `2 * NDX weekly return - weekly borrowing cost - weekly manager fee`.
6. QLD borrowing cost is modeled as `^IRX + 0.40% spread`; QLD manager fee is modeled as `0.95%` annually.
7. `generate_backtest_lab.py` reads the output CSV and embeds the rows into the standalone HTML dashboard.

## Rebuild Commands

Run these from the project root, not from inside `backend/`:

```powershell
python raw_data/02_模型與數據/三大指數整合分析/backend/compile_backtest_data.py
python raw_data/02_模型與數據/三大指數整合分析/backend/generate_backtest_lab.py
```

The first command needs network access for Yahoo Finance `^IRX`.

## Modification Protocol

When the user gives a new suggestion:

1. Decide whether it affects data generation, model math, dashboard interaction, visual design, or documentation.
2. For data/model changes, edit `compile_backtest_data.py`, rebuild the CSV, and inspect the CSV header plus first few rows.
3. For dashboard/UI changes, edit `generate_backtest_lab.py`, rebuild the HTML, and open the HTML in a browser if possible.
4. Keep the parent folder clean. Do not place temporary exports beside the frontend files.
5. Update `calculation_guide.html` if the formula, rebuild flow, or file contract changes.
6. Update `../../../README.md`, `../../../index.html`, and `../../../../admin/changelog.md` when paths or formal evidence indexing changes.

## Important Cautions

- BOXX and QLD are proxies before their real inception dates. Do not describe `BOXX_Proxy_Price` or `QLD_Proxy_Price` as real ETF historical prices.
- Stock-pledge annual withdrawals use a fixed base-year amount: `start-year total assets * annual withdrawal rate`. Do not use the historical peak or current portfolio value as the withdrawal base unless the user explicitly asks to redesign the rule.
- Lump-sum borrowing is a one-time initial loan ratio. The current dashboard default is 2%, and the loan interest default is 6%.
- Keep `backtest_lab.html` standalone and easy to open.
- Preserve the stock-pledge stress-test logic unless the user explicitly asks to replace it.
- If adding more generated files, place them in `backend/` unless the user explicitly asks that they be part of the frontend.
