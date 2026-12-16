"""Class 39 hands-on: OOP, Part 2: inheritance and encapsulation
Try each task yourself, then check practice_answers.py."""

# ---- Your turn 1 ----
# Your turn 1: predict the output, then run it.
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
# Your turn 2: Employee(name, salary) with pay() returning salary.
# Manager(Employee) adds bonus; pay() = super().pay() + bonus.
# Test: Manager("Ravi", 50000, 8000).pay()

# ---- Your turn 3 ----
# Your turn 3: predict the output, then run it.
class Item:
    pass
class Service(Item):
    pass

d = Service()
print(isinstance(d, Service), isinstance(d, Item))
print(isinstance(Item(), Service))

# ---- Your turn 4 ----
# Your turn 4: use the Customer and Order classes.
# orders = [Order(101, Customer("Kiran", "Pune")),
#           Order(102, Customer("Sita", "Chennai"))]
# Print each order number with its customer's city.

# ---- Your turn 5 ----
# Your turn 5: Student(name, marks) where marks is a property.
# The setter raises ValueError outside 0 to 100.
# Create with 87, then try s.marks = 120 and print the error.

# ---- Your turn 6 ----
# Your turn 6: Order(qty, price) with a read-only property total
# (qty * price). Print total, set qty = 5, print total again.

# ---- Your turn 7 ----
# Your turn 7: this crashes. Why? Fix it.
class Item:
    def __init__(self, name, price):
        self.name = name
        self.price = price

class Service(Item):
    def __init__(self, name, price, hours):
        super().__init__()
        self.hours = hours

print(Service("repair", 500, 2).name)

# ---- Homework ----
# 1. Vehicle(number, capacity): capacity property must be > 0
# 2. Bike(Vehicle) and Truck(Vehicle), each with cost(km)
# 3. Truck adds a fixed loading charge using super()
# 4. Loop over a mixed list, print each cost; commit and push
