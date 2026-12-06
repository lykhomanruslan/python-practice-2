def checkerboard(n):
    lst=[]
    temp=[]
    for x in range(n):
        temp.append(0)
    for y in range(n):
        lst.append(temp)
    for i in range(3):
        if i%2==0:
            for k in range(n):
                if k%2==0:
                    lst[i][k]=1
        elif i%2!=0:
            for k in range(n):
                if k%2!=0:
                    lst[i][k]=1
    return lst
            
print(checkerboard(5))
