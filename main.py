from strategy import generate_signals
from utils import load_data, plot_price
import indicators
from backtester import run_backtest


def main():

    # Load market data
    data = load_data("data/sample_data.csv")

    # Calculate indicators
    data["EMA20"] = indicators.calculate_ema(data, 20)
    data["EMA50"] = indicators.calculate_ema(data, 50)
    data["RSI"] = indicators.calculate_rsi(data)

    # Generate buy/sell signals
    data = generate_signals(data)

    # Run backtest
    results = run_backtest(data)

    # Display generated signals
    print(data[data["Signal"] != 0][
        ["Date", "Close", "Signal"]
    ])

    # Show chart
    plot_price(data)

    # Print statistics
    print("\n========== Trading Results ==========\n")

    for key, value in results.items():
        print(f"{key}: {value}")


if __name__ == "__main__":
    main()