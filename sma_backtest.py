import yfinance as yf
import matplotlib.pyplot as plt
closes = yf.Ticker("SPY").history(period="10y")["Close"]
average = closes.rolling(50).mean()
print("Trading days:", len(closes))
own = (closes > average).astype(int)
print(own.tail())
print("Percent of days owned:", round(own.mean() * 100, 1))
returns = closes.pct_change()
strategy = returns * own.shift(1)
print(strategy.tail().round(4))
trades = own.diff().abs()
print("Number of trades:", int(trades.sum()))
cost = 0.0005
strategy = strategy - trades.shift(1) * cost
rule_money = 1000 * (1 + strategy).cumprod()
hold_money = 1000 * (1 + returns).cumprod()
print("Rule:", round(rule_money.iloc[-1], 2))
print("Buy and hold:", round(hold_money.iloc[-1], 2))
rule_drop = rule_money / rule_money.cummax() - 1
hold_drop = hold_money / hold_money.cummax() - 1
print("Rule worst drop:", round(rule_drop.min() * 100, 1))
print("Hold worst drop:", round(hold_drop.min() * 100, 1))
rule_sharpe = strategy.mean() / strategy.std() * 252 ** 0.5
hold_sharpe = returns.mean() / returns.std() * 252 ** 0.5
print("Rule Sharpe:", round(rule_sharpe, 2))
print("Hold Sharpe:", round(hold_sharpe, 2))
plt.plot(rule_money, label="Rule")
plt.plot(hold_money, label="Buy and hold")
plt.title("Growth of 1,000 dollars")
plt.legend()
plt.savefig("sma_backtest.png")
plt.show()