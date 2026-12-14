"""Class 34 hands-on answers. Each block was run on its own; its real output is in the comment above it.
Run one block at a time (some answers stop with an error on purpose)."""

# ---- Your turn 1 ----
# Output:
#   {"ok": true, "n": null, "t": [1, 2]}
import json
print(json.dumps({"ok": True, "n": None, "t": (1, 2)}))

# ---- Your turn 2 ----
# Output:
#   Pune True
import json
text = '{"shop": "Ravi Stores", "city": "Pune", "open": true}'
data = json.loads(text)
print(data["city"], data["open"])

# ---- Your turn 3 ----
# Output:
#   82.3
import json
marks = {"Ravi": 82, "Kiran": 74, "Arjun": 91}
with open("marks.json", "w", encoding="utf-8") as f:
    json.dump(marks, f)
with open("marks.json", encoding="utf-8") as f:
    back = json.load(f)
print(round(sum(back.values()) / len(back), 1))

# ---- Your turn 4 ----
# Output:
#   4 students
import json
with open("marks.json", encoding="utf-8") as f:
    marks = json.load(f)
marks["Sita"] = 88
with open("marks.json", "w", encoding="utf-8") as f:
    json.dump(marks, f, indent=2)
print(len(marks), "students")

# ---- Your turn 5 ----
# Output:
#   total: 300
import json
products = [{"name": "rice", "price": 60},
            {"name": "oil", "price": 150},
            {"name": "dal", "price": 90}]
with open("products.json", "w", encoding="utf-8") as f:
    json.dump(products, f)
with open("products.json", encoding="utf-8") as f:
    back = json.load(f)
print("total:", sum([p["price"] for p in back]))

# ---- Your turn 6 ----
# Output:
#   Hyderabad
import json
text = ('{"user": "Ravi", "addresses": '
        '[{"city": "Pune"}, {"city": "Hyderabad"}]}')
data = json.loads(text)
print(data["addresses"][1]["city"])

# ---- Your turn 7 ----
# Output:
#   ['101', '102']
#   40
import json
stock = {101: 40, 102: 25}
with open("stock.json", "w", encoding="utf-8") as f:
    json.dump(stock, f)
with open("stock.json", encoding="utf-8") as f:
    stock = json.load(f)
print(list(stock))
stock = {int(k): v for k, v in stock.items()}
print(stock[101])

# ---- Your turn 8 ----
# Output:
#   discount: 0
#   final: 550
import json
p = json.loads('{"name": "ghee", "price": 550}')
discount = p.get("discount", 0)
print("discount:", discount)
print("final:", p["price"] - discount)

# ---- Your turn 9 ----
# Output:
#   ["Chennai", "Hyderabad", "Pune"]
import json
cities = {"Pune", "Chennai", "Hyderabad"}
with open("cities.json", "w", encoding="utf-8") as f:
    json.dump(sorted(cities), f)
with open("cities.json", encoding="utf-8") as f:
    print(f.read())

# ---- Your turn 10 ----
# Output:
#   Empty: Expecting value: line 1 column 1 (char 0)
import json
try:
    json.loads("")
except json.JSONDecodeError as e:
    print("Empty:", e)
