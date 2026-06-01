   # SOX Weekly Historical Data Source

## Dataset

- File: [SOX_history_1wk_yahoo.csv](<SOX_history_1wk_yahoo.csv>)
- Model-ready file: [SOX_history_1wk_yahoo_adj_close.csv](<SOX_history_1wk_yahoo_adj_close.csv>)
- Symbol: `^SOX`
- Name from Yahoo metadata: `PHLX Semiconductor`
- Interval: weekly (`1wk`)
- Rows: 1,675 data rows
- Date range: 1994-05-02 to 2026-05-28
- Columns: `Date`, `Open`, `High`, `Low`, `Close`, `Adj Close`, `Volume`

## Model-Ready Adj Close File

`SOX_history_1wk_yahoo_adj_close.csv` keeps only:

- `Date`
- `Adj Close`

The original full OHLCV dataset is preserved unchanged in `SOX_history_1wk_yahoo.csv`. Use the two-column file when the model only needs a date-aligned price series for return calculation, normalization, correlation, or index comparison.

## Source

- User-provided Yahoo Finance page:
  <https://finance.yahoo.com/quote/%5ESOX/history/?frequency=1wk&period1=768058200&period2=1780034315>
- API form used for retrieval:
  `https://query1.finance.yahoo.com/v8/finance/chart/%5ESOX?period1=<chunk_start>&period2=<chunk_end>&interval=1wk&events=history&includeAdjustedClose=true`

## Retrieval Notes

Yahoo's `range=max&interval=1wk` endpoint returned monthly-looking rows for the full range, so the data was retrieved in 4-year chunks using explicit `period1` / `period2` values, then merged and de-duplicated by `Date`.

The last row (`2026-05-28`) is the latest Yahoo-returned bar for the user-provided end period. It may represent the current incomplete week if the market week has not fully closed.

## Model Use Notes

This dataset is not yet embedded into `site.html`. It is staged in `raw_data/` for future model work, especially:

- semiconductor index benchmark comparisons;
- QQQ / SOX / NDX relationship checks;
- stress testing with technology or semiconductor concentration;
- future expansion of the QQQ/QLD/BOXX model input universe.
