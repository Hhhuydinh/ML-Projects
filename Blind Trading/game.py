import data_test as dt
import random

# random player
def run_random(start, day_changes):
    random_value = start
    for change in day_changes:
        if random.choice([True, False]):
            random_value += (random_value * change)
    return (random_value - start) / start

# stocks
stocks = ["MSFT", "AAPL", "NVDA", "GOOGL"]
ticker = random.choice(stocks)
all_changes, dates = dt.get_data(ticker)

# game length
game_length = 60

start_day = random.randint(10, len(all_changes) - game_length)

cash = float(input("Starting amount: "))
invested = 0
history = all_changes[start_day - 10 : start_day]
changes = all_changes[start_day : start_day + game_length]
decisions = ["b", "s", "h", "q"]
start = cash

print("Last 10 Day Changes")
for i in history:
    print(f"{i:+.2%}")

days_played = 0

# player
for change in changes:
    decision = input("What would you like to do? (B: buy) (S: sell) (H: hold) (Q: quit): ").lower()

    while decision not in decisions:
        decision = input("Please enter a valid decision: (B: buy) (S: sell) (H: hold) (Q: quit): ").lower()

    if decision == "b":
        amount = float(input("How much to buy? "))

        while amount > cash or amount < 0:
            amount = float(input(f"Please enter a valid amount, your current balance {cash:.2f}:  "))

        cash -= amount

        invested += amount


    elif decision == "s":
        amount = float(input("How much are you selling? "))

        while amount > invested or amount < 0:
            amount = float(input(f"Please enter a valid amount, your current investment {invested:.2f}: " ))

        invested -= amount

        cash += amount

    elif decision == "q":
        break

    invested += (invested * change)

    print(f"Today: {change:+.2%}")

    print(f"Cash: {cash:.2f}, Invested: {invested:.2f}, Total: {(cash + invested):.2f}")

    days_played += 1

# buy and hold
hold_value = start

for change in changes[:days_played]:
    hold_value += (hold_value * change)

if days_played == 0:
    print(f"You quit before trading. The stock was {ticker}")
else:
    first = dates[start_day]
    last = dates[start_day + days_played - 1]
    print(f"You traded {ticker} from {first:%Y-%m-%d} to {last:%Y-%m-%d}")

total = cash + invested
my_return = (total - start) / start
print(f"Your return: {my_return:+.2%}")

buy_hold = (hold_value - start) / start
print(f"Buy and Hold: {buy_hold:+.2%}")

beaten = 0
for i in range(1000): # simulate 1000 random players
    result = run_random(start, changes[:days_played])
    if my_return > result:
        beaten += 1

print(f"You beat {beaten / 1000:.0%} of random players")