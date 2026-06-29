import pandas as pd


def calculate_ema(df: pd.DataFrame, period: int):
    """
    Calculates an Exponential Moving Average.
    """

    return df["Close"].ewm(
        span=period,
        adjust=False
    ).mean()


def calculate_rsi(df: pd.DataFrame, period: int = 14):
    """
    Calculates the Relative Strength Index.
    """

    delta = df["Close"].diff()

    gain = delta.clip(lower=0)
    loss = -delta.clip(upper=0)

    avg_gain = gain.rolling(period).mean()
    avg_loss = loss.rolling(period).mean()

    rs = avg_gain / avg_loss

    rsi = 100 - (100 / (1 + rs))

    return rsi