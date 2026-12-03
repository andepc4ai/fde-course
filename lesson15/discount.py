# Class 15: decide the discount for a bill with if, elif and else.
amount = float(input("Bill amount: "))

if amount >= 5000:
    discount = 15
elif amount >= 2000:
    discount = 10
elif amount >= 1000:
    discount = 5
else:
    discount = 0

saving = amount * discount / 100
print(f"Discount: {discount}%")
print(f"You save Rs {saving:,.2f}")
print(f"You pay Rs {amount - saving:,.2f}")
