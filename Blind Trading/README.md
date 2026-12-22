# Blind Trading

A practice trading game where you trade fake money without knowing which stock it is or when it happened.

**Status:** early version. It runs in the terminal on three days of made-up price changes.

## How to run it

You need Python 3. From the project folder:

```
python game.py
```

## How to play

1. Enter your starting amount.
2. Each day, choose an action:
   - `b` (buy): invest up to the cash you have
   - `s` (sell): take out up to what you have invested
   - `h` (hold): change nothing
3. The day's price change is applied to your invested money.
4. Your cash, invested amount and total are shown.

The game ends after three days.

## Planned features

- Real daily stock data
- A secretly chosen stock and time period, revealed at the end
- Past daily changes shown as percentages, never prices
- Games of up to 60 trading days, with the option to stop early
- Scoring against buy-and-hold and random players