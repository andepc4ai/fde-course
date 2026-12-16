"""Class 40 hands-on: OOP, Part 3: special methods and dataclasses
Try each task yourself, then check practice_answers.py."""

# ---- Your turn 1 ----
# Your turn 1: Order(number, amount). Add __str__ so that
# print(Order(101, 450)) shows: Order 101: Rs 450.00

# ---- Your turn 2 ----
# Your turn 2: this prints a line, then crashes. Why? Fix it.
class Product:
    def __init__(self, name):
        self.name = name
    def __str__(self):
        print(f"Product: {self.name}")

print(Product("rice"))

# ---- Your turn 3 ----
# Your turn 3: Customer(name, phone). Two customers are equal when
# the phone numbers match. Test:
# Customer("Ravi", "98480") == Customer("Ravi K", "98480")

# ---- Your turn 4 ----
# Your turn 4: Playlist with a songs list, add(title), and __len__.
# Add 3 songs and print len(playlist).

# ---- Your turn 5 ----
# Your turn 5: predict the output, then run it.
from dataclasses import dataclass

@dataclass
class Point:
    x: int
    y: int

print(Point(1, 2) == Point(1, 2), Point(1, 2))

# ---- Your turn 6 ----
# Your turn 6: @dataclass Transaction(amount: float, kind: str).
# __post_init__ raises ValueError when amount <= 0.
# Try Transaction(0, "credit") and print the error.

# ---- Your turn 7 ----
# Your turn 7: @dataclass(order=True) Employee(salary, name).
# Sort [Employee(52000, "Kiran"), Employee(48000, "Ravi")]
# and print the names, lowest salary first.

# ---- Your turn 8 ----
# Your turn 8: @dataclass Order(city: str, amount: int).
# orders = [Order("Pune", 450), Order("Chennai", 300)]
# Print json.dumps of the list, using asdict.

# ---- Your turn 9 ----
# Your turn 9: run stock_list.py first. Then read stock.json
# with json.load and print the total of price * stock.

# ---- Homework ----
# 1. Transaction dataclass: amount, kind, note (default "")
# 2. __post_init__ rejects amounts of 0 or less
# 3. Sort 5 transactions by amount and print them
# 4. Save them as JSON with asdict; commit and push
