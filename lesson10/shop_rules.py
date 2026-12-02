# Class 10: arithmetic, comparison and logical operators in a shop bill.
price = 1200
qty = 3
subtotal = price * qty
discount = subtotal * 10 / 100
total = subtotal - discount
print("Subtotal:", subtotal)
print("Discount:", discount)
print("Total:", total)

boxes = 25 // 6       # how many full boxes of 6
loose = 25 % 6        # how many items are left over
print("Boxes:", boxes, "Loose:", loose)

is_member = True
print("Free delivery:", total >= 3000 and is_member)
print("Pay later:", total > 5000 or is_member)
print("New customer:", not is_member)
