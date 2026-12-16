"""Class 39 hands-on answers. Each block was run on its own; its real output is in the comment above it.
Run one block at a time (some answers stop with an error on purpose)."""

# ---- Your turn 1 ----
# Output:
#   A B A
class A:
    def hello(self):
        return "A"
class B(A):
    def hello(self):
        return "B"
class C(A):
    pass

print(A().hello(), B().hello(), C().hello())

# ---- Your turn 2 ----
# Output:
#   58000
class Employee:
    def __init__(self, name, salary):
        self.name = name
        self.salary = salary
    def pay(self):
        return self.salary

class Manager(Employee):
    def __init__(self, name, salary, bonus):
        super().__init__(name, salary)
        self.bonus = bonus
    def pay(self):
        return super().pay() + self.bonus

print(Manager("Ravi", 50000, 8000).pay())

# ---- Your turn 3 ----
# Output:
#   True True
#   False
class Item:
    pass
class Service(Item):
    pass

d = Service()
print(isinstance(d, Service), isinstance(d, Item))
print(isinstance(Item(), Service))

# ---- Your turn 4 ----
# Output:
#   101 Pune
#   102 Chennai
class Customer:
    def __init__(self, name, city):
        self.name = name
        self.city = city

class Order:
    def __init__(self, number, customer):
        self.number = number
        self.customer = customer

orders = [Order(101, Customer("Kiran", "Pune")),
          Order(102, Customer("Sita", "Chennai"))]
for o in orders:
    print(o.number, o.customer.city)

# ---- Your turn 5 ----
# Output:
#   bad marks: 120 | still 87
class Student:
    def __init__(self, name, marks):
        self.name = name
        self.marks = marks
    @property
    def marks(self):
        return self._marks
    @marks.setter
    def marks(self, value):
        if not 0 <= value <= 100:
            raise ValueError(f"bad marks: {value}")
        self._marks = value

s = Student("Ravi", 87)
try:
    s.marks = 120
except ValueError as e:
    print(e, "| still", s.marks)

# ---- Your turn 6 ----
# Output:
#   120
#   300
class Order:
    def __init__(self, qty, price):
        self.qty = qty
        self.price = price
    @property
    def total(self):
        return self.qty * self.price

o = Order(2, 60)
print(o.total)
o.qty = 5
print(o.total)

# ---- Your turn 7 ----
# Output:
#   repair
class Item:
    def __init__(self, name, price):
        self.name = name
        self.price = price

class Service(Item):
    def __init__(self, name, price, hours):
        super().__init__(name, price)
        self.hours = hours

print(Service("repair", 500, 2).name)
