# SPX Weekly Historical Data Source

## Dataset

- File: [SPX_history_1wk_yahoo.csv](<SPX_history_1wk_yahoo.csv>)
- Model-ready file: [SPX_history_1wk_yahoo_adj_close.csv](<SPX_history_1wk_yahoo_adj_close.csv>)
- Symbol: `^SPX`
- Name from Yahoo metadata: `S&P 500 INDEX`
- Interval: weekly (`1wk`)
- Rows: 5,136 data rows
- Date range: 1927-12-26 to 2026-05-28
- Columns: `Date`, `Open`, `High`, `Low`, `Close`, `Adj Close`, `Volume`

## Model-Ready Adj Close File

`SPX_history_1wk_yahoo_adj_close.csv` keeps only:

- `Date`
- `Adj Close`

The original full OHLCV dataset is preserved unchanged in `SPX_history_1wk_yahoo.csv`. Use the two-column file when the model only needs a date-aligned price series for return calculation, normalization, correlation, or index comparison.

## Source

- User-provided Yahoo Finance page:
  <https://finance.yahoo.com/quote/%5ESPX/history/?frequency=1wk&period1=-1325583000&period2=1780038127>
- API form used for retrieval:
  `https://query1.finance.yahoo.com/v8/finance/chart/%5ESPX?period1=<chunk_start>&period2=<chunk_end>&interval=1wk&events=history&includeAdjustedClose=true`

## Retrieval Notes

The data was retrieved in 4-year chunks using explicit `period1` / `period2` values, then merged and de-duplicated by `Date`. This keeps the weekly interval stable across the full historical range.

The last row (`2026-05-28`) is the latest Yahoo-returned bar for the user-provided end period. It may represent the current incomplete week if the market week has not fully closed.

## Model Use Notes

This dataset is not yet embedded into `site.html`. It is staged for future model work, especially:

- broad U.S. equity benchmark comparisons;
- SPX / NDX / SOX relationship checks;
- long-horizon return, drawdown, and recovery analysis;
- future expansion of the QQQ/QLD/BOXX model input universe.
