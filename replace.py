user=input("Enter a list, separated by commas:\n")
list_of_ints = user.split(", ")
list_of_ints[3]=358
print("Modified list:\n")
for i in range(len(list_of_ints)-1):
    print(list_of_ints[i], end=", ")
print(list_of_ints[-1])
