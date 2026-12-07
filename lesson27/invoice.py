# Class 27: an invoice with *args, **kwargs and scope.
GST_RATE = 18
invoices_made = 0

def invoice(customer, *prices, **extras):
    global invoices_made
    invoices_made += 1
    subtotal = sum(prices)
    total = round(subtotal + subtotal * GST_RATE / 100, 2)
    bill = {"customer": customer, "items": len(prices), "total": total}
    bill.update(extras)
    return bill

print(invoice("Ravi", 60, 150, 110, city="Hyderabad"))
basket = [550, 110]
print(invoice("Sita", *basket, coupon="FEST50", slot="evening"))
print("Invoices made:", invoices_made)
