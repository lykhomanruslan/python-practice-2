def extract_symmetric(lst):
    list_of_lists=[]
    for tpl in lst:
        temp=[]
        if tpl[0]<tpl[1]:
            list_of_lists.append(tpl)
        else:
            temp.append(tpl[1])
            temp.append(tpl[0])
            list_of_lists.append(tuple(temp))
    resultList=[]
    checkList=[]
    for elem in list_of_lists:
        if elem in checkList:
            resultList.append(elem)
        else:
            checkList.append(elem)
    return set(resultList)

print(extract_symmetric([(7,6),(8,9),(6,7),(6,7),(2,3),(9,8),(10,2),(2,10),(2,11),(11,2)]))
