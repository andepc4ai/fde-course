# Lesson 1 demo: check a client's file before trusting it.
# Uses only Python's built-in libraries, so nothing extra to install.
import csv
import re
import sys
from collections import Counter

# Which file to check: the name we type after the program, or the default.
filename = sys.argv[1] if len(sys.argv) > 1 else "support_tickets.csv"

with open(filename, newline="", encoding="utf-8") as f:
    tickets = list(csv.DictReader(f))

print(f"File: {filename}")
print(f"Rows: {len(tickets)}")

# 1. Missing values: is any cell empty?
empty = [(t["ticket_id"], col) for t in tickets
         for col, value in t.items() if not (value or "").strip()]
print(f"Empty cells: {len(empty)} {empty}")

# 2. Duplicates: does any ticket ID appear twice?
id_counts = Counter(t["ticket_id"] for t in tickets)
duplicates = [tid for tid, n in id_counts.items() if n > 1]
print(f"Duplicate ticket IDs: {len(duplicates)} {duplicates}")

# 3. Date range: does the file cover the period the client told us?
dates = sorted(t["date"] for t in tickets)
print(f"Dates: {dates[0]} to {dates[-1]}")

# 4. Private data: is there a 10-digit phone number in any description?
phone = re.compile(r"\b\d{10}\b")
private = [t["ticket_id"] for t in tickets if phone.search(t["description"])]
print(f"Descriptions with a phone number: {len(private)} {private}")
