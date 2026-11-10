# Lesson 1 demo: what an FDE does with a client's data on day one.
# Uses only Python's built-in libraries, so nothing extra to install.
import csv
from collections import Counter

# 1. Listen: the client says "we get too many complaints, but we don't know which ones matter".
# 2. Connect: read the file the client sent us.
with open("support_tickets.csv", newline="", encoding="utf-8") as f:
    tickets = list(csv.DictReader(f))

print(f"Total tickets: {len(tickets)}\n")

# 3. Build: count complaints by category, branch and problem.
by_category = Counter(t["category"] for t in tickets)
by_branch = Counter(t["branch"] for t in tickets)
top_issues = Counter(t["description"] for t in tickets)

print("Tickets by category:")
for category, count in by_category.most_common():
    print(f"  {category:<10} {count}")

print("\nTickets by branch:")
for branch, count in by_branch.most_common():
    print(f"  {branch:<10} {count}")

print("\nTop 3 repeated problems:")
for issue, count in top_issues.most_common(3):
    print(f"  {count} x {issue}")
