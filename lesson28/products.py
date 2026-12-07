# Class 28: a client's questions, answered with lambda and key.
products = [
    {"name": "rice", "price": 60, "stock": 40},
    {"name": "oil", "price": 150, "stock": 0},
    {"name": "dal", "price": 110, "stock": 25},
    {"name": "ghee", "price": 550, "stock": 8},
]

names = list(map(lambda p: p["name"], products))
in_stock = list(filter(lambda p: p["stock"] > 0, products))
cheap_first = sorted(products, key=lambda p: p["price"])
top = max(products, key=lambda p: p["price"])

print("Names:", names)
print("In stock:", [p["name"] for p in in_stock])
print("Cheapest first:", [p["name"] for p in cheap_first])
print("Costliest:", top["name"], top["price"])
