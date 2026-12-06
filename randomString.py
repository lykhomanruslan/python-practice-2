import random
from random import randint, randrange, choice
low_ch=int(input("Enter a number of lowercase characters:\n"))
up_ch=int(input("Enter a number of uppercase characters:\n"))
di_ch=int(input("Enter a number of digit characters:\n"))
str_result=[]
while len(str_result)<low_ch+up_ch+di_ch:
    for x in range(low_ch):
        str_result+=chr(randint(97, 122))
    for y in range(up_ch):
        str_result+=chr(randint(65, 90))
    for z in range(di_ch):
        str_result+=str(randrange(10))
print("Your random string is ", end="")
result_list=[]
for f in str_result:
    if len(result_list)==len(str_result):
        break
    result_list+=choice(str_result)
for k in result_list:
    print(k, end="")

