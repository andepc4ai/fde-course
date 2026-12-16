# Class 37: order times from a UTC API, shown in Indian time.
from datetime import datetime, timedelta, timezone

IST = timezone(timedelta(hours=5, minutes=30), "IST")
check_time = datetime(2026, 12, 11, 18, 0, tzinfo=IST)

orders = {"A101": "2026-12-08T04:15:00+00:00",
          "A102": "2026-12-09T18:45:00+00:00",
          "A103": "2026-12-10T09:30:00+00:00"}

for order_id, stamp in orders.items():
    placed = datetime.fromisoformat(stamp).astimezone(IST)
    due = placed + timedelta(days=2)
    status = "LATE" if due < check_time else "on time"
    when = placed.strftime("%d %b %I:%M %p")
    print(f"{order_id}  placed {when}  due {due:%d %b}  {status}")
