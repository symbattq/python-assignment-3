import os
import csv
import json

filename = "students.csv"

print("Checking file...")
if not os.path.exists(filename):
    print("Error: students.csv not found.")
    exit()
else:
    print("File found: students.csv")

print("Checking output folder...")
if not os.path.exists("output"):
    os.makedirs("output")
    print("Output folder created: output/")
else:
    print("Output folder already exists: output/")

students = []

with open(filename, encoding="utf-8") as file:
    reader = csv.DictReader(file)
    for row in reader:
        students.append(row)

print(f"Total students: {len(students)}")

print("First 5 rows:")
print("------------------------------")
for s in students[:5]:
    print(f"{s['student_id']} | {s['age']} | {s['gender']} | {s['country']} | GPA: {s['GPA']}")
print("------------------------------")

low_sleep_gpas = []
high_sleep_gpas = []

for s in students:
    sleep = float(s["sleep_hours"])
    gpa = float(s["GPA"])

    if sleep < 6:
        low_sleep_gpas.append(gpa)
    else:
        high_sleep_gpas.append(gpa)

avg_low = round(sum(low_sleep_gpas) / len(low_sleep_gpas), 2)
avg_high = round(sum(high_sleep_gpas) / len(high_sleep_gpas), 2)
difference = round(avg_high - avg_low, 2)

print("------------------------------")
print("Sleep vs GPA Analysis")
print("------------------------------")
print("Students sleeping < 6 hours :", len(low_sleep_gpas))
print("Average GPA (< 6 hours) :", avg_low)
print("Students sleeping >= 6 hours :", len(high_sleep_gpas))
print("Average GPA (>= 6 hours) :", avg_high)
print("Difference in avg GPA :", difference)
print("------------------------------")

result = {
    "analysis": "Sleep vs GPA",
    "total_students": len(students),
    "low_sleep": {
        "students": len(low_sleep_gpas),
        "avg_gpa": avg_low
    },
    "high_sleep": {
        "students": len(high_sleep_gpas),
        "avg_gpa": avg_high
    },
    "gpa_difference": difference
}

with open("output/result.json", "w") as file:
    json.dump(result, file, indent=4)

print("Result saved to output/result.json")