try:
    user=input("Enter a list, separated by commas:\n")
    lst=user.split(", ")
    print(f"There are currently {len(lst)} items in the list. ", end="")
    index=int(input("Enter an index number:\n"))
    print(f"The item in index {index} is {lst[index]}.")
except IndexError:
    print(f"Error: Out of the list. There are only {len(lst)} items in the list.")
