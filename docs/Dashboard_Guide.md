# Dashboard Guide

1. Install dependencies using `python -m pip install -r requirements.txt`.
2. Prepare the cleaned CSV with `python -m scripts.prepare_data`.
3. Start the dashboard with `python -m streamlit run app.py`.
4. Use the left-side controls to filter by course, semester and subject.
5. Review KPI cards for student count, mean marks, highest scorer and average attendance.
6. Review best semester and the number of students meeting the support rule.
7. Inspect subject, grade, attendance, semester and marks charts and tables.
8. Use the download buttons to export the filtered dataset or a text summary.
9. Use the sidebar CSV uploader to import a different dataset that follows the documented column schema.

The displayed metrics recalculate for the selected filters. Choose at least one item in each filter to display results.
