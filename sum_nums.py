def sum_num_file(path):
    file=open(path, "r")
    lines=file.readlines()
    sum_list=[]
    for line in lines:
        line.strip()
        sum_list.append(float(line))
    summa=sum(sum_list)
    rounded=round(summa, 3)
    return rounded
    
