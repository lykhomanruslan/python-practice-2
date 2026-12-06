import csv
file = input("Enter the file name:\n")
csvfile = open(file)
reader = csv.DictReader(csvfile)
summ=0
for row in reader:
    summ+=float(row["Column2"])
csvfile.close()
sum_result=round(summ,2)
print("The sum of all numbers in the second column is:", sum_result)
