# SPX / NDX / SOX Combined Weekly Analysis

## Dataset

- Adj Close aligned file: [market_indices_adj_close_from_sox_start.csv](<market_indices_adj_close_from_sox_start.csv>)
- Analysis file: [market_indices_analysis_from_sox_start.csv](<market_indices_analysis_from_sox_start.csv>)
- Master date series: SOX weekly dates
- Start date: 1994-05-02
- End date: 2026-05-28
- Rows: 1,675 data rows
- Column order: NDX first, SPX second, SOX third

## Construction Logic

The combined files use SOX's first available weekly row as the common start date. NDX and SPX both have data for every SOX weekly date in this range, so no forward fill, interpolation, or synthetic row was needed.

Source files:

- [../../NDX_那斯達克100指數/NDX_history_1wk_yahoo_adj_close.csv](<../../NDX_那斯達克100指數/NDX_history_1wk_yahoo_adj_close.csv>)
- [../../SPX_標普500指數/SPX_history_1wk_yahoo_adj_close.csv](<../../SPX_標普500指數/SPX_history_1wk_yahoo_adj_close.csv>)
- [../../SOX_半導體指數/SOX_history_1wk_yahoo_adj_close.csv](<../../SOX_半導體指數/SOX_history_1wk_yahoo_adj_close.csv>)

## Files

### `market_indices_adj_close_from_sox_start.csv`

Keeps only:

- `Date`
- `NDX Adj Close`
- `SPX Adj Close`
- `SOX Adj Close`

### `market_indices_analysis_from_sox_start.csv`

Includes the aligned Adj Close values plus:

- weekly returns for each index;
- growth of `$1` from 1994-05-02;
- Base 100 values from 1994-05-02.

## Baseline Values

| Index | 1994-05-02 Adj Close | 2026-05-28 Growth of $1 |
| :--- | ---: | ---: |
| NDX | 374.57000732421875 | 80.68955890991542 |
| SPX | 447.82000732421875 | 16.889888256681846 |
| SOX | 117.63807678222656 | 109.05604635510159 |

## Model Use Notes

Use `market_indices_analysis_from_sox_start.csv` when the analysis needs a direct apples-to-apples comparison from the same first week. Use the individual source files when a model needs each index's full standalone history.
