# Class 25: billing rules written once, as functions.
def line_total(qty, price):
    return qty * price

def discount(amount, percent):
    return amount - amount * percent / 100

def add_gst(amount, rate):
    tax = amount * rate / 100
    return round(amount + tax, 2)

subtotal = line_total(2, 60) + line_total(1, 150)
after = discount(subtotal, 10)
print("Subtotal:", subtotal)
print("After 10% off:", after)
print("With 18% GST:", add_gst(after, 18))
