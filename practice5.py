import os
import csv

# ===== FUNCTIONS =====
def check_files(filename):
    print("Checking file...")
    if not os.path.exists(filename):
        print("Error: file not found.")
        return False
    print("File found:", filename)

    print("Checking output folder...")
    if not os.path.exists("output"):
        os.makedirs("output")
        print("Output folder created")
    else:
        print("Output folder already exists")

    return True


def load_data(filename):
    print("Loading data...")
    try:
        with open(filename, encoding="utf-8") as f:
            reader = csv.DictReader(f)
            students = list(reader)
        print("Loaded:", len(students))
        return students
    except FileNotFoundError:
        print("File not found error")
        return []


def preview_data(students, n=5):
    print("------------------------------")
    for s in students[:n]:
        print(f"{s['student_id']} | {s['age']} | {s['gender']} | {s['country']} | GPA: {s['GPA']}")
    print("------------------------------")


def analyse_sleep_vs_gpa(students):
    low = []
    high = []

    for s in students:
        try:
            gpa = float(s["GPA"])
            sleep = float(s["sleep_hours"])

            if sleep < 6:
                low.append(gpa)
            else:
                high.append(gpa)

        except ValueError:
            continue

    avg_low = sum(low) / len(low)
    avg_high = sum(high) / len(high)

    result = {
        "low_sleep": len(low),
        "high_sleep": len(high),
        "avg_low": round(avg_low, 2),
        "avg_high": round(avg_high, 2),
        "difference": round(avg_high - avg_low, 2)
    }

    return result


# ===== LAMBDA / FILTER / MAP =====
def extra_analysis(students):
    print("Lambda / Map / Filter")

    low_sleep = list(filter(lambda s: float(s["sleep_hours"]) < 6, students))
    print("sleep < 6:", len(low_sleep))

    gpas = list(map(lambda s: float(s["GPA"]), students))
    print("GPA first 5:", gpas[:5])

    stressed = list(filter(lambda s: float(s["mental_stress_level"]) > 7, students))
    print("stress > 7:", len(stressed))


# ===== MAIN =====
filename = "students.csv"

if check_files(filename):
    students = load_data(filename)
    preview_data(students)

    result = analyse_sleep_vs_gpa(students)
    print(result)

    extra_analysis(students)