# Class 26: one billing function, many kinds of callers.
def make_bill(amount, discount=0, gst=18, items=None):
    if items is None:
        items = []
    after = amount - discount
    total = round(after + after * gst / 100, 2)
    return {"items": items, "total": total}

print(make_bill(1000))
print(make_bill(1000, discount=100))
print(make_bill(500, gst=5, items=["medicine"]))
print(make_bill(gst=12, amount=500, discount=50)["total"])
