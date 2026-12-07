# Class 28: Lambda, map, filter and sorting with a key
# Practice: try each task yourself, run the file, then check the answer in the video.

# ---- Practice 1: predict the output ----
# Hint: which items stay? what changes?
# Predict the output first, then uncomment the lines and run.
# nums = [5, 12, 8, 3]
# print(list(filter(lambda n: n > 4, nums)))
# print(list(map(lambda n: n * 10, nums)))

# ---- Practice 2: low stock names ----
# Hint: filter, then sorted with key and reverse
products = [{"name": "rice", "price": 60, "stock": 40},
            {"name": "oil", "price": 150, "stock": 0},
            {"name": "dal", "price": 110, "stock": 25}]
# Names of products with stock below 30,
# sorted by stock, highest first.

# ---- Practice 3: sort orders by total ----
# Hint: key gives back the second value
orders = [("Ravi", 450), ("Sita", 1200), ("Kiran", 300)]
# Print the customers, biggest order first.

# ---- Practice 4: spot the bug ----
# Hint: what does .sort() give back?
# This code has a bug. Uncomment it, run it, read the error, then fix it.
# prices = [150, 60, 110]
# result = prices.sort()
# print(result[0])

# ---- Homework: Five orders, three answers ----
# 1. Make 5 orders: {"customer", "total", "paid": True/False}
# 2. Print the top 3 orders by total, biggest first
# 3. Print the customers with unpaid orders (filter)
# 4. Print the sum of paid totals; commit and push
