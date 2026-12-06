def sort_lst_tup(tup):
    lst=list(tup)
    empty=[]
    for i in lst:
        empty.append(sorted(i))
    return tuple(empty)

print(sort_lst_tup(([1,3,2],[4,6,1],[7,2,3])))
        
