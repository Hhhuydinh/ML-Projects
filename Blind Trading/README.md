# Blind Trading

A practice trading game using real stock data. You trade fake money without knowing when the prices happened, then see whether you did better than buying and holding.

**Status:** early version that runs in the terminal, using AAPL, GOOGL, NVDA, MSFT daily data from 2025.

## How to run it

You need Python 3, yfinance and an internet connection.

```
pip install yfinance
python game.py
```

## How to play

1. Enter your starting amount.
2. Look at the previous 10 days of price changes.
3. For each of 5 trading days, choose an action:
   - `b` (buy): invest up to the cash you have
   - `s` (sell): take out up to what you have invested
   - `h` (hold): change nothing
4. After each choice, that day's change is revealed and your balance updates.
5. At the end, you see:
   - your return
   - the buy-and-hold return over the same days
   - the dates you traded

The stretch of dates is picked at random each game.

## Planned features

- A random, hidden stock
- Longer games (up to 60 days), with the option to stop early
- Comparison with random players
- An AI opponent
- A website version