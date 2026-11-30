# Class 8: the four basic data types and how to check them.
students = 42            # int: whole number
fee = 1499.50            # float: number with a decimal point
course = "FDE Course"    # str: text, inside quotes
is_free = True           # bool: True or False

print(students, type(students))
print(fee, type(fee))
print(course, type(course))
print(is_free, type(is_free))

# Division with / always gives a float.
print(10 / 2)
# // gives a whole-number answer; % gives the remainder.
print(10 // 3, 10 % 3)

# Floats are stored in binary, so some decimals are not exact.
print(0.1 + 0.2)
print(round(0.1 + 0.2, 2))

# A comparison gives a bool.
print(students > 40)
