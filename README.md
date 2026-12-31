# SMA Backtester

Does following a 50-day moving average beat simply holding SPY? This project tests that question on 10 years of daily prices, ending December 31, 2026.

**The rule:** own SPY the day after it closes above its 50-day average. Otherwise, hold cash.

![Growth of 1,000 dollars](sma_backtest.png)

| | Rule (after costs) | Buy and hold |
|---|---|---|
| $1,000 became | $1,923 | $3,751 |
| Growth per year | 6.8% | 14.1% |
| Worst drop | -21.1% | -33.7% |
| Sharpe ratio | 0.66 | 0.82 |
| Trades | 160 | 1 |

## Limitations

- Assumes a cost of 0.05% per trade and ignores taxes
- Assumes cash earns no interest
- Tests one fund over one 10-year period

## What I learned

In the long run, holding beats this single rule; in hindsight, holding is better, but mentally the rule helps because people won't see such dramatic market dips. 
