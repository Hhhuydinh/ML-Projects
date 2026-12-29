import yfinance as yf

df = yf.download("AAPL", start="2025-01-01", end="2026-01-01")

# print(df.head())

close = df["Close"]["AAPL"]
changes = close.pct_change().dropna().tolist()

# print(changes[:3])
# print(len(changes))

dates = close.pct_change().dropna().index
# print(dates[:3])