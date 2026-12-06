# Class 19: a shopping cart with a list.
cart = []
cart.append("rice")
cart.append("dal")
cart.append("oil")
cart.insert(0, "milk")
print("Cart:", cart)
print("Items:", len(cart))

cart.remove("dal")
last = cart.pop()
print("Removed last item:", last)
print("Cart now:", cart)

if "rice" in cart:
    print("Rice is in the cart")

for number, item in enumerate(cart, start=1):
    print(f"{number}. {item}")
