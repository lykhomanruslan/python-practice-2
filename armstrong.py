def isarmstrong(number):
    div=0
    digits=len(str(number))
    for i in str(number):
        i=int(i)
        div+=i**digits
    if div==number:
        return True
    else:
        return False
    
            
