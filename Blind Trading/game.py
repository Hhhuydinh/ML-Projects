cash = float(input("Starting amount: "))
invested = 0
changes = [0.10, -0.10, 0.05] # Fake data for now
decisions = ["b", "s", "h"]

for change in changes:
    decision = input("What would you like to do? (B: buy) (S: sell) (H: hold): ").lower()

    while decision not in decisions:
        decision = input("Please enter a valid decision: (B: buy) (S: sell) (H: hold): ").lower()

    if decision == "b":
        amount = float(input("How much to buy? "))

        while amount > cash or amount < 0:
            amount = float(input(f"Please enter a valid amount, your current balance {cash}:  "))

        cash -= amount

        invested += amount


    elif decision == "s":
        amount = float(input("How much are you selling? "))

        while amount > invested or amount < 0:
            amount = float(input(f"Please enter a valid amount, your current investment {invested}: " ))

        invested -= amount

        cash += amount

    invested += (invested * change)

    print("Cash:", cash, "Invested:", invested, "Total:", cash + invested)
