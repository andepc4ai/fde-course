# Class 31: checking client orders with our own errors.
class OrderError(Exception):
    pass

def check_order(item, qty, price):
    if qty <= 0:
        raise OrderError(f"{item}: quantity must be positive, got {qty}")
    if price < 0:
        raise OrderError(f"{item}: price cannot be negative")
    return qty * price

orders = [("rice", 2, 60), ("oil", 0, 150), ("dal", 1, -90), ("ghee", 1, 550)]
total = 0
for item, qty, price in orders:
    try:
        total += check_order(item, qty, price)
    except OrderError as e:
        print("Rejected ->", e)
print("Total:", total)
