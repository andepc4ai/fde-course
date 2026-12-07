# Class 29: Recursion, explained simply
# Practice: try each task yourself, run the file, then check the answer in the video.

# ---- Practice 1: predict the output ----
# Hint: write out each call
# Predict the output first, then uncomment the lines and run.
# def f(n):
#     if n == 0:
#         return 0
#     return 2 + f(n - 1)
#
# print(f(3))

# ---- Practice 2: power(base, exp) ----
# Hint: base case, then base * power(...)
# power(base, exp): base multiplied by itself exp times,
# using recursion. power(2, 5) -> 32
# Base case: exp == 0 gives 1

# ---- Practice 3: deepest level ----
# Hint: max() of the children
# depth(node): how many levels deep a nested dict goes.
# A number is depth 0; a dict is 1 + its deepest child.
# {"A": {"B": 5}, "C": 2} -> 2

# ---- Practice 4: spot the bug ----
# Hint: what does the recursive case give back?
# This code has a bug. Uncomment it, run it, read the error, then fix it.
# def sum_to(n):
#     if n == 1:
#         return 1
#     n + sum_to(n - 1)
#
# print(sum_to(3))

# ---- Homework: A folder size report ----
# 1. folders = {"docs": {"cv.pdf": 120, "old": {"a.txt": 4}}, "photo.jpg": 900}
# 2. Write size(node): a file is its size; a folder is the sum of its contents
# 3. Print the total size and the size of "docs"
# 4. Print every folder with its size, indented; commit and push
