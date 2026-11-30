# Dashboard Guide

1. Install dependencies using `python -m pip install -r requirements.txt`.
2. Prepare the cleaned CSV with `python -m scripts.prepare_data`.
3. Start the dashboard with `python -m streamlit run app.py`.
4. Use the left-side controls to filter by course, semester and subject.
5. Review KPI cards for student count, mean marks, highest scorer and average attendance.
6. Review best semester and the number of students meeting the support rule.
7. Inspect subject, grade, attendance, semester and marks charts and tables.
8. Use the download buttons to export the filtered dataset or a text summary.
9. Use the sidebar CSV uploader to import another dataset that follows the documented schema.
10. Use the Student Record Management section to list, search, add, update and delete student identity/course records.

Student master records are stored separately in `data/managed/student_master.csv`. The dashboard's marks and attendance analyses are based on the academic dataset currently loaded.
