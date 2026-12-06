import datetime
from datetime import datetime, timedelta
def next_standup_dates(start_date,n):
    converted_date=datetime.strptime(start_date, "%d.%m.%Y")
    while len(clear_list)<n:
        list_of_dates=[]
        clear_list=[]
        for i in range(n):
            next_day=converted_date+timedelta(days=i)
            day_of_week=int(next_day.strftime("%w"))
            if day_of_week==6:
                date=converted_date+timedelta(days=i+2)
            elif day_of_week==0:
                date=converted_date+timedelta(days=i+1)
            else:
                date=converted_date+timedelta(days=i)
            result_date=date.strftime("%d.%m.%Y")
            list_of_dates.append(result_date)
        for k in list_of_dates:
            if k in clear_list:
                continue
            else:
                clear_list.append(k)
    for x in clear_list:
        print(x)
