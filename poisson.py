import math
from math import exp
def poisson(k: float,lam: float):
    power_lam=1
    for i in range(k):
        power_lam*=lam
    factorial_k=1
    for x in range(k):
        factorial_k*=k
        k=k-1
    p=(exp(-lam)*power_lam)/(factorial_k)
    return p
