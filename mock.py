import csv

def avg_grades(path):
    subjects = {}          # will store totals per subject
    counts = {}            # will store how many grades per subject

    with open(path, newline="", encoding="utf-8") as f:
        reader = csv.reader(f)
        next(reader)       # skip header line

        for row in reader:
            subject = row[2]
            grade = float(row[3])

            # add grade to total
            if subject not in subjects:
                subjects[subject] = grade
                counts[subject] = 1
            else:
                subjects[subject] += grade
                counts[subject] += 1

    # calculate averages
    result = {}
    for subject in subjects:
        avg = subjects[subject] / counts[subject]
        result[subject] = round(avg, 2)
    print(subjects)
    print(counts)
    print(result)

    return result
avg_grades("sample (1).csv")
