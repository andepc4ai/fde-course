# Class 16: nested conditions and match for a delivery app.
city = input("City: ").strip().lower()
amount = float(input("Order amount: "))
is_member = input("Member? (yes/no): ").strip().lower() == "yes"

match city:
    case "hyderabad" | "secunderabad":
        days = 1
    case "bengaluru" | "chennai":
        days = 2
    case _:
        days = 4

if amount >= 500:
    if is_member:
        fee = 0
    else:
        fee = 20
else:
    fee = 40

print(f"Delivery in {days} day(s), fee Rs {fee}")
