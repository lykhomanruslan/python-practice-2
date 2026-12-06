def flatten(lst):
    lst_1 = []
    for i in lst:
        for y in i:
            lst_1.append(y)
    return lst_1
