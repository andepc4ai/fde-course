# Class 30: splitting bills from a messy client file, safely.
rows = ["1200,3", "850,2", "abc,2", "900,0", "600,"]
checked = 0

for row in rows:
    try:
        amount, people = row.split(",")
        share = int(amount) / int(people)
    except ValueError:
        print(f"{row:<7} -> bad number, skipped")
    except ZeroDivisionError:
        print(f"{row:<7} -> 0 people, skipped")
    else:
        print(f"{row:<7} -> {share:.2f} each")
    finally:
        checked += 1

print("Rows checked:", checked)
