def input_num():
    try:
        s = float(input())
        return s
    except ValueError:
        return None
kol = 0
while kol == 0:
    print(f'How many numbers that you want to input:')
    s1 = input_num()
    if s1 is not None:
        kol = int(s1)
    else:
        print(f'Wrong input. The input should be a number only.')
summ = 0
while kol > 0:
    print(f'{kol} number(s) left to input. Enter a number:')
    s2 = input_num()
    if s2 is not None:
        kol -= 1
        summ += s2
    else:
        print(f'Wrong input. The input should be a number only.')
print(f'The sum of {int(s1)} input numbers is {round(summ, 2)}')
