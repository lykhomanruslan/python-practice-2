#task 1
##print("Hello, Python!")

#task 2
##result=10+20
##print(result)

#task 3
##name=input("Input your name:\n")
##print("Hello, "+name+"!")

#task 4
##a=10
##b=20
##print(a, b)

#task 5
##user=int(input("Enter total seconds:\n"))
##minute=user//60
##remaining_second=user%60
##print("Minutes:", minute)
##print("Remaining seconds:", remaining_second)

#task 6
##user1=int(input())
##user2=int(input())
##print("Their sum:", user1+user2)
##print("Their difference:", user1-user2)
##print("Their product:", user1*user2)
##print("Their division:", user1/user2)
##print("Their quotient:", user1//user2)
##print("Their remainder:", user1%user2)
##print("Their power:", user1**user2)

#task 7
##usd=float(input())
##eur=float(usd*0.88)

#task 8
##user=float(input())
##celcius=(user-32)*5/9

#task 9
##principal=float(input())
##rate=float(input())
##time=float(input())
##interest=principal*rate*time/100

#task 10
##print("Book Name:", book_name)
##print("Volume Number:", book_volume)
##print("String to print:", book_name, "Volume", book_volume)

#task 11
##user=input("Enter a string:\n")
##if len(user)>14:
##    result=user[-7::]
##    print("The sliced string is:", result)

#task 12
##user=input("Enter a string:\n")
##place=int(input("Enter an integer:\n"))
##print("The new string is: "+user[:place-1]+"@"+user[place::])

#task 13
##user=input("Enter a word:\n")
##print("The length of your word is "+str(len(user))+".")

#task 14
##user=input("Enter a word:\n")
##print(user*3)

#task 15
##user1=input("Enter the first word:\n")
##user2=input("Enter the second word:\n")
##print(user1+user2)

#task 16
##user=input()
##print("*"*(len(user)+4))
##print("* "+user+" *")
##print("*"*(len(user)+4))

#task 17
##reversed_sentence=sentence[::-1]

#task 18
##decoded_message=secret_message[5:-3:2]

#task 19
##print(1, 2, 3, 4, 5, sep=" - ", end=" -> End")

#task 20
##user1=input("Enter the first string: ")
##user2=input("Enter the second string: ")
##middle=len(user1)//2
##print(user1[:middle:]+user2+user1[middle::])

#task 21
##user=int(input("Enter a number:\n"))
##if user>0:
##    print("The number is larger than 0.")

#task 22
##user=int(input("Enter a number:\n"))
##if user<0:
##    if user%2==1:
##        print("This is a negative odd number.")
##    else:
##        print("This is a negative even number.")
##elif user==0:
##    print("This is zero, which is an even number.")
##else:
##    if user%2==1:
##        print("This is a positive odd number.")
##    else:
##        print("This is a positive even number.")

#task 23
##user1=input("Enter the first string:\n")
##user2=input("Enter the second string:\n")
##if user1>user2:
##    print(f"\"{user1}\" is bigger than \"{user2}\".")
##else:
##    print(f"\"{user1}\" is not bigger than \"{user2}\".")

#task 24
##user=input("Enter a string:\n")
##if "a" in user:
##    print(f"\'a\' can be found in the word \"{user}\".")
##else:
##    print(f"\'a\' can not be found in the word \"{user}\".")

#task 25
##user=input("Enter the keyword:\n")
##if user=="Lantern":
##    print("Congratulations! You are the winner!")
##else:
##    print("Sorry, better luck next time!")

#task 26
##if department=="CS" and is_banned==False:
##    allow_login=True
##elif ignore_checkes==True:
##    allow_login=True
##else:
##    allow_login=False

