import pandas as pd


def run_backtest(df: pd.DataFrame, initial_balance=10000):
    balance = initial_balance
    position = None
    trades = []

    for _, row in df.iterrows():

        signal = row["Signal"]
        price = row["Close"]

        # Buy
        if signal == 1 and position is None:
            position = price

        # Sell
        elif signal == -1 and position is not None:

            profit = price - position
            balance += profit

            trades.append(profit)

            position = None

    total_trades = len(trades)

    wins = len([t for t in trades if t > 0])

    losses = total_trades - wins

    win_rate = (wins / total_trades * 100) if total_trades else 0

    return {
        "Initial Balance": initial_balance,
        "Final Balance": round(balance, 2),
        "Profit": round(balance - initial_balance, 2),
        "Trades": total_trades,
        "Wins": wins,
        "Losses": losses,
        "Win Rate": round(win_rate, 2)
    }