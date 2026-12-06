user=int(input("Enter a number: \n"))
if user<0 and user%2==0:
    print("This is a negative even number.")
elif user>0 and user%2!=0:
    print("This is a positive odd number.")
elif user>0 and user%2==0:
    print("This is a positive even number.")
elif user<0 and user%2!=0:
    print("This is a negative odd number.")
elif user==0:
    print("This is zero, which is an even number.")
