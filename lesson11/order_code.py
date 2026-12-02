# Class 11: pick parts of an order code with indexing and slicing.
code = "HYD-2026-00457"

print(len(code))         # how many characters
print(code[0])           # first character
print(code[-1])          # last character
print(code[0:3])         # city: positions 0, 1, 2
print(code[4:8])         # year
print(code[-5:])         # order number: the last 5 characters
print(code[:3] + "/" + code[-5:])
print(code[::-1])        # the whole code, reversed
