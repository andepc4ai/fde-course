# Class 24: reading a nested order from an API response.
import json

text = """{"id": "ORD-1042",
 "customer": {"name": "Ravi", "city": "Hyderabad"},
 "items": [{"name": "rice", "qty": 2, "price": 60},
           {"name": "oil", "qty": 1, "price": 150}]}"""
order = json.loads(text)

print("Order:", order["id"], "for", order["customer"]["name"])
total = 0
for item in order["items"]:
    line = item["qty"] * item["price"]
    total += line
    print(f"{item['name']:<5} {item['qty']} x {item['price']:>3} = {line:>4}")
print("Total:", total)
print("Phone:", order["customer"].get("phone", "not given"))
