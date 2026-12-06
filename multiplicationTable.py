user1=int(input("Enter an integer:\n"))
print(f"The multiplication table of {user1} is:")
k=0
while k<10:
    k=k+1
    print(str(user1) + " x " + str(k) + " = " + str(user1*k))
