user1=float(input("Input x1: "))
user2=float(input("Input x2: "))
user3=float(input("Input y1: "))
user4=float(input("Input y2: "))
if user1==user2:
    print("This slope is a \"vertical line\".")
elif (user4-user3)/(user2-user1)>0:
    print("This slope is a \"positive slope\".")
elif (user4-user3)/(user2-user1)<0:
    print("This slope is a \"negative slope\".")
elif (user4-user3)/(user2-user1)==0:
    print("This slope is a \"horizontal line\".")
