# billing/invoice.py: one formatted invoice line (Class 35).
def invoice_line(item, amount):
    return f"{item:<6} {amount:>8.2f}"
