"""Class 37 hands-on answers. Each block was run on its own; its real output is in the comment above it.
Run one block at a time (some answers stop with an error on purpose)."""

# ---- Your turn 1 ----
# Output:
#   Tuesday
from datetime import date

d = date(2027, 1, 26)
print(d.strftime("%A"))

# ---- Your turn 2 ----
# Output:
#   2027-01-04 2027
from datetime import date, timedelta

d = date(2026, 12, 30) + timedelta(days=5)
print(d, d.year)

# ---- Your turn 3 ----
# Output:
#   Expired 5 days ago
from datetime import date, timedelta

start = date(2026, 12, 1)
today = date(2026, 12, 20)
end = start + timedelta(days=14)
if end < today:
    print("Expired", (today - end).days, "days ago")
else:
    print("Active")

# ---- Your turn 4 ----
# Output:
#   Working days: 5
from datetime import date, timedelta

d = date(2026, 12, 14)
count = 0
while d <= date(2026, 12, 20):
    if d.weekday() < 5:
        count += 1
    d += timedelta(days=1)
print("Working days:", count)

# ---- Your turn 5 ----
# Output:
#   15/12/2026
from datetime import datetime, timedelta

invoice = datetime.strptime("15/11/2026", "%d/%m/%Y")
due = invoice + timedelta(days=30)
print(due.strftime("%d/%m/%Y"))

# ---- Your turn 6 ----
# Output:
#   ['2026-12-15', '2026-12-28', '2027-01-05']
dates = ["2027-01-05", "2026-12-28", "2026-12-15"]
print(sorted(dates))

# ---- Your turn 7 ----
# Output:
#   2026-12-09 00:00:00
from datetime import datetime

d = datetime.strptime("09/12/2026", "%d/%m/%Y")
print(d)

# ---- Your turn 8 ----
# Output:
#   2026-12-10 03:40
from datetime import datetime, timedelta, timezone

IST = timezone(timedelta(hours=5, minutes=30), "IST")
t = datetime.fromisoformat("2026-12-09T22:10:00+00:00")
print(t.astimezone(IST).strftime("%Y-%m-%d %H:%M"))

# ---- Your turn 9 ----
# Output:
#   2026-12-09 16:00:00+00:00
from datetime import datetime, timedelta, timezone

IST = timezone(timedelta(hours=5, minutes=30), "IST")
closing = datetime(2026, 12, 9, 21, 30, tzinfo=IST)
print(closing.astimezone(timezone.utc))

# ---- Your turn 10 ----
# Output:
#   2026-12-09 1
#   2026-12-10 2
from datetime import datetime, timedelta, timezone
from collections import Counter

IST = timezone(timedelta(hours=5, minutes=30), "IST")
stamps = ["2026-12-09T10:00:00+00:00", "2026-12-09T19:30:00+00:00", "2026-12-10T02:00:00+00:00"]
days = [datetime.fromisoformat(s).astimezone(IST).date() for s in stamps]
for day, n in sorted(Counter(days).items()):
    print(day, n)
