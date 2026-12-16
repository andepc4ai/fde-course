"""Class 38 hands-on answers. Each block was run on its own; its real output is in the comment above it.
Run one block at a time (some answers stop with an error on purpose)."""

# ---- Your turn 1 ----
# Output:
#   Pune Chennai
class Customer:
    def __init__(self, name, city):
        self.name = name
        self.city = city

a = Customer("Anil", "Pune")
s = Customer("Sita", "Chennai")
print(a.city, s.city)

# ---- Your turn 2 ----
# Output:
#   rice
class Product:
    def __init__(self, name):
        self.name = name

p = Product("rice")
print(p.name)

# ---- Your turn 3 ----
# Output:
#   2 1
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
# Output:
#   insufficient balance | balance: 1500
class Account:
    def __init__(self, owner, balance):
        self.owner = owner
        self.balance = balance
    def deposit(self, amount):
        self.balance += amount
    def withdraw(self, amount):
        if amount > self.balance:
            raise ValueError("insufficient balance")
        self.balance -= amount

acc = Account("Ravi", 1000)
acc.deposit(500)
try:
    acc.withdraw(2000)
except ValueError as e:
    print(e, "| balance:", acc.balance)

# ---- Your turn 5 ----
# Output:
#   Ravi 84.7
class Student:
    def __init__(self, name, marks):
        self.name = name
        self.marks = marks

    def average(self):
        return round(sum(self.marks) / len(self.marks), 1)

s = Student("Ravi", [78, 85, 91])
print(s.name, s.average())

# ---- Your turn 6 ----
# Output:
#   rice 2400
class Product:
    def __init__(self, name, price, stock):
        self.name = name
        self.price = price
        self.stock = stock

    def value(self):
        return self.price * self.stock

shop = [Product("rice", 60, 40), Product("oil", 150, 10),
        Product("ghee", 550, 3)]
best = max(shop, key=lambda p: p.value())
print(best.name, best.value())

# ---- Your turn 7 ----
# Output:
#   50
class Product:
    def __init__(self, name, price, stock):
        self.name = name
        self.price = price
        self.stock = stock

shop = [Product("rice", 60, 40), Product("oil", 150, 10)]
by_name = {p.name: p for p in shop}
by_name["rice"].stock += 10
print(shop[0].stock)

# ---- Your turn 8 ----
# Output:
#   INV-103 has 2 items
class Invoice:
    def __init__(self, number):
        self.number = number
        self.items = []
    def add_item(self, name, qty, price):
        self.items.append((name, qty, price))
    def count(self):
        return len(self.items)

inv = Invoice("INV-103")
inv.add_item("rice", 2, 60)
inv.add_item("oil", 1, 150)
print(inv.number, "has", inv.count(), "items")
