# Dataset Description

## Source and Scope
`data/raw/student_dataset.csv` is a synthetic academic dataset generated for demonstration and testing. It contains 30 synthetic student IDs, 3 courses, 4 semesters and 5 subjects. Each row represents one student's result in one subject in one semester.

## Fields
| Field | Meaning |
|---|---|
| student_id | Synthetic unique student identifier |
| student_name | Synthetic display name |
| course | Course/programme label |
| semester | Semester number (1–4) |
| subject | Subject name |
| marks | Marks on a 0–100 scale |
| classes_attended | Sessions attended |
| total_classes | Total sessions |
| attendance_pct | Attendance percentage |

`data/processed/cleaned_dataset.csv` adds a `grade` column and contains validated, deduplicated and cleaned records. Raw data intentionally includes duplicate, missing and out-of-range values so the cleaning procedure can be demonstrated.
