# Class 32: saving a daily sales summary to text files.
sales = ["rice,120", "oil,300", "dal,90", "ghee,550"]

with open("sales.txt", "w", encoding="utf-8") as f:
    for row in sales:
        f.write(row + "\n")

total = 0
with open("sales.txt", encoding="utf-8") as f:
    for line in f:
        item, amount = line.strip().split(",")
        total += int(amount)

with open("summary.txt", "w", encoding="utf-8") as f:
    f.write(f"Items sold: {len(sales)}\n")
    f.write(f"Total: Rs {total}\n")

with open("run_log.txt", "a", encoding="utf-8") as f:
    f.write("summary written\n")

with open("summary.txt", encoding="utf-8") as f:
    print(f.read(), end="")
