user=input("Enter a list, separated by commas:\n")
list_of_ints = user.split(", ")
some_list=[]
for n in list_of_ints:
    x=float(n)
    some_list.append(x)
new_list=some_list[::2]
print("Numbers at odd positions:\n")
for i in range(len(new_list)-1):
    print(new_list[i], end=", ")
print(new_list[-1])
