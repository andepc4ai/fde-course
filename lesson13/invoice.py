# Class 13: a neat invoice with f-strings.
shop = "Sri Sai Kirana Store"
customer = "Ravi Kumar"
rice = 1499.5
oil = 160
sugar = 48.5
total = rice + oil + sugar
gst = total * 5 / 100

print(f"{shop:^36}")
print("-" * 36)
print(f"Customer: {customer}")
print(f"{'Rice 25 kg':<20}{rice:>16,.2f}")
print(f"{'Oil 1 litre':<20}{oil:>16,.2f}")
print(f"{'Sugar 1 kg':<20}{sugar:>16,.2f}")
print("-" * 36)
print(f"{'Total':<20}{total:>16,.2f}")
print(f"{'GST 5%':<20}{gst:>16,.2f}")
print(f"{'Grand total':<20}{total + gst:>16,.2f}")
