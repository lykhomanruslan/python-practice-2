def is_even(number):
    result=number%2
    if result==0:
        return True
    if result==1:
        return False
 
if is_even(15):
    print("15 is even")
else:
    print("15 is odd")
