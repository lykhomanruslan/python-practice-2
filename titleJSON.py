import json
user=input("Enter the file name:\n")
file=open(user, "r")
convert=json.load(file)
file.close()
print("All the title of books in the JSON file:\n")
for row in convert:
    print("-", row["title"])
