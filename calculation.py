import math
from math import pi
radius=float(input("Enter a float number for the radius:\n"))
cir_result=round(2*pi*radius, 3)
area_result=round(pi*radius*radius, 3)
print("The circumference is:", cir_result)
print("The area is:", area_result)
