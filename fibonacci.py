user=int(input("Enter how many Fibonacci numbers to print:\n"))
if user<=0:
    print("You entered an invalid number.")
if user==1:
    print(0)
if user==2:
    print(0)
    print(1)
if user>2:
    a=0
    b=1
    print(a)
    print(b)
    for i in range(user-2):
        print(a+b)
        a,b=b,a+b

