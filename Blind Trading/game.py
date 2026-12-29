import data_test as dt

cash = float(input("Starting amount: "))
invested = 0
history = dt.changes[:10]
changes = dt.changes[10:15]
decisions = ["b", "s", "h"]
start = cash

print("Last 10 Day Changes")
for i in history:
    print(f"{i:+.2%}")

# player
for change in changes:
    decision = input("What would you like to do? (B: buy) (S: sell) (H: hold): ").lower()

    while decision not in decisions:
        decision = input("Please enter a valid decision: (B: buy) (S: sell) (H: hold): ").lower()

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

    invested += (invested * change)

    print(f"Today: {change:+.2%}")

    print(f"Cash: {cash:.2f}, Invested: {invested:.2f}, Total: {(cash + invested):.2f}")

# buy and hold
hold_value = start

for change in changes:
    hold_value += (hold_value * change)


total = cash + invested
my_return = (total - start) / start
print(f"Your return: {my_return:+.2%}")

buy_hold = (hold_value - start) / start
print(f"Buy and Hold: {buy_hold:+.2%}")
