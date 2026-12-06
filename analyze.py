def analyze_nums(lst):
    for i in lst:
        i=float(i)
    tple=tuple(lst)
    min_v=f"{min(tple):.1f}"
    max_v=f"{max(tple):.1f}"
    num=len(tple)
    unique=set(sorted(tple))
    reverse=[]
    for x in lst:
        reverse.insert(0,x)
    summ=0
    for k in lst:
        summ+=float(k)
    mean=round(summ/num, 2)
    dic={"min": min_v, "max": max_v, "count": num, "unique": unique, "reversed": reverse, "mean": mean}
    return dic
