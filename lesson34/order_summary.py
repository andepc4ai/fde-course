# Class 34: order totals from a client's JSON export.
import json
from pathlib import Path

HERE = Path(__file__).parent
with open(HERE / "orders.json", encoding="utf-8") as f:
    orders = json.load(f)

summary = {"orders": len(orders), "unpaid": [], "totals": {}}
for order in orders:
    bill = sum([i["qty"] * i["price"] for i in order["items"]])
    summary["totals"][str(order["id"])] = bill
    if not order["paid"]:
        summary["unpaid"].append(order["customer"]["name"])

with open(HERE / "summary.json", "w", encoding="utf-8") as f:
    json.dump(summary, f, indent=2)

print(json.dumps(summary, indent=2))
