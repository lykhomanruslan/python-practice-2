try:
    num1=int(input("Enter the first number:\n"))
    num2=int(input("Enter the second number:\n"))
    result=round(num1/num2, 2)
    print("The result is", result)
except ValueError:
    print("Error: both inputs should be numbers.")
except ZeroDivisionError:
    print(f"Error: {num1} cannot be divided by 0.")