#task 27
##user=int(input())
##match user:
##    case 1:
##        print("January")
##    case 2:
##        print("February")
##    case 3:
##        print("March")
##    case 4:
##        print("April")
##    case 5:
##        print("May")
##    case 6:
##        print("June")
##    case 7:
##        print("July")
##    case 8:
##        print("August")
##    case 9:
##        print("September")
##    case 10:
##        print("October")
##    case 11:
##        print("November")
##    case 12:
##        print("December")
##    case _:
##        print("Invalid month.")

#task 28
##user1=int(input())
##user2=int(input())
##user3=int(input())
##if user1>user2 and user1>user3:
##    print("Number 1 is the greatest.")
##elif user2>user1 and user2>user3:
##    print("Number 2 is the greatest.")
##elif user3>user1 and user3>user2:
##    print("Number 3 is the greatest.")
##else:
##    print("All three numbers are equal.")


#task 29
##x1=float(input("Input x1: "))
##print()
##x2=float(input("Input x2: "))
##print()
##y1=float(input("Input y1: "))
##print()
##y2=float(input("Input y2: "))
##print()
##print()
##print()
##m=(y2-y1)/(x2-x1)
##if x1==x2:
##    print("The slope is a \"vertical line\".")
##elif y1==y2:
##    print("The slope is a \"horizontal line\".")
##elif m>0:
##    print("The slope is a \"positive slope\".")
##else:
##    print("The slope is a \"negative slope\".")

#task 30
##user=int(input())
##check=user%2
##option=check*"is odd." or "is even."
##print("The number", user, option)

#task 31
##for i in range(5):
##    print("Land of The Curious")

#task 32
##user1=int(input("Enter the first number:\n"))
##user2=int(input("Enter the second number:\n"))
##for i in range(user1, user2+1):
##    print(i)

#task 33
##user1=int(input("Enter the first number:\n"))
##user2=int(input("Enter the second number:\n"))
##while user2>=user1:
##    print(str(user1)+" ", end="")
##    user1+=1

#task 34
##user=input("Enter a string:\n")
##print(f"All characters in the string \"{user}\" are:")
##for i in user:
##    print(i)

#task 35
##user=int(input("Enter an integer:\n"))
##print(f"The multiplication table of {user} is:")
##for i in range(1, 11):
##    print(user, "x", i, "=", i*user)

#task 36
##factorial=1
##for i in range(1, n):
##    factorial*=n
##    n-=1

#task 37
##sort=sorted(str(number))
##smallest_digit=sort[0]
##largest_digit=sort[-1]

#task 38
##s=float(0)
##for k in range(1, n+1):
##    s+=((-1)**(k+1))/k**3

#task 39
##user=int(input("Enter how many Fibonacci numbers to print:\n"))
##if user<=0:
##    print("You entered an invalid number.")
##elif user==1:
##    print(0)
##elif user==2:
##    print(0)
##    print(1)
##else:
##    print(0)
##    a=0
##    b=1
##    for i in range(user):
##        print(b)
##        a,b=b,a+b

#task 40
##while True:
##    user=int(input())
##    if user%2==1:
##        break
##check1=user//2
##flag1=1
##for i in range(check1):
##    print(" "*check1+"* "*flag1)
##    check1-=1
##    flag1+=1
##check2=user//2+1
##flag2=0
##for k in range(check2):
##    print(" "*flag2+"* "*check2)
##    check2-=1
##    flag2+=1

#task 41
##def hello_world():
##    return "Hello, World!"
##print(hello_world())

#task 42
##def add_five(number):
##    return number+5
##print(add_five(10))
##print(add_five(-45))

#task 43
##def multiply(x, y):
##    return x*y
##print(f"The product of 3 and 4 is {multiply(3, 4)}")

#task 44
##def is_even(number):
##    if number%2==0:
##        return True
##    else:
##        return False
##if is_even(15):
##    print("15 is even")
##else:
##    print("15 is odd")

#task 45
##miles=get_distance_in_miles()
##kms=convert_to_kilometers(miles)
##display_conversion(miles, kms)

