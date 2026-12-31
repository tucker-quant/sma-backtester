# SMA Backtester

Does following a 50-day moving average beat simply holding SPY? This project tests that question on 10 years of daily prices, ending December 31, 2026.

**The rule:** own SPY the day after it closes above its 50-day average. Otherwise, hold cash.

![Growth of 1,000 dollars](sma_backtest.png)

| | Rule | Buy and hold |
|---|---|---|
| $1,000 became | $2,083 | $3,745 |
| Growth per year | 7.6% | 14.1% |
| Worst drop | -20.3% | -33.7% |

## Limitations

- Ignores trading costs and taxes
- Assumes cash earns no interest
- Tests one fund over one 10-year period

## What I learned

Holding beats this single rule in the long run so with hindsight holding is better, but mentally the rule will make indivduals feel better because they wont see such dramatic dips with the market. 
