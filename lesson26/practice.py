# Class 26: Functions, Part 2: default and keyword arguments
# Practice: try each task yourself, run the file, then check the answer in the video.

# ---- Practice 1: predict the output ----
# Hint: which defaults are used?
# Predict the output first, then uncomment the lines and run.
# def price(base, tax=10, off=0):
#     return base + tax - off
#
# print(price(100), price(100, off=5), price(100, 20, 5))

# ---- Practice 2: write send_reminder() ----
# Hint: two defaults, one f-string
# send_reminder(name, day="tomorrow", channel="SMS")
# returns: "Reminder for Ravi, tomorrow, by SMS"
# Call it with only a name, then with channel="WhatsApp".

# ---- Practice 3: make it safe ----
# Hint: use the None pattern
def add_tag(tag, tags=[]):
    tags.append(tag)
    return tags
# Fix it so each call gets its own list.

# ---- Practice 4: spot the bug ----
# Hint: read the parameter names
# This code has a bug. Uncomment it, run it, read the error, then fix it.
# def make_bill(amount, discount=0, gst=18):
#     return amount - discount
#
# print(make_bill(1000, tax=5))

# ---- Homework: A car wash booking function ----
# 1. book_slot(customer, date, time="10:00", city="Hyderabad", notes=None)
# 2. If notes is None, use a new empty list
# 3. Return a dict with all five values
# 4. Call it 3 ways with keyword arguments; commit and push
