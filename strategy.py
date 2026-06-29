import pandas as pd


def generate_signals(df: pd.DataFrame):
    """
    Generates Buy and Sell signals based on EMA crossover.
    """

    df = df.copy()

    # Default signal
    df["Signal"] = 0

    # Buy when EMA20 crosses above EMA50
    buy = (
        (df["EMA20"] > df["EMA50"]) &
        (df["EMA20"].shift(1) <= df["EMA50"].shift(1))
    )

    # Sell when EMA20 crosses below EMA50
    sell = (
        (df["EMA20"] < df["EMA50"]) &
        (df["EMA20"].shift(1) >= df["EMA50"].shift(1))
    )

    df.loc[buy, "Signal"] = 1
    df.loc[sell, "Signal"] = -1

    return df