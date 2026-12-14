"""Class 33 hands-on: Files, Part 2: CSV files
Try each task yourself, then check practice_answers.py."""

# ---- Your turn 1 ----
# Your turn 1: read orders.csv as plain text.
# Print how many lines it has, and its last line.

# ---- Your turn 2 ----
# Your turn 2: predict both counts, then run it.
import csv
line = '"Ravi, Kiran",Pune'
print(len(line.split(",")))
print(len(next(csv.reader([line]))))

# ---- Your turn 3 ----
# Your turn 3: with csv.reader, skip the header
# and print only the item name from every row.

# ---- Your turn 4 ----
# Your turn 4: predict the output, then run it.
import csv
rows = list(csv.reader(["a,b", "1,2", "3,4"]))
print(len(rows), rows[2][1], type(rows[2][1]).__name__)

# ---- Your turn 5 ----
# Your turn 5: with csv.DictReader, print the order_id
# and qty of every Chennai order.

# ---- Your turn 6 ----
# Your turn 6: total qty * price for Chennai orders.

# ---- Your turn 7 ----
# Your turn 7: count the orders for each city
# in a dictionary, and print it.

# ---- Your turn 8 ----
# Your turn 8: rows = ["item,price", "rice,60", "oil,", "ghee,150"]
# Total the prices with csv.DictReader; skip and print bad rows.

# ---- Your turn 9 ----
# Your turn 9: find the order with the largest qty * price.
# Print its order_id, item and amount. (Use max with key.)

# ---- Your turn 10 ----
# Your turn 10: write products.csv with csv.writer:
# header ["product", "stock"] and three rows,
# one name with a comma ("Tea, green"). Read it back.

# ---- Your turn 11 ----
# Your turn 11: write customers.csv with csv.DictWriter.
# Two customers, each a dict with "name" and "phone". Read it back.

# ---- Your turn 12 ----
# Your turn 12: this crashes. Why? Fix it.
import csv
total = 0
with open("orders.csv", newline="", encoding="utf-8") as f:
    for row in csv.reader(f):
        total += int(row[3])
print(total)

# ---- Homework ----
# 1. Create expenses.csv: date, category, amount (6 rows)
# 2. Read it with DictReader; total each category
# 3. Write category_totals.csv with DictWriter
# 4. Print the biggest category; commit and push
