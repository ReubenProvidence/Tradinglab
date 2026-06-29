import pandas as pd
import numpy as np

# Reproducible random data
np.random.seed(42)

# Number of candles
rows = 300

# Generate dates
dates = pd.date_range(start="2025-01-01", periods=rows, freq="D")

# Generate prices
price = 100

opens = []
highs = []
lows = []
closes = []
volumes = []

for _ in range(rows):
    open_price = price

    # Random movement
    change = np.random.normal(0, 1.5)

    close_price = open_price + change

    high_price = max(open_price, close_price) + abs(np.random.normal(0, 1))

    low_price = min(open_price, close_price) - abs(np.random.normal(0, 1))

    volume = np.random.randint(1000, 10000)

    opens.append(round(open_price, 2))
    highs.append(round(high_price, 2))
    lows.append(round(low_price, 2))
    closes.append(round(close_price, 2))
    volumes.append(volume)

    price = close_price

# Create DataFrame
df = pd.DataFrame({
    "Date": dates,
    "Open": opens,
    "High": highs,
    "Low": lows,
    "Close": closes,
    "Volume": volumes
})

# Save CSV
df.to_csv("data/sample_data.csv", index=False)

print("✅ Sample market data created!")
print(df.head())