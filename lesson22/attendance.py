# Class 22: tuples for fixed records, sets for unique values.
monday = ["Ravi", "Kiran", "Sita", "Ravi", "Arjun"]
tuesday = ["Kiran", "Meena", "Sita"]

present_mon = set(monday)
present_tue = set(tuesday)
print("Unique on Monday:", len(present_mon))
print("Both days:", sorted(present_mon & present_tue))
print("Either day:", sorted(present_mon | present_tue))
print("Only Monday:", sorted(present_mon - present_tue))

batch = ("FDE-01", "Hyderabad", 2026)
code, city, year = batch
print(f"Batch {code} in {city}, {year}")