#task 46
##def yearsize(year):
##    if year%400==0:
##        return 366
##    elif year%100==0:
##        return 365
##    elif year%4==0:
##        return 366
##    else:
##        return 365

#task 47
##def isprime(number):
##    if number==2 or number==3 or number==5:
##        return True
##    elif number>5:
##        if str(number)[-1]=="1" or str(number)[-1]=="3" or str(number)[-1]=="7" or str(number)[-1]=="9":
##            return True
##        else:
##            return False
##    else:
##        return False

#task 48
##def isperfect(number):
##    lst=[]
##    for i in range(2, number+1):
##        k=number/i
##        if k==round(k):
##            lst.append(k)
##    unique=set(lst)
##    if sum(unique)==number:
##        return True
##    else:
##        return False

#task 49
##def isarmstrong(number):
##    lst=str(number)
##    n=0
##    for i in lst:
##        n+=1
##    summ=0
##    for k in lst:
##        summ+=int(k)**n
##    if summ==number:
##        return True
##    else:
##        return False

#task 50
def ator(number):
    if number<=0 or number>3999:
        return None
    if number<10:
        if number==1:
            return "I"
        elif number==2:
            return "II"
        elif number==3:
            return "III"
        elif number==4:
            return "IV"
        elif number==5:
            return "V"
        elif number==6:
            return "VI"
        elif number==7:
            return "VII"
        elif number==8:
            return "VIII"
        elif number==9:
            return "IX"
    elif number==10:
        return "X"
    elif number>10 and number<100:
        if str(number)[0]=="1":
            a="X"
        elif str(number)[0]=="2":
            a="XX"
        elif str(number)[0]=="3":
            a="XXX"
        elif str(number)[0]=="4":
            a="XL"
        elif str(number)[0]=="5":
            a="L"
        elif str(number)[0]=="6":
            a="LX"
        elif str(number)[0]=="7":
            a="LXX"
        elif str(number)[0]=="8":
            a="LXXX"
        elif str(number)[0]=="9":
            a="XC"
        if str(number)[1]=="1":
            b="I"
        elif str(number)[1]=="2":
            b="II"
        elif str(number)[1]=="3":
            b="III"
        elif str(number)[1]=="4":
            b="IV"
        elif str(number)[1]=="5":
            b="V"
        elif str(number)[1]=="6":
            b="VI"
        elif str(number)[1]=="7":
            b="VII"
        elif str(number)[1]=="8":
            b="VIII"
        elif str(number)[1]=="9":
            b="IX"
        return a+b
    elif number==100:
        return "C"
    elif number>100 and number<1000:
        if str(number)[0]=="1":
            c="C"
        elif str(number)[0]=="2":
            c="CC"
        elif str(number)[0]=="3":
            c="CCC"
        elif str(number)[0]=="4":
            c="CD"
        elif str(number)[0]=="5":
            c="D"
        elif str(number)[0]=="6":
            c="DC"
        elif str(number)[0]=="7":
            c="DCC"
        elif str(number)[0]=="8":
            c="DCCC"
        elif str(number)[0]=="9":
            c="CM"
        if str(number)[1]=="1":
            a="X"
        elif str(number)[1]=="2":
            a="XX"
        elif str(number)[1]=="3":
            a="XXX"
        elif str(number)[1]=="4":
            a="XL"
        elif str(number)[1]=="5":
            a="L"
        elif str(number)[1]=="6":
            a="LX"
        elif str(number)[1]=="7":
            a="LXX"
        elif str(number)[1]=="8":
            a="LXXX"
        elif str(number)[1]=="9":
            a="XC"
        if str(number)[2]=="1":
            b="I"
        elif str(number)[2]=="2":
            b="II"
        elif str(number)[2]=="3":
            b="III"
        elif str(number)[2]=="4":
            b="IV"
        elif str(number)[2]=="5":
            b="V"
        elif str(number)[2]=="6":
            b="VI"
        elif str(number)[2]=="7":
            b="VII"
        elif str(number)[2]=="8":
            b="VIII"
        elif str(number)[2]=="9":
            b="IX"
        return c+a+b
    elif number==1000:
        return "M"
    elif number>1000:
        if str(number)[0]=="1":
            d="M"
        elif str(number)[0]=="2":
            d="MM"
        elif str(number)[0]=="3":
            d="MMM"
        if str(number)[1]=="1":
            c="C"
        elif str(number)[1]=="2":
            c="CC"
        elif str(number)[1]=="3":
            c="CCC"
        elif str(number)[1]=="4":
            c="CD"
        elif str(number)[1]=="5":
            c="D"
        elif str(number)[1]=="6":
            c="DC"
        elif str(number)[1]=="7":
            c="DCC"
        elif str(number)[1]=="8":
            c="DCCC"
        elif str(number)[1]=="9":
            c="CM"
        if str(number)[2]=="1":
            a="X"
        elif str(number)[2]=="2":
            a="XX"
        elif str(number)[2]=="3":
            a="XXX"
        elif str(number)[2]=="4":
            a="XL"
        elif str(number)[2]=="5":
            a="L"
        elif str(number)[2]=="6":
            a="LX"
        elif str(number)[2]=="7":
            a="LXX"
        elif str(number)[2]=="8":
            a="LXXX"
        elif str(number)[2]=="9":
            a="XC"
        if str(number)[3]=="1":
            b="I"
        elif str(number)[3]=="2":
            b="II"
        elif str(number)[3]=="3":
            b="III"
        elif str(number)[3]=="4":
            b="IV"
        elif str(number)[3]=="5":
            b="V"
        elif str(number)[3]=="6":
            b="VI"
        elif str(number)[3]=="7":
            b="VII"
        elif str(number)[3]=="8":
            b="VIII"
        elif str(number)[3]=="9":
            b="IX"
        return d+c+a+b

