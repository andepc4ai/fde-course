"""Class 33 hands-on answers. Each block was run on its own; its real output is in the comment above it.
Run one block at a time (some answers stop with an error on purpose)."""

# ---- Your turn 1 ----
# Output:
#   6 lines
#   105,Chennai,rice,5,60
with open("orders.csv", encoding="utf-8") as f:
    lines = f.read().splitlines()
print(len(lines), "lines")
print(lines[-1])

# ---- Your turn 2 ----
# Output:
#   3
#   2
import csv
line = '"Ravi, Kiran",Pune'
print(len(line.split(",")))
print(len(next(csv.reader([line]))))

# ---- Your turn 3 ----
# Output:
#   rice
#   oil
#   ghee
#   dal
#   rice
import csv
with open("orders.csv", newline="", encoding="utf-8") as f:
    reader = csv.reader(f)
    next(reader)
    for row in reader:
        print(row[2])

# ---- Your turn 4 ----
# Output:
#   3 4 str
import csv
rows = list(csv.reader(["a,b", "1,2", "3,4"]))
print(len(rows), rows[2][1], type(rows[2][1]).__name__)

# ---- Your turn 5 ----
# Output:
#   102 1
#   105 5
import csv
with open("orders.csv", newline="", encoding="utf-8") as f:
    for row in csv.DictReader(f):
        if row["city"] == "Chennai":
            print(row["order_id"], row["qty"])

# ---- Your turn 6 ----
# Output:
#   Chennai: 450
import csv
total = 0
with open("orders.csv", newline="", encoding="utf-8") as f:
    for row in csv.DictReader(f):
        if row["city"] == "Chennai":
            total += int(row["qty"]) * int(row["price"])
print("Chennai:", total)

# ---- Your turn 7 ----
# Output:
#   {'Hyderabad': 2, 'Chennai': 2, 'Bengaluru': 1}
import csv
per_city = {}
with open("orders.csv", newline="", encoding="utf-8") as f:
    for row in csv.DictReader(f):
        city = row["city"]
        per_city[city] = per_city.get(city, 0) + 1
print(per_city)

# ---- Your turn 8 ----
# Output:
#   skipped: {'item': 'oil', 'price': ''}
#   total: 210
import csv
rows = ["item,price", "rice,60", "oil,", "ghee,150"]
total = 0
for row in csv.DictReader(rows):
    try:
        total += int(row["price"])
    except ValueError:
        print("skipped:", row)
print("total:", total)

# ---- Your turn 9 ----
# Output:
#   103 ghee 550
import csv
with open("orders.csv", newline="", encoding="utf-8") as f:
    rows = list(csv.DictReader(f))
def value(r):
    return int(r["qty"]) * int(r["price"])
best = max(rows, key=value)
print(best["order_id"], best["item"], value(best))

# ---- Your turn 10 ----
# Output:
#   product,stock
#   rice,40
#   "Tea, green",12
#   dal,25
import csv
rows = [["product", "stock"], ["rice", 40], ["Tea, green", 12], ["dal", 25]]
with open("products.csv", "w", newline="", encoding="utf-8") as f:
    csv.writer(f).writerows(rows)
with open("products.csv", encoding="utf-8") as f:
    print(f.read(), end="")

# ---- Your turn 11 ----
# Output:
#   name,phone
#   Anil,98480 11111
#   Suresh,98480 22222
import csv
people = [{"name": "Anil", "phone": "98480 11111"},
          {"name": "Suresh", "phone": "98480 22222"}]
with open("customers.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=["name", "phone"])
    w.writeheader()
    w.writerows(people)
with open("customers.csv", encoding="utf-8") as f:
    print(f.read(), end="")

# ---- Your turn 12 ----
# Output:
#   12
import csv
total = 0
with open("orders.csv", newline="", encoding="utf-8") as f:
    reader = csv.reader(f)
    next(reader)
    for row in reader:
        total += int(row[3])
print(total)
