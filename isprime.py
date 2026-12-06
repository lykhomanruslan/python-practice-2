def isprime(number):
    if number==0 or number==1:
        return False
    div=0
    for i in range(1, number+1):
        if number%i==0:
            div+=1
    if div==2:
        return True
    else:
        return False
        
