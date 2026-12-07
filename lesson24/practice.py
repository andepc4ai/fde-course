# Class 24: Dictionaries, Part 2: nested data from real APIs
# Practice: try each task yourself, run the file, then check the answer in the video.

# ---- Practice 1: predict the output ----
# Hint: which level is a list?
# Predict the output first, then uncomment the lines and run.
# order = {"customer": {"name": "Ravi", "city": "Hyderabad"},
#          "items": [{"name": "rice"}, {"name": "oil"}]}
# print(order["customer"]["city"], len(order["items"]))
# print(order["items"][-1]["name"])

# ---- Practice 2: count the cities ----
# Hint: loop, step in, count with get()
orders = [{"id": 1, "customer": {"city": "Pune"}},
          {"id": 2, "customer": {"city": "Goa"}},
          {"id": 3, "customer": {"city": "Pune"}}]
# Count orders per city.

# ---- Practice 3: turn text into data ----
# Hint: loads, then two lookups
import json
text = '{"status": "paid", "amount": 450}'
# Print: Paid 450 (status capitalised)

# ---- Practice 4: spot the bug ----
# Hint: what is order["items"]?
# This code has a bug. Uncomment it, run it, read the error, then fix it.
# order = {"items": [{"name": "rice", "qty": 2}]}
# print(order["items"]["name"])

# ---- Homework: Three orders, one report ----
# 1. Make a list of 3 orders like today's (customer + items)
# 2. Give only one customer a phone number
# 3. Print each customer, phone (or 'not given') and total
# 4. Print the grand total; commit and push
