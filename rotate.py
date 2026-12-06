def rotate(lst, step):
    lst_1=[]
    lst_1.extend(lst)
    lst_1.insert(0, lst[-step::])
    lst_1.remove(lst[-step::])
    return lst_1
print(rotate([1, 2, 3, 4, 5], 2))
