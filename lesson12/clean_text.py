# Class 12: clean messy text from a client's file.
raw_name = "   rAVI kumar  "
raw_city = "HYDERABAD "
raw_amount = "Rs 1,250"
raw_line = "C1001,ravi kumar,Hyderabad,1250"

name = raw_name.strip().title()
city = raw_city.strip().title()
amount = int(raw_amount.replace("Rs", "").replace(",", "").strip())
print(name, "|", city, "|", amount)

parts = raw_line.split(",")
print(parts)
print(parts[1].title(), parts[3])

print(city.lower() == "hyderabad")
print(raw_line.count(","))
print(raw_line.startswith("C"))
print(" - ".join(["HYD", "2026", "00457"]))
