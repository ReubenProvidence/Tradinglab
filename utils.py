import pandas as pd
from pathlib import Path

# Required columns for the trading data
REQUIRED_COLUMNS = [
    "Date",
    "Open",
    "High",
    "Low",
    "Close",
    "Volume"
]


def load_data(file_path):
    """
    Loads market data from a CSV file and validates it.

    Args:
        file_path (str): Path to the CSV file.

    Returns:
        pandas.DataFrame
    """

    path = Path(file_path)

    # Check if the file exists
    if not path.exists():
        raise FileNotFoundError(f"File not found: {file_path}")

    # Load the CSV
    df = pd.read_csv(path)

    # Check required columns
    missing = [col for col in REQUIRED_COLUMNS if col not in df.columns]

    if missing:
        raise ValueError(
            f"Missing required columns: {', '.join(missing)}"
        )

    # Convert Date column
    df["Date"] = pd.to_datetime(df["Date"])

    print("✅ Data loaded successfully!")
    print(f"Rows: {len(df)}")

    return df

import mplfinance as mpf  # noqa: E402

def plot_price(df: pd.DataFrame):

    chart_data = df.copy()

    chart_data.set_index("Date", inplace=True)

    # Buy signals
    buy_signals = chart_data["Low"].where(chart_data["Signal"] == 1) * 0.995

    # Sell signals
    sell_signals = chart_data["High"].where(chart_data["Signal"] == -1) * 1.005

    apds = [
        mpf.make_addplot(
            buy_signals,
            type="scatter",
            marker="^",
            markersize=120,
        ),
        mpf.make_addplot(
            sell_signals,
            type="scatter",
            marker="v",
            markersize=120,
        )
    ]

    mpf.plot(
        chart_data,
        type="candle",
        style="yahoo",
        mav=(20, 50),
        volume=True,
        addplot=apds,
        figsize=(15, 8),
        title="TradingLab Lite",
        ylabel="Price",
        ylabel_lower="Volume"
    )
