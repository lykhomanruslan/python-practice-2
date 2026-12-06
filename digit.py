n=number
smallest_digit=9
largest_digit=0
while n>0:
    digit=n%10
    if digit<smallest_digit:
        smallest_digit=digit
    if digit>largest_digit:
        largest_digit=digit
    n=n//10
