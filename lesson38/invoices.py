# Class 38: a client's invoices as objects.
class Invoice:
    gst_rate = 0.18

    def __init__(self, number, customer):
        self.number = number
        self.customer = customer
        self.items = []

    def add_item(self, name, qty, price):
        self.items.append((name, qty, price))

    def total(self):
        sub = sum([qty * price for name, qty, price in self.items])
        return round(sub * (1 + self.gst_rate), 2)

first = Invoice("INV-101", "Lakshmi Stores")
first.add_item("rice", 2, 60)
first.add_item("oil", 1, 150)
second = Invoice("INV-102", "Sai Traders")
second.add_item("ghee", 1, 550)
second.add_item("dal", 2, 90)

for inv in [first, second]:
    print(f"{inv.number}: {inv.customer}, Rs {inv.total()}")
