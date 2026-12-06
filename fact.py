
k=0

def fact(n):
    global k
    k+=n
    print(k)
    if n == 0:
        return None
    else:
        while n>0:
            fact(n-1)
        
fact(4)
print(k)