#task 51
##user=input("Enter a list, separated by commas:\n")
##lst=user.split(", ")
##print("Modified list:")
##print(", ".join(sorted(set(lst))))

#task 52
##sort=sorted(provided_list)
##smallest_num=sort[0]
##largest_num=sort[-1]

#task 53
##summ=0
##for i in provided_list:
##    summ+=i
##sum_result=round(summ, 2)

#task 54
##user=input("Enter a list, separated by commas:\n")
##print("Modified list:")
##lst=user.split(", ")
##lst[3]="358"
##print(", ".join(lst))

#task 55
##user=input("Enter a list, separated by commas:\n")
##lst=user.split(", ")
##print("Numbers at odd positions:")
##lst2=[]
##for i in lst:
##    if lst.index(i)%2==0:
##        lst2.append(str(float(i)))
##print(", ".join(lst2))

#task 56
##def rotate(lst, pos):
##    for i in range(int(pos)):
##        lst.insert(0, lst[-1])
##        lst.pop()

#task 57
##def flatten(lst):
##    lst_2=[]
##    for i in lst:
##        for k in i:
##            lst_2.append(k)
##    lst.clear()
##    for j in lst_2:
##        lst.append(j)

#task 58
##def extract_usernames(emails):
##    lst=[]
##    for i in emails:
##        k=i.strip().lower()
##        lst_2=k.split("@")
##        lst.append(lst_2[0])
##    return sorted(set(lst))

#task 59
##try:
##    user1=int(input("Enter the first number:\n"))
##    user2=int(input("Enter the second number:\n"))
##    div=round(user1/user2, 2)
##    print("The result is", div)
##except ValueError:
##    print("Error: both inputs should be numbers.")
##except ZeroDivisionError:
##    print(f"Error: {user1} cannot be divided by {user2}.")

