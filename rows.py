import csv
def count_complete_rows(path):
    file=open(path)
    contents=file.readlines()
    complete=3
    for line in contents[1:]:
        clean=line.split(",")
        counter=0
        for item in clean:
            if len(str(item))==0:
                break
            else:
                counter+=1
        if counter==3:
            complete+=1
    return complete
    
