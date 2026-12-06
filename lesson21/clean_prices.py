# Class 21: clean a messy price list with list comprehensions.
raw = [" 120", "49.5 ", "", "abc", "300", " 75 "]

cleaned = [text.strip() for text in raw]
valid = [text for text in cleaned if text.replace(".", "", 1).isdigit()]
prices = [float(text) for text in valid]
with_gst = [round(p * 1.18, 2) for p in prices]
labels = ["high" if p >= 100 else "low" for p in prices]

print("Cleaned:", cleaned)
print("Valid:", valid)
print("Prices:", prices)
print("With 18% GST:", with_gst)
print("Labels:", labels)
