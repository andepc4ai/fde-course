# Class 23: a shop inventory with a dictionary.
stock = {"rice": 40, "dal": 25, "oil": 12}

stock["sugar"] = 30
stock["oil"] = stock["oil"] - 2
print("Stock:", stock)

item = "ghee"
print(item, "->", stock.get(item, 0))

for name, qty in stock.items():
    flag = "LOW" if qty < 15 else "ok"
    print(f"{name:<6} {qty:>3}  {flag}")

print("Total units:", sum(stock.values()))
