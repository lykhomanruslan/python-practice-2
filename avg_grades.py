import csv
def avg_grades(path):
    file=open(path)
    reader=csv.DictReader(file)
    subjects = {}
    counts = {}
    for row in reader:
        if row["subject"] in subjects:
            subjects[row["subject"]] += float(row["grade"])
            counts[row["subject"]] += 1
        else:
            subjects[row["subject"]] = float(row["grade"])
            counts[row["subject"]] = 1
    result = {}
    for subject in subjects:
        avg = subjects[subject] / counts[subject]
        result[subject] = round(avg, 2)
    file.close()
    return result
