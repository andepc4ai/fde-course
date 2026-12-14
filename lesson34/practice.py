"""Class 34 hands-on: Files, Part 3: JSON files
Try each task yourself, then check practice_answers.py."""

# ---- Your turn 1 ----
# Your turn 1: predict the output, then run it.
import json
print(json.dumps({"ok": True, "n": None, "t": (1, 2)}))

# ---- Your turn 2 ----
# Your turn 2: text = '{"shop": "Ravi Stores", "city": "Pune", "open": true}'
# Use json.loads, then print the city and the open value.

# ---- Your turn 3 ----
# Your turn 3: save {"Ravi": 82, "Kiran": 74, "Arjun": 91} to marks.json.
# Load it back and print the average mark (1 decimal).

# ---- Your turn 4 ----
# Your turn 4: load marks.json (from Your turn 3), add "Sita": 88,
# save it again, then print the number of students.

# ---- Your turn 5 ----
# Your turn 5: save a list of 3 dicts with "name" and "price"
# to products.json. Load it and print the total price.

# ---- Your turn 6 ----
# Your turn 6: text = '{"user": "Ravi", "addresses":
#   [{"city": "Pune"}, {"city": "Hyderabad"}]}'
# Print the city of the second address.

# ---- Your turn 7 ----
# Your turn 7: this crashes. Why? Fix it.
import json
stock = {101: 40, 102: 25}
with open("stock.json", "w", encoding="utf-8") as f:
    json.dump(stock, f)
with open("stock.json", encoding="utf-8") as f:
    stock = json.load(f)
print(stock[101])

# ---- Your turn 8 ----
# Your turn 8: p = json.loads('{"name": "ghee", "price": 550}')
# Print p's discount with get(), using 0 as the default,
# then the final price.

# ---- Your turn 9 ----
# Your turn 9: cities = {"Pune", "Chennai", "Hyderabad"}
# Save it to cities.json (convert first!), then print the file.

# ---- Your turn 10 ----
# Your turn 10: try json.loads("") and catch json.JSONDecodeError.
# Print "Empty:" and the error message.

# ---- Homework ----
# 1. Save 3 contacts (name, phone, city) as a list in contacts.json
# 2. Load it, add a 4th contact, save it again
# 3. Print the names of contacts in one city
# 4. Handle a missing or empty file; commit and push
