# Class 33: city-wise sales from a client's CSV export.
import csv
from pathlib import Path

HERE = Path(__file__).parent
totals = {}
with open(HERE / "orders.csv", newline="", encoding="utf-8") as f:
    for row in csv.DictReader(f):
        amount = int(row["qty"]) * int(row["price"])
        totals[row["city"]] = totals.get(row["city"], 0) + amount

OUT = HERE / "city_totals.csv"
with open(OUT, "w", newline="", encoding="utf-8") as f:
    writer = csv.writer(f)
    writer.writerow(["city", "total"])
    for city, total in sorted(totals.items()):
        writer.writerow([city, total])

for city, total in sorted(totals.items()):
    print(f"{city:<10} {total:>5}")
