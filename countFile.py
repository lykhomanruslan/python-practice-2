user=input("Enter the name of the file:\n")
file=open(user, "r")
lines=file.readlines()
file.close()
data=[]
for line in lines:
    row = line.strip().split(',')
    data.append(row)
count=len(data)
print(f"The file contains {count} lines.")
