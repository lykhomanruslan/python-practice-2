user=input("Enter the name of the CSV file:\n")
file=open(user, "r")
lines=file.readlines()
file.close()
data=[]
for line in lines:
    row=line.strip().split(",")
    data.append(row)
file_2=open("revenue_report.txt", "w")
file_2.write("Product,Total Revenue\n")
for i in range(len(data)):
    if data[i][0] == "Product name":
        continue
    prod=str(round(int(data[i][1])*float(data[i][2]), 2))
    for x in range(10):
        if prod[-2::]==f".{x}":
            prod+="0"
    file_2.write(f"{data[i][0]} generated {prod} euros in revenue.\n")
print("Revenue has been recorded in the file \"revenue_report.txt\".")
