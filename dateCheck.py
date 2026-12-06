from datetime import datetime
try:
    user=input("Enter a date in format DD/MM/YYYY:\n")
    date=datetime.strptime(user, "%d/%m/%Y")
    print("The date is valid.")
except ValueError:
    print("Error: The date is invalid.")
