"""Class 35 hands-on: Modules and packages
Try each task yourself, then check practice_answers.py."""

# ---- Your turn 1 ----
# Your turn 1: area of a circle = pi * r * r.
# Use math.pi with r = 7 and print it rounded to 2 decimals.

# ---- Your turn 2 ----
# Your turn 2: predict the output, then run it.
from math import floor, ceil
print(floor(7.9), ceil(7.1), round(7.5))

# ---- Your turn 3 ----
# Your turn 3: sales = [450, 120, 980, 300]
# Print the mean and median (statistics module) and max(sales).

# ---- Your turn 4 ----
# Your turn 4: random.seed(42), then pick a lucky-draw winner
# from ["Anil", "Sita", "Kiran", "Ravi"] with random.choice.

# ---- Your turn 5 ----
# Your turn 5: cities = ["Pune", "Hyderabad", "Pune",
#                     "Chennai", "Pune", "Hyderabad"]
# Use collections.Counter to print the top 2 cities.

# ---- Your turn 6 ----
# Your turn 6: import gst_tools and print the GST part
# of 1000 rupees with gst_tools.gst_part().

# ---- Your turn 7 ----
# Your turn 7: from gst_tools import add_gst.
# Print the bill with GST for 250 and for 750.

# ---- Your turn 8 ----
# Your turn 8: predict the output, then run this file directly.
print(__name__)

# ---- Your turn 9 ----
# Your turn 9: use billing.gst and billing.invoice to print
# invoice lines for oil (300) and ghee (550), with GST added.

# ---- Your turn 10 ----
# Your turn 10: this crashes. Why? Fix it.
import math

print(sqrt(81))

# ---- Homework ----
# 1. Create shop_tools.py with discount() and add_gst()
# 2. Add a test under if __name__ == "__main__":
# 3. In shop.py, import it; bill 3 items with 10% off and GST
# 4. Average with statistics.mean; commit and push
