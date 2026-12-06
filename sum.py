def sum_nums(lst):
    clear_lst=[]
    for i in lst:
        try:
            x = float(i)
            clear_lst.append(x)
        except ValueError:
            continue
    sum_lst=sum(clear_lst)
    return sum_lst
