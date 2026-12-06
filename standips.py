import datetime
from datetime import datetime, timedelta
def next_standup_dates(start_date,n):
    for i in range(n):
        day_of_week=start_date.strftime("%w")
        if day_of_week==6 or day_of_week==0:
            continue
        next_date=start_date+timedelta(days=1)
        print(next_date)
    return next_date
print(next_standup_dates("03.11.2025", 10))
