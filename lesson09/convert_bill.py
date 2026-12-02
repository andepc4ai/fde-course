# Class 9: convert text to numbers before doing maths.
rice = "370"          # values read from a file arrive as text
oil = "160"
sugar = "48.50"

total = int(rice) + int(oil) + float(sugar)
print("Total:", total)

items = 3
print("Items: " + str(items))

price = float("499")
print(price, type(price))

print(int(7.9))       # int() drops the decimal part
print(round(7.9))     # round() goes to the nearest whole number

is_active = "yes"
print(is_active == "yes")
