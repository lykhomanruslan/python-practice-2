def reverse(path):
    file=open(path, "r")
    lines=file.read().strip().split("\n")
    result=[]
    for i in lines:
        x=i[::-1]
        result.append(x+"\n")
    file.close()
    file_2=open(path, "w")
    for x in result:
        new_text=file_2.write(x)
    file_2.close()
    return result
