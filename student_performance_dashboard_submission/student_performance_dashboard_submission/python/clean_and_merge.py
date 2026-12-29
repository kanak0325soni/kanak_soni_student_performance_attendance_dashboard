import os
import pandas as pd

os.makedirs("../data", exist_ok=True)
os.makedirs("../docs", exist_ok=True)

# 1. Raw CSV files load karein
students = pd.read_csv("../data/students.csv")
marks = pd.read_csv("../data/marks.csv")
attendance = pd.read_csv("../data/attendance.csv")

# 2. Data quality checks (before cleaning)
total_mark_rows = len(marks)
absent_count = int(marks["marks"].isna().sum())
missing_att_count = int(attendance["attendance_pct"].isna().sum())
dup_students = int(students.duplicated(subset=["student_id"]).sum())

# 3. Marks clean karein (Absent marks ko flag karein)
marks["is_absent"] = marks["marks"].isna()
marks["marks_numeric"] = marks["marks"].fillna(0)

# Student-wise summary (5 subjects * 100 max marks = 500 total)
student_summary = (
    marks.groupby("student_id", as_index=False)
    .agg(
        total_marks=("marks_numeric", "sum"),
        absent_subjects=("is_absent", "sum"),
        subjects_count=("subject", "count"),
    )
)
student_summary["percentage"] = (student_summary["total_marks"] / 500.0 * 100).round(2)

# 4. Attendance clean karein (75% threshold)
attendance["attendance_pct"] = attendance["attendance_pct"].fillna(0)
attendance["low_attendance"] = attendance["attendance_pct"] < 75.0

# 5. Sabko merge karein
merged = (
    students.merge(attendance[["student_id", "attendance_pct", "low_attendance"]], on="student_id", how="left")
    .merge(student_summary, on="student_id", how="left")
)

# 6. Ranking (Tie in rank handled with method='min', highest marks = Rank 1)
merged["rank"] = merged["total_marks"].rank(ascending=False, method="min").astype(int)
merged = merged.sort_values(by=["rank", "student_id"]).reset_index(drop=True)

# Save cleaned merged data
merged.to_csv("../data/cleaned_student_performance.csv", index=False)

# Save Data Quality Report
report_text = f"""DATA QUALITY REPORT - STUDENT PERFORMANCE & ATTENDANCE
==========================================================
Total Students: {len(students)}
Total Subject Mark Records: {total_mark_rows}
Duplicate Student IDs: {dup_students}
Absent Mark Entries (Missing/AB): {absent_count}
Missing Attendance Entries: {missing_att_count}
Low Attendance Students (< 75%): {int(merged['low_attendance'].sum())}
Tied Ranks Count (students sharing a rank): {int(merged['rank'].duplicated(keep=False).sum())}
"""

with open("../docs/data_quality_report.txt", "w", encoding="utf-8") as f:
    f.write(report_text)

print("Cleaning & merging complete!")
print(report_text)