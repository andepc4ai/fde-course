# Class 14: a simple calculator that asks the user for two numbers.
print("=== Simple Calculator ===")
a = float(input("Enter the first number: "))
b = float(input("Enter the second number: "))

print(f"{a} + {b} = {a + b}")
print(f"{a} - {b} = {a - b}")
print(f"{a} * {b} = {a * b}")
print(f"{a} / {b} = {a / b:.2f}")
print(f"{a} % {b} = {a % b}")
