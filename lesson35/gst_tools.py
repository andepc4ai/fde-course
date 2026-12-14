# gst_tools.py: small helpers for GST bills (Class 35).
GST_RATE = 0.18

def add_gst(amount, rate=GST_RATE):
    return round(amount * (1 + rate), 2)

def gst_part(amount, rate=GST_RATE):
    return round(amount * rate, 2)

if __name__ == "__main__":
    print("Testing gst_tools:", add_gst(100))
