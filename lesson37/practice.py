"""Class 37 hands-on: Dates, times and time zones (IST vs UTC)
Try each task yourself, then check practice_answers.py."""

# ---- Your turn 1 ----
# Your turn 1: make date(2027, 1, 26) and print
# its full weekday name with strftime("%A").

# ---- Your turn 2 ----
# Your turn 2: predict the output, then run it.
from datetime import date, timedelta

d = date(2026, 12, 30) + timedelta(days=5)
print(d, d.year)

# ---- Your turn 3 ----
# Your turn 3: start = date(2026, 12, 1); the trial lasts 14 days.
# today = date(2026, 12, 20). Print "Expired" and how many days ago,
# or "Active".

# ---- Your turn 4 ----
# Your turn 4: count the working days (Mon-Fri) from
# date(2026, 12, 14) to date(2026, 12, 20), both included.

# ---- Your turn 5 ----
# Your turn 5: an invoice is dated "15/11/2026" (day first).
# Payment is due in 30 days. Print the due date
# in the same dd/mm/yyyy format.

# ---- Your turn 6 ----
# Your turn 6: predict the output, then run it.
dates = ["2027-01-05", "2026-12-28", "2026-12-15"]
print(sorted(dates))

# ---- Your turn 7 ----
# Your turn 7: no error, but this is not 9 December. Why? Fix it.
from datetime import datetime

d = datetime.strptime("09/12/2026", "%d/%M/%Y")
print(d)

# ---- Your turn 8 ----
# Your turn 8: an API sends "2026-12-09T22:10:00+00:00".
# Print the date and time in IST as YYYY-MM-DD HH:MM.

# ---- Your turn 9 ----
# Your turn 9: closing = datetime(2026, 12, 9, 21, 30, tzinfo=IST).
# Print it in UTC with .astimezone(timezone.utc).

# ---- Your turn 10 ----
# Your turn 10: stamps = ["2026-12-09T10:00:00+00:00",
#   "2026-12-09T19:30:00+00:00", "2026-12-10T02:00:00+00:00"]
# Count orders per IST date (Counter or a dict).

# ---- Homework ----
# 1. 5 invoices: number and date as "dd/mm/yyyy"
# 2. Parse each date; add 30 days for the due date
# 3. With a fixed today, print the overdue ones and by how many days
# 4. Convert one UTC time to IST; commit and push
