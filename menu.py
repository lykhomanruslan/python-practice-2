def display_menu():
    print("\n--- Menu ---")
    print("1) Input numbers")
    print("2) Ordered numbers")
    print("3) Minimum of the numbers")
    print("4) Maximum of the numbers")
    print("5) Average of the numbers")
    print("0) End")
    print("------------")
    return int(input("Enter your choice (0-5):\n"))
while True:
    user=display_menu()
    match user:
        case 1:
            user_1=input("Enter numbers separated by blanks:\n")
            user_list=user_1.split(" ")
            list_1=[]
            for i in user_list:
                list_1.append(int(i))
            print(f"Successfully stored {len(list_1)} numbers.")
        case 2:
            ascend=sorted(list_1)
            print("Numbers in ascending order: ", end="")
            for x in range(len(ascend)):
                print(ascend[x], end=" ")
        case 3:
            print("The minimum number is:", min(list_1))
        case 4:
            print("The maximum number is:", max(list_1))
        case 5:
            average=round(sum(list_1)/len(list_1), 2)
            print(f"The average of the numbers is: {average}")
        case 0:
            print("Exiting the program. Goodbye!")      
            break
