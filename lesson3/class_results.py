# Course 4, Lesson 3: Class results
# Reads one row of answers for each student. The file holds no names and no student numbers.

import csv
import os

ANSWERS = {"q1": "B", "q2": "A", "q3": "B"}

def read_rows(file_name):
    """Return the rows of a CSV file in this folder as a list of dictionaries."""
    path = os.path.join(os.path.dirname(os.path.abspath(__file__)), file_name)
    with open(path, newline="") as file:
        return list(csv.DictReader(file))

rows = read_rows("class_results.csv")
print("Students:", len(rows))

for question in ANSWERS:
    counts = {}
    for row in rows:
        counts[row[question]] = counts.get(row[question], 0) + 1
    right = counts.get(ANSWERS[question], 0)
    print()
    print(question, "correct:", right, "of", len(rows), "=", round(right / len(rows) * 100), "percent")
    for letter in sorted(counts):
        print("   chose", letter + ":", counts[letter])
