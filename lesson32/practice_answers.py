"""Class 32 hands-on answers. Each block was run on its own; its real output is in the comment above it.
Run one block at a time (some answers stop with an error on purpose)."""

# ---- Your turn 1 ----
# Output:
#   saved
with open("me.txt", "w", encoding="utf-8") as f:
    f.write("Name: Ravi\n")
    f.write("City: Hyderabad\n")
print("saved")

# ---- Your turn 2 ----
# Output:
#   3 c
with open("t.txt", "w", encoding="utf-8") as f:
    f.write("a\nb\n")
with open("t.txt", "a", encoding="utf-8") as f:
    f.write("c\n")
with open("t.txt", encoding="utf-8") as f:
    lines = f.read().splitlines()
print(len(lines), lines[-1])

# ---- Your turn 3 ----
# Output:
#   Shop: Ravi Stores
#   Total: 750
with open("bill.txt", "w", encoding="utf-8") as f:
    print("Shop:", "Ravi Stores", file=f)
    print("Total:", 750, file=f)
with open("bill.txt", encoding="utf-8") as f:
    print(f.read(), end="")

# ---- Your turn 4 ----
# Output:
#   3 items: ['milk', 'bread', 'eggs']
shop = ["milk", "bread", "eggs"]
with open("shop.txt", "w", encoding="utf-8") as f:
    for item in shop:
        f.write(item + "\n")
with open("shop.txt", encoding="utf-8") as f:
    back = f.read().splitlines()
print(len(back), "items:", back)

# ---- Your turn 5 ----
# Output:
#   items=4
#   total=1060
items, total = 4, 1060
with open("stats.txt", "w", encoding="utf-8") as f:
    f.write(f"items={items}\n")
    f.write(f"total={total}\n")
with open("stats.txt", encoding="utf-8") as f:
    print(f.read(), end="")

# ---- Your turn 6 ----
# Output:
#   6 words
with open("words.txt", "w", encoding="utf-8") as f:
    f.write("Python files are easy to learn\n")
with open("words.txt", encoding="utf-8") as f:
    words = f.read().split()
print(len(words), "words")

# ---- Your turn 7 ----
# Output:
#   2 error: price missing
with open("app_log.txt", "w", encoding="utf-8") as f:
    f.write("start\nerror: price missing\ndone\n")
with open("app_log.txt", encoding="utf-8") as f:
    for n, line in enumerate(f, start=1):
        if "error" in line:
            print(n, line.strip())

# ---- Your turn 8 ----
# Output:
#   settings.txt not found, using 18
#   GST rate: 18
gst = None
try:
    with open("settings.txt", encoding="utf-8") as f:
        gst = int(f.read().strip())
except FileNotFoundError:
    print("settings.txt not found, using 18")
    gst = 18
print("GST rate:", gst)

# ---- Your turn 9 ----
# Output:
#   me.txt exists, kept it
try:
    with open("me.txt", "x", encoding="utf-8") as f:
        f.write("new\n")
except FileExistsError:
    print("me.txt exists, kept it")

# ---- Your turn 10 ----
# Output:
#   first line: milk
from pathlib import Path

p = Path("shop.txt")
if p.exists():
    print("first line:", p.read_text(encoding="utf-8").splitlines()[0])
else:
    print("no file")

# ---- Your turn 11 ----
# Output:
#   Dal: ₹90
with open("dal.txt", "w", encoding="utf-8") as f:
    f.write("Dal: ₹90\n")
with open("dal.txt", encoding="utf-8") as f:
    print(f.read(), end="")
