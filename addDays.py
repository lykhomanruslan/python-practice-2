from datetime import datetime, timedelta
input_date=input("Enter a date:\n")
add_day=int(input("Enter the number of days:\n"))
object_date=datetime.strptime(input_date, "%d.%m.%Y")
future_date=object_date+timedelta(days=add_day)
new_date=future_date.strftime("%d.%m.%Y")
print("The new date is:", new_date)
