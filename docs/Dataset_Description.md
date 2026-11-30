# Dataset Description

## Source and Scope
`data/raw/student_dataset.csv` is a synthetic academic dataset generated for demonstration and testing. It contains 10 synthetic student IDs, 3 courses, 3 semesters and 5 subjects. Each row represents one student's result in one subject in one semester.

## Fields
| Field | Meaning |
|---|---|
| student_id | Synthetic unique student identifier |
| student_name | Synthetic display name |
| course | Course/programme label |
| semester | Semester number (1–3) |
| subject | Subject name |
| marks | Marks on a 0–100 scale |
| classes_attended | Sessions attended |
| total_classes | Total sessions |
| attendance_pct | Attendance percentage |

## Persisted Managed System
The dashboard stores editable records separately:
- `data/managed/student_master.csv`: student ID, name and course.
- `data/managed/subject_catalog.csv`: the subject catalogue.
- `data/managed/academic_records.csv`: student ID, semester, subject, marks, attended classes and total classes.

The processed `data/processed/cleaned_dataset.csv` adds a derived `grade` column and contains validated, deduplicated records. Raw data intentionally includes duplicate, missing and out-of-range values so the cleaning procedure can be demonstrated. All names and IDs are synthetic.
