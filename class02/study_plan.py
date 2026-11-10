# Lesson 2 demo: turn the course plan into your own study plan, week by week.
# Uses only Python's built-in libraries, so nothing extra to install.
import csv
import sys

# How many classes you will finish each week. Example: python study_plan.py 5
per_week = int(sys.argv[1]) if len(sys.argv) > 1 else 7

def week_of(class_number):
    # Classes 1 to per_week are week 1, the next per_week are week 2, and so on.
    return (class_number - 1) // per_week + 1

with open("course_plan.csv", newline="", encoding="utf-8") as f:
    modules = list(csv.DictReader(f))

print(f"Pace: {per_week} classes a week\n")
for m in modules:
    first, last = int(m["first_class"]), int(m["last_class"])
    print(f"Module {m['module']:>2}  {m['name']:<32} {last - first + 1:>3} classes  "
          f"week {week_of(first):>2} to {week_of(last):>2}")

total = int(modules[-1]["last_class"])
print(f"\nTotal: {total} classes in {week_of(total)} weeks")