#task 60
##user=input("Enter a list, separated by commas:\n")
##lst=user.split(", ")
##print(f"There are currently {len(lst)} items in the list. ", end="")
##index=int(input("Enter an index number:\n"))
##try:
##    print(f"The item in index {index} is {lst[index]}.")
##except IndexError:
##    print(f"Error: Out of the list. There are only {len(lst)} items in the list.")

#task 61
##try:
##    user1=input("Enter the source filename:\n")
##    user2=input("Enter the destination filename:\n")
##    if user2[-4::]!=".txt":
##        raise FileNotFoundError
##    file1=open(user1, "r")
##    contents=file1.read()
##    file1.close()
##    file2=open(user2, "w")
##    file2.write(contents)
##    file2.close()
##    print("File copied successfully.")
##except FileNotFoundError:
##    print("Error: Source file not found.")

#task 62
##def input_num():
##    try:
##        user=int(input("How many numbers that you want to input:\n"))
##        return user
##    except ValueError:
##        return None
##summ=0
##user=input_num()
##user2=user
##for i in range(user):
##    while True:
##        try:
##            print(f"{user} numbers(s) left to input. ", end="")
##            ask=float(input("Enter a number:\n"))
##            break
##        except ValueError:
##            print("Wrong input. The input should be a number only.")
##    summ+=ask
##    user-=1
##print(f"The sum of {user2} input numbers is {round(summ, 2)}")

#task 63
##def dec(i):
##    try:
##        k=int(i)
##        x=k-1
##        return x
##    except:
##        return None

#task 64
##def read_contents(path):
##    try:
##        file=open(path, "r")
##        contents=file.read()
##        return contents
##    except FileNotFoundError:
##        return None

#task 65
##def triangle_area(b,h):
##    if float(b)<=0 or float(h)<=0:
##        raise ValueError
##    else:
##        area=float(b)*float(h)
##        return float(area)

#task 66
##def sum_nums(lst):
##    summ=0
##    for i in lst:
##        try:
##            k=float(i)
##        except ValueError:
##            continue
##        summ+=k
##    return summ

#task 67
##def get_integers_from_stdin():
##    lst=[]
##    try:
##        while True:
##            ask=int(input())
##            lst.append(ask)
##    except KeyboardInterrupt:
##        return lst

#task 68
##def power(x, n):
##    if n==0:
##        return 1
##    else:
##        return x*power(x, n-1)

#task 69
##def is_palindrome(s):
##    if len(s)==0:
##        return True
##    elif len(s)==1:
##        return True
##    else:
##        if s[0]==s[-1]:
##            return is_palindrome(s[1:-1])
##        else:
##            return False

#task 70
##def sum_of_list_recursive(numbers):
##    if len(numbers)==0:
##        return 0
##    else:
##        return numbers[0]+sum_of_list_recursive(numbers[1::])

#task 71
##def sum_of_digits_recursive(n):
##    if n==0:
##        return 0
##    else:
##        return n%10+sum_of_digits_recursive(n//10)

#task 72
##def fibonacci(n):
##    if n==0:
##        return 0
##    elif n==1:
##        return 1
##    else:
##        return fibonacci(n-1)+fibonacci(n-2)

#task 73
##dic={'name': 'Johnson', 'age': 25, 'adress': '123 Street, Lahti', 'email': 'alice.johnson@school.com', 'hobby': 'reading'}
##print("The dictionary:")
##print(dic)

#task 74
##student={"name": "John", "age": 18, "major": "Software"}
##print(f"The current name of the student is: {student["name"]}")
##student["name"]="Jack"
##print(f"The dictionary after being modified is: {student}")

#task 75
##student={"name": "John", "age": 18, "major": "Software"}
##print(student)
##student["email"]="alice.johnson@school.com"
##print(student)

#task 76
##last_item=items.popitem()
##print(f"Last item = {last_item}")
##items={}

#task 77
##def count_chars(s):
##    dic={}
##    lst=[]
##    for i in s:
##        lst.append(i)
##    for k in lst:
##        counter=lst.count(k)
##        dic[k]=counter
##    return dic

