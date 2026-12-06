user_string=input("Enter a string:\n")
p=input("Enter an integer:\n")
p=int(p)
start=user_string[:p]
end=user_string[p-1:]
result=start+"@"+end
print("The new string is: ",result)
