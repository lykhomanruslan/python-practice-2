user=input("Enter a list, separated by commas:\n")
list_of_ints = user.split(", ")
mod=[]
for i in list_of_ints:
    if i in mod:
        continue
    else:
        mod.append(i)
print("Modified list:")
for i in range(len(mod)-1):
    print(mod[i], end=", ")
print(mod[-1])
