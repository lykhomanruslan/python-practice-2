def count_chars(s):
    lst=[]
    for let in s:
        lst.append(let)
    order=sorted(lst)
    dic={}
    for chrac in order:
        num=lst.count(chrac)
        dic[chrac]=num
    return dic
