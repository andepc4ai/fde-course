# Class 20: find the best and worst sales days with list tools.
days = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]
sales = [1200, 850, 0, 2300, 975, 1640, 0]

print("Highest:", max(sales), "on", days[sales.index(max(sales))])
print("Lowest:", min(sales))
print("Days with no sales:", sales.count(0))

ranked = sorted(sales, reverse=True)
print("Top 3 amounts:", ranked[:3])
print("Original order kept:", sales)

weekend = sales[5:]
print("Weekend total:", sum(weekend))
