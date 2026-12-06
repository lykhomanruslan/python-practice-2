run=True
while run:
    n=int(input())
    if n%2==1:
        run=False
k=n//2
for i in range(n):
    if i <n//2:
        print((n//2-i)*' '+(i+1)*'* ')
    elif i==n//2:
        print((n//2+1)*'* ')
    elif i>n//2:
        print((i-n//2)*' '+(k)*'* ')
        k-=1
