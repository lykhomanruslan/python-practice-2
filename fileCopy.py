try:
    file1=input("Enter the source filename:\n")
    file2=input("Enter the destination filename:\n")
    file1_read=open(file1, "r").read()
    file2_write=open(file2, "w").write(file1_read)
    print("File copied successfully.")
except FileNotFoundError:
    print("Error: Source file not found.")