#task 78
##user=input("Enter the name of the file:\n")
##file=open(user, "r")
##contents=file.read()
##file.close()
##print(f"The content of the file is: \"{contents}\"")

#task 79
##user=input()
##file=open(user, "w")
##file.write("Land of The Curious")
##file.close()

#task 80
##user=input("Enter the name of the file:\n")
##file=open(user, "r")
##contents=file.readlines()
##file.close()
##print(f"The file contains {len(contents)} lines.")

#task 81
##user=input("Enter the name of the CSV file:\n")
##file=open(user, "r")
##contents=file.readlines()
##file.close()
##lst=[]
##for i in contents:
##    k=i.split(",")
##    if k[0]=="Product name":
##        continue
##    lst.append(k)
##file2=open("revenue_report.txt", "a")
##file2.write("Product,Total Revenue")
##for k in range(len(lst)):
##    file2.write(f"\n{lst[k][0]} generated {int(lst[k][1])*float(lst[k][2]):.2f} euros in revenue.")
##file2.close()
##print("Revenue has been recorded in the file \"revenue_report.txt\".")

#task 82
##def display_menu():
##    print("\n--- Menu ---")
##    print("1) Input numbers")
##    print("2) Ordered numbers")
##    print("3) Minimum of the numbers")
##    print("4) Maximum of the numbers")
##    print("5) Average of the numbers")
##    print("0) End")
##    print("------------")
##while True:
##    display_menu()
##    user=int(input("Enter your choice (0-5):\n"))
##    match user:
##        case 1:
##            nums=input("Enter numbers separated by blanks:\n")
##            lst=nums.split(" ")
##            lst2=[]
##            for i in lst:
##                k=int(i)
##                lst2.append(k)
##            print(f"Successfully stored {len(lst)} numbers.")
##        case 2:
##            print(f"Numbers in ascending order: {" ".join(sorted(lst))}")
##        case 3:
##            print(f"The minimum number is: {min(lst)}")
##        case 4:
##            print(f"The maximum number is: {max(lst)}")
##        case 5:
##            print(f"The average of the numbers is: {sum(lst2)/len(lst):.2f}")
##        case 0:
##            print("Exiting the program. Goodbye!")
##            break

#task 83
##def log(severity, text):
##    file=open("info.log", "a")
##    file.write(f"{severity}: {text}\n")
##    file.close()

#task 84
##def reverse(path):
##    file=open(path, "r")
##    contents=file.readlines()
##    lst=[]
##    for i in contents:
##        k=i[::-1]
##        lst.append(k)
##    file.close()
##    file2=open(path, "w")
##    for j in lst:
##        file2.write(j)
##    file2.close()

#task 85
##def count(path):
##    file=open(path, "r")
##    contents=file.read()
##    lst=contents.split(" ")
##    words=len(lst)
##    chars=len(contents)
##    file.close()
##    return [chars, words]

#task 86
##def sum_num_file(path):
##    file=open(path, "r")
##    contents=file.readlines()
##    file.close()
##    lst=[]
##    for i in contents:
##        k=i.strip()
##        x=float(k)
##        lst.append(x)
##    return round(sum(lst), 3)

#task 87
##def longest_word(path):
##    file=open(path, "r")
##    contents=file.read()
##    file.close()
##    lst=contents.split(" ")
##    lst2=sorted(lst)
##    maxim=len(lst2[-1])
##    new_lst=[]
##    for i in lst:
##        if len(i)==maxim:
##            return i

#task 88
##user=input("Enter a full sentence:\n")
##print("\nOriginal sentence:", user)
##lst=user.split(" ")
##set_result=set(lst)
##print("\nSet of unique words:", set_result)
##tuple_result=tuple(sorted(set_result))
##print("\nAlphabetically sorted tuple:", tuple_result)

