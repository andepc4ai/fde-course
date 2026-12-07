# Class 27: Functions, Part 3: *args, **kwargs and scope
# Practice: try each task yourself, run the file, then check the answer in the video.

# ---- Practice 1: predict the output ----
# Hint: where does each value go?
# Predict the output first, then uncomment the lines and run.
# def f(a, *rest, **opts):
#     print(a, rest, opts)
#
# f(1, 2, 3, x=4)

# ---- Practice 2: average(*marks) ----
# Hint: check len() before dividing
# average(*marks): the average of all marks,
# or 0 if no marks are given.
# Test: average(72, 90, 81) and average()

# ---- Practice 3: profile(name, **info) ----
# Hint: loop over info.items()
# profile(name, **info) prints the name,
# then each detail as  key: value
# Call it with city and language.

# ---- Practice 4: spot the bug ----
# Hint: is count local or global here?
# This code has a bug. Uncomment it, run it, read the error, then fix it.
# count = 0
# def add_one():
#     count = count + 1
# add_one()

# ---- Homework: Your own invoice() ----
# 1. invoice(customer, *prices, **extras) returns a dict
# 2. Include customer, item count, total and every extra
# 3. Call it once with prices, once with *a_list
# 4. Print both results; commit and push
