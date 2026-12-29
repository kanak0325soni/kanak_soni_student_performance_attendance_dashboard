import os
import random
import pandas as pd

# Data folder ensure karein
os.makedirs("../data", exist_ok=True)

random.seed(42)

departments = ["BCA", "BSc CS", "BBA", "BCom"]
subjects = ["Maths", "Python", "DBMS", "English", "Stats"]

students = []
marks_rows = []
attendance_rows = []

for i in range(1, 101):
    sid = f"S{i:03d}"
    name = f"Student_{i:03d}"
    dept = random.choice(departments)
    sem = random.choice([1, 2, 3])
    students.append({"student_id": sid, "name": name, "department": dept, "semester": sem})

    # Edge case: Kuch students ki attendance 75% se kam
    if i % 7 == 0:
        att_pct = round(random.uniform(52, 74.5), 1)
    else:
        att_pct = round(random.uniform(75, 99), 1)
    attendance_rows.append({"student_id": sid, "total_classes": 100, "attended_classes": int(att_pct), "attendance_pct": att_pct})

    # Marks generate karna
    for sub in subjects:
        # Edge case: Kuch absent marks
        if (i % 15 == 0 and sub == "Maths") or (i % 23 == 0 and sub == "Stats"):
            score = None  # Absent
        # Edge case: Tie in rank (S001 aur S002 ke exact same high marks)
        elif sid in ["S001", "S002"]:
            score = 92
        else:
            score = random.randint(30, 96)
        marks_rows.append({"student_id": sid, "subject": sub, "marks": score})

# CSV files save karein
pd.DataFrame(students).to_csv("../data/students.csv", index=False)
pd.DataFrame(marks_rows).to_csv("../data/marks.csv", index=False)
pd.DataFrame(attendance_rows).to_csv("../data/attendance.csv", index=False)

print("Done! Teeno CSV files '../data' folder mein save ho gayi hain.")