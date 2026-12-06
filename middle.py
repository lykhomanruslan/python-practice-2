user_1=input("Enter the first string: ")
user_2=input("Enter the second string: ")
length=int(len(user_1))
middle=length//2
first_part=user_1[:middle]
second_part=user_1[middle:]
result=first_part+user_2+second_part
print(result)
