# billing/gst.py: GST helpers inside the billing package (Class 35).
def add_gst(amount, rate=0.18):
    return round(amount * (1 + rate), 2)
