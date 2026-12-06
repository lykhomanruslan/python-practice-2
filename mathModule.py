import math
from math import sin, cos, sqrt
user=int(input("Enter an integer:\n"))
sqr_result=round(sqrt(user), 2)
sin_result=round(sin(user), 2)
cos_result=round(cos(user), 2)
print(f"The square root of {user} is {sqr_result}")
print(f"The sin of {user} is {sin_result}")
print(f"The cos of {user} is {cos_result}")

