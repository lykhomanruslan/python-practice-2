user1=int(input("Enter the first number: "))
user2=int(input("Enter the second number: "))
user3=int(input("Enter the third number: "))
if user1>user2 and user1>user3:
    print("Number 1 is the greatest")
elif user2>user1 and user2>user3:
    print("Number 2 is the greatest")
elif user3>user1 and user3>user2:
    print("Number 3 is the greatest")
elif user2==user1==user3:
    print("All three numbers are equal")
