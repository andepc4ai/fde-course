# Class 7: store values in variables and reuse them.
customer_name = "Ravi"
item = "Wireless mouse"
price = 499
quantity = 2

total = price * quantity
print("Customer:", customer_name)
print("Item:", item)
print("Total:", total)

# A variable can change. The newest value wins.
quantity = 3
total = price * quantity
print("New total:", total)

# Many variables in one line.
city, pincode = "Hyderabad", 500090
print("Deliver to:", city, pincode)
