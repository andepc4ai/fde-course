"""Class 38 hands-on: OOP, Part 1: classes, objects and methods
Try each task yourself, then check practice_answers.py."""

# ---- Your turn 1 ----
# Your turn 1: class Customer with __init__(self, name, city).
# Create Customer("Anil", "Pune") and Customer("Sita", "Chennai")
# and print both cities.

# ---- Your turn 2 ----
# Your turn 2: this crashes. Why? Fix it.
class Product:
    def _init_(self, name):
        self.name = name

p = Product("rice")
print(p.name)

# ---- Your turn 3 ----
# Your turn 3: predict the output, then run it.
class Tally:
    def __init__(self):
        self.n = 0
    def add(self):
        self.n += 1

a = Tally()
b = Tally()
a.add()
a.add()
b.add()
print(a.n, b.n)

# ---- Your turn 4 ----
# Your turn 4: Account(owner, balance) with deposit(amount) and
# withdraw(amount). withdraw raises ValueError if the balance
# is too low. Start at 1000, deposit 500, try to withdraw 2000.

# ---- Your turn 5 ----
# Your turn 5: Student(name, marks), where marks is a list.
# Method average() returns the average, rounded to 1 place.
# Test: Student("Ravi", [78, 85, 91]).average()

# ---- Your turn 6 ----
# Your turn 6: shop = [Product("rice", 60, 40), Product("oil", 150, 10),
#   Product("ghee", 550, 3)], with a value() method.
# Print the name of the product with the highest value() (max + key).

# ---- Your turn 7 ----
# Your turn 7: shop = [Product("rice", 60, 40), Product("oil", 150, 10)]
# Build by_name = {name: product}, add 10 to by_name["rice"].stock,
# then print shop[0].stock.

# ---- Your turn 8 ----
# Your turn 8: class Invoice with __init__(self, number) and an empty
# items list, add_item(name, qty, price), and count() that returns
# the number of items. Add 2 items and print count().

# ---- Homework ----
# 1. Book(title, author, copies) with borrow() and give_back()
# 2. borrow() raises ValueError when no copies are left
# 3. 3 books in a list; borrow and return a few
# 4. Print each title and copies left; commit and push