#task 89
##def analyze_nums(lst):
##    lst2=[]
##    for i in lst:
##        k=float(i)
##        lst2.append(k)
##    tple=tuple(lst2)
##    print("The input list is:", lst)
##    print("min:", min(tple))
##    print("max:", max(tple))
##    print("count:", len(lst))
##    print("unique:", tuple(sorted(set(tple))))
##    lst3=lst2.copy()
##    lst3.reverse()
##    print("reversed:", tuple(lst3))
##    print("mean:", round(sum(lst2)/len(lst2), 2))
##    return {"min": min(tple), "max": max(tple), "count": len(tple), "unique": tuple(sorted(set(tple))), "reversed": tuple(lst3), "mean": round(sum(lst2)/len(lst2), 2)}

#task 90
##rows=int(input("Enter number of rows:\n"))
##cols=int(input("Enter number of columns:\n"))
##lst=[]
##for i in range(rows):
##    ask=input(f"Enter the numbers for row {i+1}:\n")
##    k=ask.split(" ")
##    d=[]
##    for s in k:
##        b=int(s)
##        d.append(b)
##    lst.append(d)
##rows_lst=[]
##for j in lst:
##    summ=sum(j)
##    rows_lst.append(summ)
##cols_lst=[]
##for n in range(len(lst[0])):
##    summa=0
##    for c in range(len(lst)):
##        summa+=lst[c][n]
##    cols_lst.append(summa)
##full=0
##for a in lst:
##    for f in a:
##        full+=f
##print("Row sums:", rows_lst)
##print("Column sums:", cols_lst)
##print("Total sum:", full)

#task 91
##rows=int(input("Enter number of rows:\n"))
##cols=int(input("Enter number of columns:\n"))
##lst=[]
##for i in range(rows):
##    ask=input(f"Enter row {i+1}:\n")
##    k=ask.split(" ")
##    d=[]
##    for h in k:
##        f=int(h)
##        d.append(f)
##    lst.append(d)
##print("Modified matrix:")
##cords=[]
##for g in lst:
##    for r in g:
##        if r==0:
##            cords.append(lst.index(g))
##            cords.append(g.index(r))
##            break
##            break
##if len(cords)==0:
##    for s in lst:
##        print(s)
##else:
##    for w in range(cols):
##        lst[cords[0]][w]=0
##    for v in range(rows):
##        lst[v][cords[1]]=0
##    for e in lst:
##        print(e)

#task 92
##def contains_duplicates(lst):
##    if len(lst)==len(set(lst)):
##        return False
##    else:
##        return True

#task 93
##def sort_lst_tup(tup):
##    lst=[]
##    for i in tup:
##        lst.append(sorted(i))
##    return tuple(lst)

#task 94
##def analyze_courses(course_a, course_b):
##    res={"all": course_a.union(course_b), "both": course_a.intersection(course_b), "disjoint": course_a.isdisjoint(course_b), "only_a": course_a.difference(course_b), "only_b": course_b.difference(course_a)}
##    return res

#task 95
##def checkerboard(n):
##    lst=[]
##    lst1=[]
##    lst2=[]
##    for i in range(n):
##        if len(lst1)<n:
##            lst1.append(0)
##        if len(lst1)<n:
##            lst1.append(1)
##    for j in range(n):
##        if len(lst2)<n:
##            lst2.append(1)
##        if len(lst2)<n:
##            lst2.append(0)
##    for k in range(n):
##        if len(lst)<n:
##            lst.append(lst1)
##        if len(lst)<n:
##            lst.append(lst2)
##    for x in lst:
##        print(x)

#task 96
##def extract_symmetric(lst):
##    lst2=[]
##    for i in lst:
##        lst2.append(tuple(sorted(list(i))))
##    lst3=[]
##    for j in lst2:
##        counter=0
##        for k in lst2:
##            if j==k:
##                counter+=1
##        if counter>1:
##            lst3.append(j)
##    return set(lst3)        































