# Class 17: a sales report with a for loop.
line = "1200,850,0,2300,975,1640,0"
amounts = line.split(",")

total = 0
zero_days = 0
for day, text in enumerate(amounts, start=1):
    amount = int(text)
    total += amount
    if amount == 0:
        zero_days += 1
    print(f"Day {day}: Rs {amount:>6,}")

print("-" * 18)
print(f"Total:   Rs {total:>6,}")
print(f"Average: Rs {total / len(amounts):>9,.2f}")
print(f"Days with no sales: {zero_days}")
