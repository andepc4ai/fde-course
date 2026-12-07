# Class 30: Errors and exceptions: try, except and finally
# Practice: try each task yourself, run the file, then check the answer in the video.

# ---- Practice 1: predict the output ----
# Hint: which letters print?
# Predict the output first, then uncomment the lines and run.
# try:
#     print("A")
#     x = int("5") / 0
#     print("B")
# except ZeroDivisionError:
#     print("C")
# else:
#     print("D")
# finally:
#     print("E")

# ---- Practice 2: safe average ----
# Hint: try float() for each value
# average(values): the average of the numbers in a list of text,
# skipping anything that is not a number.
# average(["10", "x", "20"]) -> 15.0

# ---- Practice 3: look up safely ----
# Hint: except KeyError
# stock = {"rice": 40, "dal": 25}
# For each name in ["rice", "ghee"], print its stock,
# or "ghee not found" using try / except KeyError.

# ---- Practice 4: spot the bug ----
# Hint: does total exist after the error?
# This code has a bug. Uncomment it, run it, read the error, then fix it.
# try:
#     total = int("abc")
# except ValueError:
#     print("bad input")
# print(total + 18)

# ---- Homework: A safe order importer ----
# 1. rows = ["rice,2,60", "oil,x,150", "dal,1,", "ghee,1,550"]
# 2. Split each row into name, qty, price and add qty * price
# 3. Catch ValueError; print each skipped row and why
# 4. Print the total, good rows and skipped rows; commit and push
