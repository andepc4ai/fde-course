# Class 40: a product list as dataclasses: print, sort, compare and save.
import json
from dataclasses import dataclass, asdict

@dataclass(order=True)
class Product:
    price: float
    name: str
    stock: int = 0

    def __str__(self):
        return f"{self.name:<5} Rs {self.price:>6.2f}  x{self.stock}"

items = [Product(150, "oil", 10), Product(60, "rice", 40),
         Product(550, "ghee", 3)]

for p in sorted(items):
    print(p)
print(items[1] == Product(60, "rice", 40))
with open("stock.json", "w", encoding="utf-8") as f:
    json.dump([asdict(p) for p in items], f)
print(asdict(items[1]))
