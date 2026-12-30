import yfinance as yf

def get_data(ticker):
    df = yf.download(ticker, start="2025-01-01", end="2026-01-01")

    # print(df.head())

    close = df["Close"][ticker]
    changes = close.pct_change().dropna().tolist()

    # print(changes[:3])
    # print(len(changes))

    dates = close.pct_change().dropna().index
    # print(dates[:3])

    return changes, dates