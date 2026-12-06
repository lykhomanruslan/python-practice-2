from datetime import datetime
now=datetime.now()
formatted=now.strftime("%d-%m-%Y %H:%M")
print(f"The current date and time is {formatted}")
