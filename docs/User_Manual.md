# User Manual

## Installation
Install Python 3.10 or later. Open the project root in VS Code and run:
```bash
python -m pip install -r requirements.txt
```

## Prepare Data
```bash
python -m scripts.prepare_data
```
This cleans the bundled raw synthetic CSV and writes `data/processed/cleaned_dataset.csv`. On first dashboard launch, the managed student, subject and academic-record CSV files are initialized from the cleaned dataset if they do not already exist.

## Open Dashboard
```bash
python -m streamlit run app.py
```
Use the sidebar filters for course, semester and subject. Review KPI cards, academic insights, eight charts and analysis tables. The CSV uploader accepts another dataset with the documented schema for analysis. Uploaded records do not overwrite saved managed records.

## Manage Student Records
1. Search for a student and view/download their academic report.
2. Add a student ID, name and course.
3. Update a student's name or course.
4. Delete a student and all associated academic records.

## Manage Subjects and Academic Records
1. Add subjects through the Subject Catalogue form.
2. Add subject marks and attendance through **Add Subject Marks and Attendance**.
3. Update an existing student-semester-subject entry.
4. Delete an academic record when needed.
5. Attendance percentage is calculated from classes attended and total classes. The system rejects negative counts, attended counts above total classes, marks outside 0–100 and duplicate student/semester/subject entries.
6. Delete a subject through the subject catalogue control; its academic rows are removed.

## Run Notebooks
Open either notebook in Jupyter or VS Code and run cells in order. The NumPy notebook demonstrates mean, median, maximum, minimum, standard deviation and attendance percentage calculated from session counts.

## Use Your Own Dataset
Use the documented column names and only data for which you have permission. Keep real student data private and do not publish identifiable records in the public repository.
