# Class 39: payment types with inheritance and a checked amount.
class Payment:
    def __init__(self, ref, amount):
        self.ref = ref
        self.amount = amount

    @property
    def amount(self):
        return self._amount
    @amount.setter
    def amount(self, value):
        if value <= 0:
            raise ValueError(f"{self.ref}: amount must be positive")
        self._amount = value
    def fee(self):
        return 0

class CardPayment(Payment):
    def fee(self):
        return round(self.amount * 0.02, 2)

for p in [Payment("P1", 1200), CardPayment("P2", 2500)]:
    print(p.ref, type(p).__name__, p.amount - p.fee())
try:
    CardPayment("P3", -50)
except ValueError as e:
    print("Rejected:", e)
