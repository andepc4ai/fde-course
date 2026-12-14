# Class 35: a bill report using our own module and the standard library.
import statistics
from collections import Counter

import gst_tools
from gst_tools import add_gst

items = [("rice", 120), ("oil", 300), ("rice", 60), ("ghee", 550)]
amounts = [price for name, price in items]
names = Counter([name for name, price in items])

print("Most bought:", names.most_common(1))
print("Average item:", statistics.mean(amounts))
print("Subtotal:", sum(amounts))
print("GST:", gst_tools.gst_part(sum(amounts)))
print("Total with GST:", add_gst(sum(amounts)))
