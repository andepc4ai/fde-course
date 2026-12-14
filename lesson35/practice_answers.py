"""Class 35 hands-on answers. Each block was run on its own; its real output is in the comment above it.
Run one block at a time (some answers stop with an error on purpose)."""

# ---- Your turn 1 ----
# Output:
#   153.94
import math
r = 7
print(round(math.pi * r * r, 2))

# ---- Your turn 2 ----
# Output:
#   7 8 8
from math import floor, ceil
print(floor(7.9), ceil(7.1), round(7.5))

# ---- Your turn 3 ----
# Output:
#   462.5 375.0 980
import statistics

sales = [450, 120, 980, 300]
print(statistics.mean(sales), statistics.median(sales), max(sales))

# ---- Your turn 4 ----
# Output:
#   Winner: Anil
import random

random.seed(42)
print("Winner:", random.choice(["Anil", "Sita", "Kiran", "Ravi"]))

# ---- Your turn 5 ----
# Output:
#   [('Pune', 3), ('Hyderabad', 2)]
from collections import Counter

cities = ["Pune", "Hyderabad", "Pune", "Chennai", "Pune", "Hyderabad"]
print(Counter(cities).most_common(2))

# ---- Your turn 6 ----
# Output:
#   GST on 1000: 180.0
import gst_tools

print("GST on 1000:", gst_tools.gst_part(1000))

# ---- Your turn 7 ----
# Output:
#   250 -> 295.0
#   750 -> 885.0
from gst_tools import add_gst

for amount in [250, 750]:
    print(amount, "->", add_gst(amount))

# ---- Your turn 8 ----
# Output:
#   __main__
print(__name__)

# ---- Your turn 9 ----
# Output:
#   oil      354.00
#   ghee     649.00
from billing.gst import add_gst
from billing.invoice import invoice_line

for item, amount in [("oil", 300), ("ghee", 550)]:
    print(invoice_line(item, add_gst(amount)))

# ---- Your turn 10 ----
# Output:
#   9.0
import math

print(math.sqrt(81))
