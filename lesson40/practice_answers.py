"""Class 40 hands-on answers. Each block was run on its own; its real output is in the comment above it.
Run one block at a time (some answers stop with an error on purpose)."""

# ---- Your turn 1 ----
# Output:
#   Order 101: Rs 450.00
class Order:
    def __init__(self, number, amount):
        self.number = number
        self.amount = amount
    def __str__(self):
        return f"Order {self.number}: Rs {self.amount:.2f}"

print(Order(101, 450))

# ---- Your turn 2 ----
# Output:
#   Product: rice
class Product:
    def __init__(self, name):
        self.name = name
    def __str__(self):
        return f"Product: {self.name}"

print(Product("rice"))

# ---- Your turn 3 ----
# Output:
#   True
class Customer:
    def __init__(self, name, phone):
        self.name = name
        self.phone = phone
    def __eq__(self, other):
        return self.phone == other.phone

print(Customer("Ravi", "98480") == Customer("Ravi K", "98480"))

# ---- Your turn 4 ----
# Output:
#   3
class Playlist:
    def __init__(self):
        self.songs = []
    def add(self, title):
        self.songs.append(title)
    def __len__(self):
        return len(self.songs)

p = Playlist()
for t in ["Intro", "Lesson", "Outro"]:
    p.add(t)
print(len(p))

# ---- Your turn 5 ----
# Output:
#   True Point(x=1, y=2)
from dataclasses import dataclass

@dataclass
class Point:
    x: int
    y: int

print(Point(1, 2) == Point(1, 2), Point(1, 2))

# ---- Your turn 6 ----
# Output:
#   bad amount: 0
from dataclasses import dataclass

@dataclass
class Transaction:
    amount: float
    kind: str

    def __post_init__(self):
        if self.amount <= 0:
            raise ValueError(f"bad amount: {self.amount}")

try:
    Transaction(0, "credit")
except ValueError as e:
    print(e)

# ---- Your turn 7 ----
# Output:
#   ['Ravi', 'Kiran']
from dataclasses import dataclass

@dataclass(order=True)
class Employee:
    salary: int
    name: str

staff = [Employee(52000, "Kiran"), Employee(48000, "Ravi")]
print([e.name for e in sorted(staff)])

# ---- Your turn 8 ----
# Output:
#   [{"city": "Pune", "amount": 450}, {"city": "Chennai", "amount": 300}]
import json
from dataclasses import dataclass, asdict

@dataclass
class Order:
    city: str
    amount: int

orders = [Order("Pune", 450), Order("Chennai", 300)]
print(json.dumps([asdict(o) for o in orders]))

# ---- Your turn 9 ----
# Output:
#   Total value: 5550
import json

with open("stock.json", encoding="utf-8") as f:
    items = json.load(f)
print("Total value:", sum([p["price"] * p["stock"] for p in items]))
